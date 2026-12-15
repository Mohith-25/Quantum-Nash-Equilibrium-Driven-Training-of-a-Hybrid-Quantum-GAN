"""Run registry and champion-model selection.

Every run folder (results/finance/<run>/) carries manifest.json, config.json and
backtest_{val,test}.csv. The registry indexes them and picks a CHAMPION using the
validation split only:
  1. candidates = GAN models from finished runs whose 99% VaR passes Kupiec on
     validation (p > 0.05), never enters the Basel red zone on validation, and whose
     per-asset 99% VaR is breached on at most 3% of validation days for every asset;
  2. champion = the candidate with the lowest validation FZ0 (joint VaR/ES score).
If no GAN passes, the lowest-FZ0 GAN is chosen and flagged. Test results are
reported for the champion but never used to choose it.

Champion rule versions (stored in champion.json and registry.json):
  v3     the rule above over every finished run in the folder.
  v4.0   the same three eligibility checks and FZ0 ranking, but (a) only runs that share one
         validation scheme are compared (FZ0 values on different validation days are not
         comparable), so champion.json uses the `single` scheme and champion_<scheme>.json the
         others; (b) smoke runs (fewer than 1,000 training steps) are eligible only when the folder
         holds no full-length run, and the champion is then flagged `smoke_runs_only`; (c) the
         levels come from the run's config: exceptions at `risk.exception_level` (99%), FZ0 at
         `risk.score_level` (97.5%).
"""
import glob
import json
import os
from datetime import datetime, timezone

import numpy as np
import pandas as pd

from qnegan.config import ROOT, resolve_path

DEFAULT_ROOT = os.path.join(ROOT, "results", "finance")
CHAMPION_RULE_VERSION = "v4.0"
MIN_STEPS = 1000          # runs shorter than this are smoke tests (eligible only if nothing else exists)
KUPIEC_MIN = 0.05
ASSET_EXC_MAX = 0.03      # no single asset may breach its own 99% VaR on more than 3% of days


def _read_json(path, default=None):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return default


def list_runs(root=DEFAULT_ROOT):
    """All run folders with a manifest (any status), sorted by start time."""
    runs = []
    for mpath in glob.glob(os.path.join(resolve_path(root), "*", "manifest.json")):
        run_dir = os.path.dirname(mpath)
        m = _read_json(mpath, {})
        cfg = _read_json(os.path.join(run_dir, "config.json"), {})
        runs.append({
            "run": os.path.basename(run_dir), "run_dir": run_dir, "status": m.get("status", "unknown"),
            "source": m.get("source", "local"), "started": m.get("started"), "seconds": m.get("seconds"),
            "config_hash": m.get("config_hash"), "code_version": m.get("code_version"),
            "data_sha256": m.get("data_sha256"), "error": m.get("error"),
            "seed": cfg.get("seed"), "generator": cfg.get("model", {}).get("generator"),
            "method": cfg.get("train", {}).get("method"), "gamma": cfg.get("train", {}).get("gamma"),
            "psro": cfg.get("psro", {}).get("enabled"), "filter": cfg.get("data", {}).get("filter"),
            "n_qubits": cfg.get("model", {}).get("n_qubits"), "n_layers": cfg.get("model", {}).get("n_layers"),
            "shots": cfg.get("model", {}).get("shots"), "noise_p": cfg.get("model", {}).get("noise_p"),
            "selected_step": m.get("selected_step"), "has_model": os.path.exists(os.path.join(run_dir, "model.pt")),
            "optimizer": m.get("optimizer"), "steps": cfg.get("train", {}).get("steps"),
            "latent_dim": m.get("latent_dim"), "g_params": m.get("g_params"), "threads": m.get("threads"),
            "deterministic": m.get("deterministic"), "final_duality_gap": m.get("final_duality_gap"),
            "validation_scheme": (cfg.get("validation") or {}).get("scheme", "single"),
            "psro_payoff": cfg.get("psro", {}).get("payoff", "gan_value"),
        })
    return sorted(runs, key=lambda r: r["started"] or "")


