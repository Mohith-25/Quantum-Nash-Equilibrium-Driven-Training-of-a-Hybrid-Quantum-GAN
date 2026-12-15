"""QNE-GAN market-risk REST API (FastAPI).

  qnegan api --port 8000            docs at http://localhost:8000/docs
  QNE_API_KEY=secret qnegan api     require header  X-API-Key: secret  on every /v1 route except health
  QNE_RESULTS=path                  results folder (default results/finance)
  QNE_RUN_DIR=path                  pin one run instead of the champion

Versioned routes live under /v1. The original unversioned /health, /presets and
/risk stay as aliases so existing clients keep working. v4 changes are additive: every
risk and scenario response now also carries run_id, the VaR/ES levels, the regime vector,
generated_at and mode, and three read-only routes were added (per-asset backtests and the
optimizer / control comparison summaries).

Outputs are risk forecasts for an equal-weight (or user-weighted) long-only ETF portfolio.
They are not trading signals or investment advice.
"""
import datetime as dt
import os
import secrets
import time
import uuid
from typing import Dict, List, Literal, Optional

import numpy as np
from fastapi import APIRouter, Depends, FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel, Field, field_validator

import qnegan
from qnegan.config import resolve_path
from qnegan.finance.service import ServiceCache
from qnegan.logs import get_logger
from qnegan.registry import list_runs, load_champion

log = get_logger("qnegan.api")
def _default_results():
    for cand in ("results/finance_v4", "results/finance_v3_dev", "results/finance"):
        if os.path.exists(os.path.join(resolve_path(cand), "champion.json")):
            return cand
    return "results/finance"


RESULTS = resolve_path(os.environ.get("QNE_RESULTS") or _default_results())
SUMMARIES = os.path.join(RESULTS, "summary")
DISCLAIMER = "Risk forecast for research use; not a trading signal or investment advice."
WEIGHT_TOL = 1e-6
MAX_SCENARIOS = int(os.environ.get("QNE_MAX_SCENARIOS", 200_000))
_cache = ServiceCache()
STARTED = time.time()

app = FastAPI(title="QNE-GAN market-risk API", version=qnegan.__version__,
              description="Regime-conditioned scenario generation, VaR and Expected Shortfall for an eight-ETF "
                          "portfolio from a hybrid quantum-classical GAN trained with classical Nash-seeking "
                          "dynamics (QNE: extragradient with consensus and a PSRO meta-game). VaR is reported at "
                          "95% and 99%, ES at 97.5%. " + DISCLAIMER)


# --------------------------------------------------------------------------- errors, request ids, auth


def _error(status, code, message, request_id=None):
    return JSONResponse(status_code=status, content={"error": {"code": code, "message": message,
                                                               "request_id": request_id}})


@app.exception_handler(HTTPException)
async def _http_exc(request: Request, exc: HTTPException):
    codes = {401: "unauthorized", 404: "not_found", 409: "conflict", 422: "invalid_request", 503: "unavailable"}
    return _error(exc.status_code, codes.get(exc.status_code, "error"), str(exc.detail),
                  getattr(request.state, "request_id", None))


@app.exception_handler(RequestValidationError)
async def _validation_exc(request: Request, exc: RequestValidationError):
    msg = "; ".join(f"{'.'.join(str(p) for p in e['loc'][1:])}: {e['msg']}" for e in exc.errors())
    return _error(422, "invalid_request", msg, getattr(request.state, "request_id", None))


@app.middleware("http")
async def _request_context(request: Request, call_next):
    rid = request.headers.get("X-Request-ID") or uuid.uuid4().hex[:16]
    request.state.request_id = rid
    t0 = time.perf_counter()
    try:
        response = await call_next(request)
    except Exception:
        log.exception("unhandled error", extra={"request_id": rid, "path": request.url.path})
        response = _error(500, "internal_error", "internal server error", rid)
    ms = round((time.perf_counter() - t0) * 1000, 1)
    response.headers["X-Request-ID"] = rid
    response.headers["X-Response-Time-ms"] = str(ms)
    log.info(f"{request.method} {request.url.path} {response.status_code} {ms}ms",
             extra={"request_id": rid, "path": request.url.path, "status": response.status_code, "ms": ms})
    return response


def require_key(request: Request):
    expected = os.environ.get("QNE_API_KEY")
    if expected and not secrets.compare_digest(request.headers.get("X-API-Key", ""), expected):
        raise HTTPException(401, "missing or invalid X-API-Key header")


# --------------------------------------------------------------------------- model resolution


def _run_dir(run: Optional[str] = None):
    if run:
        path = os.path.join(RESULTS, run)
        if not os.path.exists(os.path.join(path, "model.pt")):
            raise HTTPException(404, f"run {run!r} not found or has no trained model")
        return path
    if os.environ.get("QNE_RUN_DIR"):
        return os.environ["QNE_RUN_DIR"]
    champ = load_champion(RESULTS)
    if champ and os.path.exists(os.path.join(champ["run_dir"], "model.pt")):
        return champ["run_dir"]
    runs = [r for r in list_runs(RESULTS) if r["has_model"]]
    if runs:
        return runs[-1]["run_dir"]
    raise HTTPException(503, "no trained model found; run `qnegan grid` or import a results bundle")


