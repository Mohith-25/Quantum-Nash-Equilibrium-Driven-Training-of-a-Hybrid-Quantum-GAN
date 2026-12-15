"""Experiment grid: main comparison + ablations, resumable and parallel.

  qnegan grid --plan main --seeds 0 1 2          # 4 main configurations
  qnegan grid --plan full --seeds 0 1 2          # + quantum hardware / depth / filter ablations
  qnegan grid --collect-only                     # rebuild tables, registry, champion and report

  qnegan grid --plan v4 --seeds 0 1 2 3 4       # every v4 experiment, in priority order

A run is skipped when its folder already holds a FINISHED manifest with the same
config hash, so an interrupted grid simply continues where it stopped. A run left
"running" by a crash is detected (no finished manifest) and started again; failed
runs are retried `retries` times with the attempt number appended to their log.

Windows note: the v3 ablations died with "forrtl: error (200): program aborting due to
window-CLOSE event" (exit 0xC000013A). The Intel Fortran runtime inside SciPy/MKL installs
a console-control handler and aborts the process when the console that launched it is
closed. Children are therefore started without a console (CREATE_NO_WINDOW) and with
FOR_DISABLE_CONSOLE_CTRL_HANDLER=1.
"""
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
from scipy import stats

from qnegan.config import ROOT, config_hash, load_config, resolve_path
from qnegan.registry import _read_json, rebuild, results_table

MAIN = {
    "quantum_qne": ["model.generator=quantum", "train.method=extragrad", "train.gamma=0.1", "psro.enabled=true"],
    "quantum_altgd": ["model.generator=quantum", "train.method=altgd", "train.gamma=0", "psro.enabled=false"],
    "classical_qne": ["model.generator=classical", "train.method=extragrad", "train.gamma=0.1", "psro.enabled=true"],
    "classical_altgd": ["model.generator=classical", "train.method=altgd", "train.gamma=0", "psro.enabled=false"],
}
ABLATIONS = {
    "quantum_qne_shots1000": MAIN["quantum_qne"] + ["model.shots=1000"],
    "quantum_qne_noise1pct": MAIN["quantum_qne"] + ["model.noise_p=0.01"],
    "quantum_qne_6qubits": MAIN["quantum_qne"] + ["model.n_qubits=6"],
    "quantum_qne_L6": MAIN["quantum_qne"] + ["model.n_layers=6"],
    "quantum_qne_ewma": MAIN["quantum_qne"] + ["data.filter=ewma"],
    "quantum_qne_nofilter": MAIN["quantum_qne"] + ["data.filter=none"],
}
# ---- v4 experiment plans (all on the 8-ETF portfolio, same splits / selection / calibration) ----
V4_OPTIMIZERS = ("alt_gda", "optimistic", "extragradient", "qne")
Q6 = ["model.generator=quantum", "model.n_qubits=6"]
C11 = ["model.generator=classical", "model.n_qubits=6", "model.latent_dim=11", "model.match_params=false"]
V4_OPT = {f"{g}_{o}": base + [f"train.method={o}", f"psro.enabled={'true' if o == 'qne' else 'false'}"]
          for g, base in (("quantum6", Q6), ("classical11", C11)) for o in V4_OPTIMIZERS}        # item 11
V4_CONTROLS = {                                                                                    # item 12
    "quantum8_qne": ["model.generator=quantum", "model.n_qubits=8", "train.method=qne", "psro.enabled=true"],
    "classical6_qne": ["model.generator=classical", "model.n_qubits=6", "model.latent_dim=6",
                       "model.match_params=true", "train.method=qne", "psro.enabled=true"],
}
V4_VALIDATION = {f"{k}_blocked": v + ["validation.scheme=blocked_rolling"]                          # item 13
                 for k, v in V4_OPT.items() if k.endswith("_qne")}
