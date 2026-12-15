"""Validated YAML configuration with dotted CLI overrides (`--set train.steps=500`).

The YAML file is parsed, overrides are applied, then the result is validated by
pydantic models: a typo in a key or an out-of-range value fails immediately with
a readable message instead of hours into a run.
"""
import copy
import hashlib
import json
import os
from typing import List, Literal, Optional, Union

import yaml
from pydantic import BaseModel, ConfigDict, Field, ValidationError, field_validator, model_validator

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_CONFIG = os.path.join(ROOT, "configs", "finance.yaml")


class _Strict(BaseModel):
    model_config = ConfigDict(extra="forbid")


class DataCfg(_Strict):
    tickers: List[str] = Field(min_length=2)
    start: str
    end: str
    prices_path: str
    vol_window: int = Field(20, ge=5, le=250)
    corr_window: int = Field(60, ge=10, le=500)
    filter: Literal["garch", "ewma", "none"] = "garch"
    ewma_lambda: float = Field(0.94, gt=0.5, lt=1)
    train_end: str
    val_end: str
    sha256: Optional[str] = None   # expected checksum of prices_path; a mismatch stops the run

    @field_validator("start", "end", "train_end", "val_end", mode="before")
    @classmethod
    def _date_str(cls, v):
        return v.isoformat() if hasattr(v, "isoformat") else v   # YAML turns 2010-01-01 into a date

    @model_validator(mode="after")
    def _order(self):
        if not (self.start < self.train_end < self.val_end <= self.end):
            raise ValueError("dates must satisfy start < train_end < val_end <= end")
        return self


class PortfolioCfg(_Strict):
    weights: Union[Literal["equal"], List[float]] = "equal"


class ModelCfg(_Strict):
    generator: Literal["quantum", "classical", "surrogate"] = "quantum"   # surrogate: E1 classical stand-in
    cond_route: Literal["circuit", "head", "bounded"] = "circuit"   # quantum / surrogate: where the condition enters
    n_qubits: int = Field(6, ge=2, le=12)
    latent_dim: Optional[int] = Field(None, ge=1, le=64)   # classical only; None = 2 * n_qubits - 1
    match_params: bool = False     # classical only: pick head width so the parameter count matches the
                                   # quantum generator with the same n_qubits / n_layers (within 3%)
    n_layers: int = Field(4, ge=1, le=16)
    head_hidden: int = Field(64, ge=8, le=1024)
    shots: int = Field(0, ge=0)
    noise_p: float = Field(0.0, ge=0, lt=1)
    disc_hidden: List[int] = [128, 128]
    spectral_norm: bool = True


OPTIMIZER_NAMES = ("alt_gda", "sim_gda", "optimistic", "extragradient", "qne",   # registry names
                   "simgd", "altgd", "extragrad")                                # v3 names (still accepted)


class TrainCfg(_Strict):
    method: Literal[OPTIMIZER_NAMES] = "qne"
    gamma: float = Field(0.1, ge=0)
    steps: int = Field(3000, ge=1)
    batch: int = Field(256, ge=8)
    lr_g: float = Field(0.005, gt=0)
    lr_d: float = Field(0.0005, gt=0)
    grad_clip: float = Field(10.0, ge=0)
    eval_every: int = Field(500, ge=1)
    gap_steps: int = Field(50, ge=0)
    val_scenarios: int = Field(500, ge=50)
    select_best: bool = True


class PsroCfg(_Strict):
    enabled: bool = True
    iterations: int = Field(4, ge=0)
    br_steps: int = Field(600, ge=1)
    gate_ratio: float = Field(10.0, gt=1)
    payoff: Literal["gan_value", "fz0"] = "gan_value"   # meta-game payoff (fz0: tail-sensitive variant)
    fz0_blocks: int = Field(8, ge=2, le=64)            # fz0 payoff: validation periods the adversary picks from


class ValidationCfg(_Strict):
    """Which days are used for checkpoint selection, calibration and the champion rule.

    single           one contiguous block (train_end, val_end]; training uses days <= train_end
    blocked_rolling  stress-inclusive blocked hold-out: the listed date blocks (all <= val_end) are the
                     validation set; training uses every other day <= val_end except an embargo of
                     `embargo_days` trading days on each side of every block. The test period
                     (> val_end) is untouched in both schemes."""
    scheme: Literal["single", "blocked_rolling"] = "single"
    blocks: List[List[str]] = [["2011-07-01", "2011-12-30"], ["2015-08-01", "2016-02-29"],
                               ["2018-01-01", "2019-12-31"]]
    embargo_days: int = Field(60, ge=0, le=500)