def svc(run: Optional[str] = None):
    try:
        return _cache.get(_run_dir(run))
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(503, f"could not load model: {type(e).__name__}: {e}") from e


# --------------------------------------------------------------------------- schemas


class RiskRequest(BaseModel):
    vol5_ann_pct: Optional[float] = Field(None, gt=0, le=500, description="5-day realised vol, annualised %")
    vol20_ann_pct: Optional[float] = Field(None, gt=0, le=500, description="20-day realised vol, annualised %")
    ret5_pct: Optional[float] = Field(None, ge=-60, le=60, description="5-day market return, %")
    avg_corr: Optional[float] = Field(None, ge=-1, le=1, description="average pairwise correlation (60 days)")
    drawdown_pct: Optional[float] = Field(None, ge=-90, le=0, description="drawdown from the 60-day high, %")
    preset: Optional[str] = Field(None, description="name from GET /v1/presets (overrides the numbers)")
    weights: Optional[List[float]] = Field(None, description="portfolio weights in ticker order (default equal)")
    n: int = Field(10000, ge=100, le=200_000, description="number of scenarios")
    model: Optional[str] = Field(None, description="model name from GET /v1/models (default: champion)")
    run: Optional[str] = Field(None, description="run name (default: champion run)")
    seed: int = Field(0, ge=0)

    @field_validator("weights")
    @classmethod
    def _weights(cls, v):
        if v is None:
            return v
        if not all(np.isfinite(v)):
            raise ValueError("weights must be finite")
        if any(x < 0 for x in v):
            raise ValueError("weights must be non-negative (long-only portfolio)")
        if abs(sum(v) - 1) > WEIGHT_TOL:
            raise ValueError(f"weights must sum to 1 (got {sum(v):.6g})")
        return v

    model_config = {"json_schema_extra": {"examples": [
        {"preset": "COVID crash (16 Mar 2020)", "n": 10000},
        {"vol5_ann_pct": 45, "vol20_ann_pct": 35, "ret5_pct": -7, "weights": [0.3, 0.2, 0.1, 0.1, 0.05, 0.15, 0.05, 0.05]}]}}


class Levels(BaseModel):
    var: List[float] = Field(description="VaR confidence levels reported")
    es: float = Field(description="Expected-shortfall level")


class ScenarioRequest(RiskRequest):
    n: int = Field(1000, ge=10, le=20_000)


class RiskResponse(BaseModel):
    VaR_95: float
    VaR_99: float
    ES_97_5: float = Field(alias="ES_97.5")
    asset_VaR_99: Dict[str, float]
    calibration_factor: float
    condition: Dict[str, float]
    model: str
    run: str
    run_id: str
    tickers: List[str]
    n: int
    levels: Levels
    regime_vector: List[float] = Field(description="standardised condition vector fed to the generator")
    generated_at: str
    mode: Literal["next_day_forecast", "stress_preset", "custom_regime"]
    disclaimer: str = DISCLAIMER
    model_config = {"populate_by_name": True}


def _meta(s, req, raw):
    if req.preset and req.preset.startswith("Next trading day"):
        mode = "next_day_forecast"
    elif req.preset:
        mode = "stress_preset"
    else:
        mode = "custom_regime"
    return {"run_id": os.path.basename(s.run_dir), "levels": {"var": [0.95, 0.99], "es": 0.975},
            "regime_vector": [round(float(x), 6) for x in s.standardise(raw)],
            "generated_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
            "mode": mode, "disclaimer": DISCLAIMER}


def _prepare(req: RiskRequest):
    s = svc(req.run)
    if req.preset:
        if req.preset not in s.presets:
            raise HTTPException(404, f"unknown preset; choose from {list(s.presets)}")
        raw = s.presets[req.preset]["cond"]
    elif None in (req.vol5_ann_pct, req.vol20_ann_pct, req.ret5_pct):
        raise HTTPException(422, "give a preset, or all of vol5_ann_pct, vol20_ann_pct and ret5_pct")
    else:
        raw = s.raw_condition(req.vol5_ann_pct, req.vol20_ann_pct, req.ret5_pct, req.avg_corr, req.drawdown_pct)
    if req.weights is not None and len(req.weights) != len(s.tickers):
        raise HTTPException(422, f"weights must have {len(s.tickers)} entries in this order: {s.tickers}")
    if req.model and req.model not in s.models:
        raise HTTPException(404, f"unknown model; choose from {s.models}")
    if req.n > MAX_SCENARIOS:
        raise HTTPException(422, f"n must be at most {MAX_SCENARIOS}")
    return s, raw


# --------------------------------------------------------------------------- routes


v1 = APIRouter(prefix="/v1", dependencies=[Depends(require_key)])
public = APIRouter(prefix="/v1")