V4_PSRO = {f"{k}_fz0psro": v + ["psro.payoff=fz0"] for k, v in V4_OPT.items() if k.endswith("_qne")}  # item 14
V4_ABLATIONS = {                                                                                   # item 17
    "quantum6_qne_ewma": V4_OPT["quantum6_qne"] + ["data.filter=ewma"],
    "quantum6_qne_L6": V4_OPT["quantum6_qne"] + ["model.n_layers=6"],
    "quantum6_qne_noise1pct": V4_OPT["quantum6_qne"] + ["model.noise_p=0.01"],
    "quantum6_qne_nofilter": V4_OPT["quantum6_qne"] + ["data.filter=none"],
}
# E1 / E2: is the quantum fragility the circuit, its bounded periodic latent, or the condition encoding?
# 2 x 2 design: {circuit, classical surrogate} x {condition in the angles, condition in the head only}.
# The circuit + condition-in-angles cells are the existing v4 runs quantum6_qne and quantum8_qne.
E1E2 = {
    "surrogate6_qne": ["model.generator=surrogate", "model.n_qubits=6", "train.method=qne", "psro.enabled=true"],
    "surrogate6_qne_headcond": ["model.generator=surrogate", "model.n_qubits=6", "model.cond_route=head",
                                "train.method=qne", "psro.enabled=true"],
    "quantum6_qne_headcond": Q6 + ["model.cond_route=head", "train.method=qne", "psro.enabled=true"],
    "quantum8_qne_headcond": ["model.generator=quantum", "model.n_qubits=8", "model.cond_route=head",
                              "train.method=qne", "psro.enabled=true"],
}
# E2b: keep the condition in the angles but bounded to (-pi/2, pi/2) so it cannot wrap.
E2B = {
    "quantum6_qne_boundcond": Q6 + ["model.cond_route=bounded", "train.method=qne", "psro.enabled=true"],
    "quantum8_qne_boundcond": ["model.generator=quantum", "model.n_qubits=8", "model.cond_route=bounded",
                               "train.method=qne", "psro.enabled=true"],
    "surrogate6_qne_boundcond": ["model.generator=surrogate", "model.n_qubits=6", "model.cond_route=bounded",
                                 "train.method=qne", "psro.enabled=true"],
}
V4_ORDER = ["v4_optimizers", "v4_controls", "v4_validation", "v4_psro", "v4_ablations"]   # priority order

PLANS = {"main": MAIN, "full": {**MAIN, **ABLATIONS}, "smoke": {k: MAIN[k] for k in ("quantum_qne", "classical_altgd")},
         "v4_optimizers": V4_OPT, "v4_controls": V4_CONTROLS, "v4_validation": V4_VALIDATION,
         "v4_psro": V4_PSRO, "v4_ablations": V4_ABLATIONS, "e1e2": E1E2, "e2b": E2B,
         "v4_smoke": {k: v for k, v in {**V4_OPT, **V4_CONTROLS, **V4_VALIDATION, **V4_PSRO}.items()
                      if k in ("quantum6_qne", "classical6_qne", "classical11_qne_blocked", "classical11_qne_fz0psro")}}
PLANS["v4"] = {k: v for name in V4_ORDER for k, v in PLANS[name].items()}

# rough single-run cost in minutes with 2 threads while 4 runs share an 8-core CPU (v3 timings)
COST_MIN = {"quantum6_qne": 35, "quantum6_extragradient": 14, "quantum6_alt_gda": 14, "quantum6_optimistic": 9,
            "quantum8_qne": 60, "classical11_qne": 10, "classical6_qne": 10, "surrogate6_qne": 10}   # measured in the v4 grid


def estimate_minutes(name):
    base = name.rsplit("_s", 1)[0]
    for key in sorted(COST_MIN, key=len, reverse=True):
        if base.startswith(key):
            return COST_MIN[key]
    return 35 if base.startswith("quantum") else 5
SMOKE_SET = ["train.steps=60", "train.eval_every=30", "train.gap_steps=2", "train.val_scenarios=100",
             "psro.iterations=1", "psro.br_steps=20", "risk.n_scenarios=200"]

KEY_COLS = ["exc_rate_99", "kupiec_p_99", "christ_cc_p_99", "max_exceptions_250d", "pct_red", "pct_green",
            "exc_rate_95", "kupiec_p_95", "mean_var_99", "es_z2", "es_z2_p", "fz0", "dm_stat_vs_fhs", "dm_p_vs_fhs",
            "pinball_99", "invalid_forecasts", "asset_exc_99_mean", "asset_exc_99_max", "asset_kupiec_pass_frac",
            "w1_portfolio", "kurtosis_abs_err", "corr_err"]