class RiskCfg(_Strict):
    alphas: List[float] = [0.95, 0.99]
    exception_level: float = Field(0.99, gt=0.5, lt=1)   # VaR level for exceptions, Kupiec, Basel zones
    score_level: float = Field(0.975, gt=0.5, lt=1)      # (VaR, ES) level for FZ0, Z2, calibration, champion
    es_alpha: Optional[float] = None                     # v3 name of score_level (kept equal to it)
    z2_sims: int = Field(2000, ge=0)                     # Monte Carlo draws for the Z2 p-value (0 = off)
    n_scenarios: int = Field(2000, ge=100)
    hist_window: int = Field(250, ge=20)
    ewma_lambda: float = Field(0.94, gt=0.5, lt=1)
    calibrate: bool = True
    standardize: bool = False    # zero-mean, unit-sd scenarios per day and asset before the vol filter
    tail_calibrate: bool = False  # calibrated models: separate exception-level scale (portfolio + per asset) fitted
                                  # on validation by pinball loss, instead of reusing the FZ0 scale at that level

    @field_validator("alphas")
    @classmethod
    def _alphas(cls, v):
        if not v or any(not 0.5 < a < 1 for a in v):
            raise ValueError("risk.alphas must be levels in (0.5, 1)")
        return sorted(v)

    @model_validator(mode="after")
    def _levels(self):
        if self.es_alpha is not None and abs(self.es_alpha - self.score_level) > 1e-12:
            if abs(self.score_level - 0.975) < 1e-12:     # only the old key was set
                self.score_level = self.es_alpha
            else:
                raise ValueError("risk.es_alpha and risk.score_level disagree; set score_level only")
        self.es_alpha = self.score_level
        if self.exception_level not in self.alphas:
            self.alphas = sorted(set(self.alphas) | {self.exception_level})
        return self


class TrackingCfg(_Strict):
    mlflow: Union[bool, Literal["auto", "on", "off"]] = "auto"


class RuntimeCfg(_Strict):
    device: str = "auto"
    threads: int = Field(0, ge=0)
    deterministic: bool = True     # deterministic torch kernels + every RNG seeded (results still
                                   # depend on the thread count, which is recorded in the manifest)


class Config(_Strict):
    seed: int = 0
    out_dir: str = "results/finance"
    data: DataCfg
    portfolio: PortfolioCfg = PortfolioCfg()
    model: ModelCfg = ModelCfg()
    train: TrainCfg = TrainCfg()
    psro: PsroCfg = PsroCfg()
    validation: ValidationCfg = ValidationCfg()
    risk: RiskCfg = RiskCfg()
    tracking: TrackingCfg = TrackingCfg()
    runtime: RuntimeCfg = RuntimeCfg()


class ConfigError(ValueError):
    pass


def _parse_value(text):
    return yaml.safe_load(text)  # "3" -> 3, "0.1" -> 0.1, "[a, b]" -> list, "true" -> True


def apply_overrides(cfg, overrides):
    cfg = copy.deepcopy(cfg)
    for item in overrides or []:
        if "=" not in item:
            raise ConfigError(f"override {item!r} must look like key.sub=value")
        key, _, value = item.partition("=")
        node = cfg
        *parents, leaf = key.strip().split(".")
        for p in parents:
            node = node.setdefault(p, {})
        node[leaf] = _parse_value(value)
    return cfg


def validate(cfg):
    """Validate a raw dict; returns a plain dict with defaults filled in."""
    try:
        return Config.model_validate(cfg).model_dump()
    except ValidationError as e:
        lines = [f"  {'.'.join(str(p) for p in err['loc'])}: {err['msg']}" for err in e.errors()]
        raise ConfigError("invalid configuration:\n" + "\n".join(lines)) from None


def load_config(path=None, overrides=None):
    with open(path or DEFAULT_CONFIG, encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    return validate(apply_overrides(cfg, overrides))


def config_hash(cfg):
    """Stable short hash of everything that defines a run's results (excludes paths, threads, device)."""
    core = {k: v for k, v in cfg.items() if k not in ("out_dir", "tracking", "runtime")}
    core["data"] = {k: v for k, v in core.get("data", {}).items() if k not in ("prices_path", "sha256")}
    if core.get("model", {}).get("cond_route", "circuit") == "circuit":   # keys added after v4 keep their
        core["model"] = {k: v for k, v in core["model"].items() if k != "cond_route"}   # default out of the hash
    if not core.get("risk", {}).get("standardize", False):
        core["risk"] = {k: v for k, v in core.get("risk", {}).items() if k != "standardize"}
    if not core.get("risk", {}).get("tail_calibrate", False):
        core["risk"] = {k: v for k, v in core.get("risk", {}).items() if k != "tail_calibrate"}
    return hashlib.sha256(json.dumps(core, sort_keys=True, default=str).encode()).hexdigest()[:12]


def resolve_path(p):
    """Paths in the config are relative to the project root."""
    return p if os.path.isabs(p) else os.path.join(ROOT, p)


__all__ = ["load_config", "apply_overrides", "validate", "config_hash", "ConfigError", "ROOT",
           "resolve_path", "Optional"]