@public.get("/health", summary="Liveness")
def health():
    return {"status": "ok", "version": qnegan.__version__, "uptime_s": round(time.time() - STARTED, 1)}


@public.get("/ready", summary="Readiness: a model can be served")
def ready():
    s = svc()
    return {"status": "ready", "run": os.path.basename(s.run_dir), "default_model": s.default_model,
            "data_through": s.last_date}


@v1.get("/models", summary="Registry of runs, their models and the champion")
def models():
    champ = load_champion(RESULTS)
    runs = [{k: r[k] for k in ("run", "status", "source", "generator", "method", "gamma", "psro", "filter",
                                "seed", "has_model", "seconds")} for r in list_runs(RESULTS)]
    return {"champion": champ, "runs": runs}


@v1.get("/presets", summary="Stored market regimes")
def presets(run: Optional[str] = None):
    s = svc(run)
    return {k: {**s.human_condition(v["cond"]), "date": v.get("date")} for k, v in s.presets.items()}


@v1.post("/risk", response_model=RiskResponse, response_model_by_alias=True, summary="Portfolio VaR and ES")
def risk_endpoint(req: RiskRequest):
    s, raw = _prepare(req)
    report, _, _ = s.risk_report(raw, req.weights, req.n, req.model, preset=req.preset, seed=req.seed)
    return {**report, "condition": s.human_condition(raw), "model": req.model or s.default_model,
            "run": os.path.basename(s.run_dir), "tickers": s.tickers, "n": req.n, **_meta(s, req, raw)}


@v1.post("/scenarios", summary="Raw next-day return scenarios")
def scenarios_endpoint(req: ScenarioRequest):
    s, raw = _prepare(req)
    sigma = s.sigma_for(raw, req.preset)
    scen = s.scenarios(raw, req.n, req.model, seed=req.seed, sigma=sigma)
    k = s._resolve(req.model)[2]
    return {"tickers": s.tickers, "model": req.model or s.default_model, "run": os.path.basename(s.run_dir),
            "log_returns": (scen * k).round(6).tolist(), "calibration_factor": k, **_meta(s, req, raw)}


@v1.get("/backtests/{run}", summary="Backtest table of a run")
def backtests(run: str, split: str = "test"):
    import pandas as pd
    if split not in ("val", "test"):
        raise HTTPException(422, "split must be val or test")
    path = os.path.join(RESULTS, run, f"backtest_{split}.csv")
    if not os.path.exists(path):
        raise HTTPException(404, f"no {split} backtest for run {run!r}")
    t = pd.read_csv(path, index_col=0)
    return {"run": run, "split": split, "rows": t.replace({np.nan: None}).reset_index().to_dict("records")}


@v1.get("/backtests/{run}/assets", summary="Per-asset 99% VaR backtest of a run")
def asset_backtests(run: str, split: str = "test"):
    from qnegan.finance.assets import per_asset_backtest
    if split not in ("val", "test"):
        raise HTTPException(422, "split must be val or test")
    run_dir = os.path.join(RESULTS, run)
    if not os.path.exists(os.path.join(run_dir, "model.pt")):
        raise HTTPException(404, f"run {run!r} not found or has no trained model")
    t = per_asset_backtest(run_dir, split)
    return {"run": run, "split": split, "level": 0.99, "disclaimer": DISCLAIMER,
            "rows": t.replace({np.nan: None}).to_dict("records")}


def _summary(name):
    import pandas as pd
    path = os.path.join(SUMMARIES, f"{name}.csv")
    if not os.path.exists(path):
        raise HTTPException(404, f"no {name} summary yet; run `qnegan summarize`")
    t = pd.read_csv(path)
    return {"summary": name, "source": os.path.relpath(path, RESULTS), "levels": {"exceptions": 0.99, "score": 0.975},
            "rows": t.replace({np.nan: None}).to_dict("records")}


@v1.get("/comparisons/optimizers", summary="Optimizer comparison on market data (mean and s.d. across seeds)")
def optimizer_comparison():
    return _summary("optimizers")


@v1.get("/comparisons/controls", summary="Matched quantum / classical control comparison")
def control_comparison():
    return _summary("controls")


@v1.get("/report", summary="The HTML results report", response_class=FileResponse)
def report():
    path = os.path.join(RESULTS, "report", "index.html")
    if not os.path.exists(path):
        raise HTTPException(404, "no report yet; run `qnegan collect`")
    return FileResponse(path, media_type="text/html")


app.include_router(public)
app.include_router(v1)


# --------------------------------------------------------------------------- v2 compatibility aliases


@app.get("/health", include_in_schema=False)
def health_legacy():
    s = svc()
    return {"status": "ok", "run": os.path.basename(s.run_dir), "models": s.models, "tickers": s.tickers}


@app.get("/presets", include_in_schema=False, dependencies=[Depends(require_key)])
def presets_legacy():
    return presets()


@app.post("/risk", include_in_schema=False, dependencies=[Depends(require_key)])
def risk_legacy(req: RiskRequest):
    return risk_endpoint(req)