def run_is_done(run_dir, overrides):
    m = _read_json(os.path.join(run_dir, "manifest.json"), {})
    if m.get("status") != "finished":
        return False
    cfg = _read_json(os.path.join(run_dir, "config.json"))
    try:
        return cfg is not None and config_hash(cfg) == config_hash(load_config(overrides=overrides))
    except Exception:
        return False


def child_env(threads):
    return dict(os.environ, OMP_NUM_THREADS=str(threads), MKL_NUM_THREADS=str(threads), PYTHONUNBUFFERED="1",
                PYTHONIOENCODING="utf-8", FOR_DISABLE_CONSOLE_CTRL_HANDLER="1")


def child_flags():
    return 0x08000000 if os.name == "nt" else 0          # CREATE_NO_WINDOW: no console to be closed


def run_one(name, overrides, out_dir, threads, log, retries=1):
    run_dir = os.path.join(out_dir, name)
    if run_is_done(run_dir, overrides):
        log(f"  {name}: already finished, skipped")
        return name, 0, 0.0
    stale = _read_json(os.path.join(run_dir, "manifest.json"), {}).get("status")
    if stale in ("running", "failed"):
        log(f"  {name}: previous attempt left status '{stale}', starting again")
    os.makedirs(out_dir, exist_ok=True)
    cmd = [sys.executable, "-m", "qnegan.pipeline", "--name", name,
           "--set", f"out_dir={out_dir}", f"runtime.threads={threads}", *overrides]
    t0, rc = time.time(), -1
    for attempt in range(1, retries + 2):
        with open(os.path.join(out_dir, f"{name}.log"), "a", encoding="utf-8") as logf:
            logf.write(f"\n===== attempt {attempt} started {time.strftime('%Y-%m-%d %H:%M:%S')} =====\n")
            logf.flush()
            rc = subprocess.call(cmd, stdout=logf, stderr=subprocess.STDOUT, env=child_env(threads), cwd=ROOT,
                                 stdin=subprocess.DEVNULL, creationflags=child_flags())
            logf.write(f"===== attempt {attempt} exit code {rc} =====\n")
        if rc == 0:
            break
        log(f"  {name}: attempt {attempt} failed (exit {rc})" + (", retrying" if attempt <= retries else ""))
    log(f"  {name}: {'ok' if rc == 0 else f'FAILED (exit {rc})'} in {(time.time() - t0) / 60:.1f} min")
    return name, rc, time.time() - t0