def results_table(root=DEFAULT_ROOT, split="test", finished_only=True):
    """Long table: one row per (run, model) with every backtest metric for `split`."""
    frames = []
    for r in list_runs(root):
        if finished_only and r["status"] != "finished":
            continue
        path = os.path.join(r["run_dir"], f"backtest_{split}.csv")
        if not os.path.exists(path):
            continue
        t = pd.read_csv(path, index_col=0)
        t.insert(0, "run", r["run"])
        for k in ("seed", "generator", "method", "gamma", "psro", "filter", "config_hash", "validation_scheme",
                  "steps", "optimizer", "g_params", "final_duality_gap"):
            t[k] = r.get(k)
        if "is_gan" not in t:
            t["is_gan"] = t.index.str.startswith("QNE-GAN")
        frames.append(t.reset_index().rename(columns={"index": "model"}))
    return pd.concat(frames, ignore_index=True) if frames else pd.DataFrame()


def select_champion(root=DEFAULT_ROOT, scheme="single"):
    val = results_table(root, "val")
    if val.empty:
        return None
    val = val[val["validation_scheme"].fillna("single") == scheme]
    full = pd.to_numeric(val["steps"], errors="coerce").fillna(MIN_STEPS) >= MIN_STEPS
    smoke_only = bool(len(val)) and not full.any()
    if full.any():
        val = val[full]                       # smoke runs are eligible only when no full-length run exists
    if val.empty:
        return None
    gans = val[val["is_gan"].astype(bool)].copy()
    if gans.empty:
        return None
    gans = gans[np.isfinite(gans["fz0"])]
    asset_ok = gans["asset_exc_99_max"].fillna(1.0) <= ASSET_EXC_MAX if "asset_exc_99_max" in gans else True
    passing = gans[(gans["kupiec_p_99"] > KUPIEC_MIN) & (gans.get("pct_red", 0) == 0) & asset_ok]
    pool, passed = (passing, True) if not passing.empty else (gans, False)
    best = pool.sort_values("fz0").iloc[0]
    test = results_table(root, "test")
    test = test[test["validation_scheme"].fillna("single") == scheme]
    trow = test[(test["run"] == best["run"]) & (test["model"] == best["model"])]
    fhs_val = val[(val["run"] == best["run"]) & (val["model"] == "Filtered Hist Sim")]
    keep = ["exc_rate_99", "kupiec_p_99", "christ_cc_p_99", "max_exceptions_250d", "pct_red", "mean_var_99",
            "mean_es", "es_z2", "fz0", "dm_stat_vs_fhs", "dm_p_vs_fhs", "asset_exc_99_max", "asset_kupiec_pass_frac"]
    pick = lambda row: {k: (None if pd.isna(row[k]) else float(row[k])) for k in keep if k in row}
    return {
        "run": best["run"], "model": best["model"], "run_dir": os.path.join(resolve_path(root), best["run"]),
        "rule_version": CHAMPION_RULE_VERSION, "validation_scheme": scheme, "smoke_runs_only": smoke_only,
        "passed_validation_backtest": passed,
        "rule": ("lowest validation FZ0 among GAN models that pass Kupiec (p > 0.05), have no red-zone window and "
                 "keep every asset's 99% exception rate at or below 3% on validation"
                 if passed else "no GAN passed the validation backtest; lowest validation FZ0 shown (flagged)"),
        "validation": pick(best), "test": pick(trow.iloc[0]) if len(trow) else {},
        "validation_fhs_fz0": float(fhs_val["fz0"].iloc[0]) if len(fhs_val) else None,
        "n_candidates": int(len(gans)), "n_passing": int(len(passing)),
        "selected_at": datetime.now(timezone.utc).isoformat(),
    }


def rebuild(root=DEFAULT_ROOT):
    """Write registry.json and champion.json; returns (runs, champion)."""
    root = resolve_path(root)
    os.makedirs(root, exist_ok=True)
    runs = list_runs(root)
    champ = select_champion(root, "single")
    others = {}
    for scheme in sorted({r["validation_scheme"] for r in runs} - {"single"}):
        others[scheme] = select_champion(root, scheme)
        with open(os.path.join(root, f"champion_{scheme}.json"), "w", encoding="utf-8") as f:
            json.dump(others[scheme], f, indent=2, default=str)
    with open(os.path.join(root, "registry.json"), "w", encoding="utf-8") as f:
        json.dump({"updated": datetime.now(timezone.utc).isoformat(), "champion_rule_version": CHAMPION_RULE_VERSION,
                   "runs": runs}, f, indent=2, default=str)
    with open(os.path.join(root, "champion.json"), "w", encoding="utf-8") as f:
        json.dump(champ, f, indent=2, default=str)
    return runs, champ


def load_champion(root=DEFAULT_ROOT):
    return _read_json(os.path.join(resolve_path(root), "champion.json"))
