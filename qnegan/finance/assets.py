"""Per-asset (desk-level) backtests of a finished run, computed from its saved model.

The training pipeline stores only summary statistics of per-asset coverage. This module
recomputes, for every ETF, the 99% exception rate, its Kupiec p-value and the mean VaR on a
split, using the run's own scenarios (same seed as the pipeline) and its validation-fitted
calibration factors. Results are cached in <run>/asset_backtest_<split>.csv.
"""
import os

import numpy as np
import pandas as pd
import torch

from qnegan.config import load_config, resolve_path
from qnegan.finance import risk
from qnegan.finance.data import MarketData
from qnegan.finance.models import generate


def per_asset_backtest(run_dir, split="test", refresh=False):
    if split not in ("val", "test"):
        raise ValueError("split must be val or test")
    cache = os.path.join(run_dir, f"asset_backtest_{split}.csv")
    if os.path.exists(cache) and not refresh:
        return pd.read_csv(cache)
    ck = torch.load(os.path.join(run_dir, "model.pt"), weights_only=False, map_location="cpu")
    cfg = ck["cfg"]
    if not os.path.exists(cfg["data"]["prices_path"]):
        cfg["data"]["prices_path"] = resolve_path(load_config()["data"]["prices_path"])
    data = MarketData(cfg)
    s = getattr(data, split)
    level = cfg["risk"].get("exception_level", 0.99)
    n = cfg["risk"]["n_scenarios"]
    losses = -np.expm1(s.r)
    rows = []
    for name, G in ck["generators"].items():
        torch.manual_seed(cfg["seed"] + 7)
        scen = data.to_returns(generate(G.eval(), s.c, n, standardize=cfg["risk"].get("standardize", False)).numpy(), s.sigma)
        avar = np.quantile(-np.expm1(scen), level, axis=1)
        variants = [(name, 1.0)]
        k = (ck.get("calibration") or {}).get(name)
        if k:
            tail = (ck.get("calibration_tail") or {}).get(name)
            variants.append((f"{name} (calibrated)", np.asarray(tail["k_assets"]) if tail else k))
        for label, scale in variants:
            exc = losses > scale * avar
            for i, t in enumerate(data.tickers):
                rows.append({"model": label, "ticker": t, "exc_rate": float(exc[:, i].mean()),
                             "kupiec_p": float(risk.kupiec_pof(exc[:, i], level)[1]),
                             "mean_var": float((scale * avar[:, i]).mean()), "level": level,
                             "days": int(len(exc)), "split": split})
    out = pd.DataFrame(rows)
    out.to_csv(cache, index=False)
    return out