def run_grid(plan="main", seeds=(0,), workers=None, out_dir="results/finance", extra=(), smoke=False, log=print,
             threads=None, retries=1, dry_run=False):
    out_dir = resolve_path(out_dir)
    configs = PLANS[plan]
    workers = workers or max(1, min(len(configs) * len(seeds), (os.cpu_count() or 2) // 2))
    threads = threads or max(1, (os.cpu_count() or 2) // workers)
    extra = list(extra) + (SMOKE_SET if smoke else [])
    jobs = [(f"{c}_s{s}", ov + [f"seed={s}"] + extra) for c, ov in configs.items() for s in seeds]
    if plan.startswith("v4") and plan != "v4_smoke":
        # priority order: plan section first (items 11, 12, 13, 14, 17), then seed, slowest first
        section = {k: i for i, name in enumerate(V4_ORDER) for k in PLANS[name]}
        jobs.sort(key=lambda j: (section.get(j[0].rsplit("_s", 1)[0], 99), int(j[0].rsplit("_s", 1)[1]),
                                 -estimate_minutes(j[0])))
    else:
        jobs.sort(key=lambda j: (not j[0].startswith("quantum"), j[0]))    # slowest first
    todo = [j for j in jobs if not run_is_done(os.path.join(out_dir, j[0]), j[1])]
    est = sum(estimate_minutes(j[0]) for j in todo) / workers if not smoke else 0
    log(f"{len(jobs)} runs ({len(jobs) - len(todo)} already finished), {workers} in parallel x {threads} threads; "
        f"estimated wall clock {est / 60:.1f} h; logs in {out_dir}")
    if dry_run:
        for name, _ in todo:
            log(f"  todo: {name} (~{estimate_minutes(name)} min)")
        return []
    with ThreadPoolExecutor(workers) as pool:
        results = list(pool.map(lambda j: run_one(*j, out_dir, threads, log, retries), jobs))
    failed = [n for n, rc, _ in results if rc != 0]
    collect(out_dir, log=log)
    return failed


# --------------------------------------------------------------------------- aggregation


def config_label(run, model):
    cfg = run.rsplit("_s", 1)[0]
    return f"{cfg} · {model.replace('QNE-GAN ', '')}"


def kupiec_pass_share(df, col="kupiec_p_99", level=0.05):
    return float((df[col].astype(float) > level).mean()) if col in df and len(df) else float("nan")


def aggregate(df):
    """Mean, std and 95% t-interval across seeds for every (configuration, model)."""
    if df.empty:
        return df
    df = df.copy()
    df["label"] = [config_label(r, m) if g else m for r, m, g in zip(df["run"], df["model"], df["is_gan"].astype(bool), strict=False)]
    df = df[df["is_gan"].astype(bool) | ~df.duplicated(["label", "seed"])]      # baselines repeat in every run
    cols = [c for c in KEY_COLS if c in df]
    rows = []
    for label, g in df.groupby("label"):
        n = g["seed"].nunique()
        row = {"model": label, "is_gan": bool(g["is_gan"].iloc[0]), "seeds": int(n)}
        for c in cols:
            v = g[c].astype(float).dropna().values
            if len(v) == 0:
                continue
            m = v.mean()
            sd = v.std(ddof=1) if len(v) > 1 else 0.0
            half = stats.t.ppf(0.975, len(v) - 1) * sd / np.sqrt(len(v)) if len(v) > 1 else 0.0
            row.update({c: m, f"{c}_sd": sd, f"{c}_ci95": half})
        row["kupiec_pass_share"] = kupiec_pass_share(g)
        rows.append(row)
    return pd.DataFrame(rows).set_index("model").sort_values("fz0")


def format_table(agg, cols=None):
    cols = cols or ["seeds", "exc_rate_99", "kupiec_p_99", "christ_cc_p_99", "max_exceptions_250d",
                    "pct_red", "mean_var_99", "es_z2", "fz0", "dm_p_vs_fhs", "asset_exc_99_max"]
    out = pd.DataFrame(index=agg.index)
    for c in cols:
        if c not in agg:
            continue
        if c == "seeds":
            out[c] = agg[c].astype(int)
            continue
        ci = agg.get(f"{c}_ci95")
        out[c] = [(f"{m:.4g} ± {h:.2g}" if (h is not None and h > 0) else f"{m:.4g}") if pd.notna(m) else ""
                  for m, h in zip(agg[c], ci if ci is not None else [0] * len(agg), strict=False)]
    return out


def collect(out_dir="results/finance", log=print):
    out_dir = resolve_path(out_dir)
    tables = {}
    for split in ("val", "test"):
        agg = aggregate(results_table(out_dir, split))
        if agg.empty:
            continue
        agg.to_csv(os.path.join(out_dir, f"comparison_{split}.csv"), encoding="utf-8-sig")
        fmt = format_table(agg)
        with open(os.path.join(out_dir, f"comparison_{split}.md"), "w", encoding="utf-8") as f:
            f.write(fmt.to_markdown())
        tables[split] = agg
        with pd.option_context("display.width", 250, "display.max_columns", 30):
            log(f"\n=== {split} (mean ± 95% CI across seeds) ===\n{fmt}")
    runs, champ = rebuild(out_dir)
    if champ:
        log(f"champion: {champ['run']} · {champ['model']}  ({champ['rule']})")
    try:
        from qnegan.report import build_report
        path = build_report(out_dir)
        log(f"report: {path}")
    except Exception as e:                       # the report must never hide the results
        log(f"report generation failed: {type(e).__name__}: {e}")
    return tables
