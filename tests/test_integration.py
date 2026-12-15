"""End-to-end: tiny pipeline run -> collect (registry, champion, report) -> bundle -> REST API.

  python -m pytest -q -m slow
"""
import importlib
import os

import pytest

from qnegan.config import load_config, resolve_path

# CI sets QNE_TEST_PRICES to the small fixture (tests/fixtures/prices_fixture.csv, never used for results)
FIXTURE = os.environ.get("QNE_TEST_PRICES")
PRICES = resolve_path(FIXTURE) if FIXTURE else resolve_path(load_config()["data"]["prices_path"])
pytestmark = [pytest.mark.slow,
              pytest.mark.skipif(not os.path.exists(PRICES), reason="run `qnegan fetch-data` first")]

TINY = ["model.generator=classical", "train.steps=40", "train.eval_every=20", "train.gap_steps=2",
        "train.val_scenarios=100", "psro.iterations=1", "psro.br_steps=10", "risk.n_scenarios=200",
        "tracking.mlflow=off"] + ([f"data.prices_path={PRICES}", "data.sha256=null", "data.end=2020-12-31"]
                                  if FIXTURE else [])


def test_pipeline_report_bundle_and_api(tmp_path, monkeypatch):
    from qnegan.bundle import export_results, import_results
    from qnegan.grid import collect
    from qnegan.pipeline import run

    out = tmp_path / "results"
    reports = run(load_config(overrides=TINY + [f"out_dir={out.as_posix()}"]), "tiny_s0", log_fn=lambda m: None)
    test = reports["test"]
    assert {"Filtered Hist Sim", "QNE-GAN (single)", "QNE-GAN (Nash mixture)",
            "QNE-GAN (single) (calibrated)"} <= set(test.index)
    assert ((test["exc_rate_99"] >= 0) & (test["exc_rate_99"] <= 1)).all()
    assert test["fz0"].map(lambda v: v == v and abs(v) < 1e6).all()          # finite, bounded scores

    collect(str(out), log=lambda m: None)
    assert (out / "champion.json").exists() and (out / "report" / "index.html").exists()
    assert "QNE-GAN" in (out / "report" / "index.html").read_text(encoding="utf-8")

    zpath, n = export_results(str(tmp_path / "bundle.zip"), str(out))
    imported, _ = import_results(zpath, str(tmp_path / "imported"), log=lambda m: None)
    assert imported == ["tiny_s0"] and (tmp_path / "imported" / "champion.json").exists()

    monkeypatch.setenv("QNE_RESULTS", str(out))
    monkeypatch.setenv("QNE_API_KEY", "s3cret")
    monkeypatch.delenv("QNE_RUN_DIR", raising=False)
    import app.api as api
    importlib.reload(api)
    from fastapi.testclient import TestClient
    client = TestClient(api.app)
    auth = {"X-API-Key": "s3cret"}

    assert client.get("/v1/health").json()["status"] == "ok"                 # public
    assert client.get("/v1/ready").json()["status"] == "ready"
    assert client.get("/v1/models").status_code == 401                      # key required
    r = client.get("/v1/models", headers={"X-API-Key": "wrong"})
    assert r.status_code == 401 and r.json()["error"]["code"] == "unauthorized" and "X-Request-ID" in r.headers
    assert client.get("/v1/models", headers=auth).json()["champion"]["run"] == "tiny_s0"

    presets = client.get("/v1/presets", headers=auth).json()
    assert any("COVID" in k for k in presets)
    r = client.post("/v1/risk", headers=auth, json={"preset": next(iter(presets)), "n": 500}).json()
    assert r["VaR_99"] >= r["VaR_95"] > 0 and r["ES_97.5"] > 0 and r["run"] == "tiny_s0"
    import numpy as np
    spread = lambda body: np.std(np.asarray(client.post("/v1/scenarios", headers=auth, json=body).json()["log_returns"]))
    calm = spread({"vol5_ann_pct": 10, "vol20_ann_pct": 10, "ret5_pct": 1, "avg_corr": 0.3, "drawdown_pct": -1, "n": 4000})
    storm = spread({"vol5_ann_pct": 10, "vol20_ann_pct": 60, "ret5_pct": 1, "avg_corr": 0.3, "drawdown_pct": -1, "n": 4000})
    assert storm > 3 * calm                                                    # 6x the 20-day vol widens scenarios
    bad = client.post("/v1/risk", headers=auth, json={"vol5_ann_pct": 20, "vol20_ann_pct": 20, "ret5_pct": 0, "weights": [1]})
    assert bad.status_code == 422 and bad.json()["error"]["code"] == "invalid_request"
    sc = client.post("/v1/scenarios", headers=auth, json={"preset": next(iter(presets)), "n": 50}).json()
    assert len(sc["log_returns"]) == 50 and len(sc["log_returns"][0]) == 8
    assert client.get("/v1/backtests/tiny_s0", headers=auth).json()["rows"]
    assert client.get("/v1/report", headers=auth).status_code == 200
    assert client.post("/risk", headers=auth, json={"preset": next(iter(presets)), "n": 500}).status_code == 200  # legacy alias
