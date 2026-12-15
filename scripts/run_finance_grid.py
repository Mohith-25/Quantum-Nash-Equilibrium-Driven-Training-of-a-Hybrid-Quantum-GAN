"""Run the main finance comparison and build one combined table.

  python scripts/run_finance_grid.py --seeds 0 1 2 --workers 4
  python scripts/run_finance_grid.py --collect-only          # just rebuild the tables

Configurations (each also reports the four industry baselines):
  quantum   + QNE (extragradient + consensus + PSRO Nash mixture)
  quantum   + standard Alt-GDA
  classical + QNE
  classical + standard Alt-GDA
"""
import argparse
import glob
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIGS = {
    "quantum_qne":     ["model.generator=quantum", "train.method=extragrad", "train.gamma=0.1", "psro.enabled=true"],
    "quantum_altgd":   ["model.generator=quantum", "train.method=altgd", "train.gamma=0", "psro.enabled=false"],
    "classical_qne":   ["model.generator=classical", "train.method=extragrad", "train.gamma=0.1", "psro.enabled=true"],
    "classical_altgd": ["model.generator=classical", "train.method=altgd", "train.gamma=0", "psro.enabled=false"],
}
KEY_COLS = ["exc_rate_99", "kupiec_p_99", "christ_cc_p_99", "max_exceptions_250d", "pct_red",
            "exc_rate_95", "kupiec_p_95", "mean_var_99", "es_z2", "fz0", "pinball_99",
            "w1_portfolio", "kurtosis_abs_err", "corr_err"]


def run_one(name, overrides, seed, out_dir, extra):
    env = dict(os.environ, OMP_NUM_THREADS="1", MKL_NUM_THREADS="1")
    run = f"{name}_s{seed}"
    log = open(os.path.join(out_dir, f"{run}.log"), "w")
    cmd = [sys.executable, os.path.join(ROOT, "scripts", "run_finance.py"), "--name", run,
           "--set", f"seed={seed}", f"out_dir={out_dir}", *overrides, *extra]
    rc = subprocess.call(cmd, stdout=log, stderr=subprocess.STDOUT, env=env, cwd=ROOT)
    return run, rc


def collect(out_dir, split):
    frames = []
    for path in glob.glob(os.path.join(out_dir, "*", f"backtest_{split}.csv")):
        run = os.path.basename(os.path.dirname(path))
        cfg_name, seed = run.rsplit("_s", 1)
        t = pd.read_csv(path, index_col=0)
        for model, row in t.iterrows():
            is_gan = model.startswith("QNE-GAN")
            label = f"{cfg_name} · {model.replace('QNE-GAN ', '')}" if is_gan else model
            frames.append({"model": label, "seed": int(seed), "is_gan": is_gan, **row.to_dict()})
    if not frames:
        return None
    df = pd.DataFrame(frames)
    df = df[df.is_gan | ~df.duplicated(["model", "seed"])]          # baselines identical across runs
    cols = [c for c in KEY_COLS if c in df]
    mean = df.groupby("model")[cols].mean()
    std = df.groupby("model")[cols].std().fillna(0)
    n = df.groupby("model")["seed"].nunique()
    table = mean.copy()
    for c in cols:
        table[c] = [f"{m:.4g} ± {s:.2g}" if n[i] > 1 else f"{m:.4g}" for i, m, s in zip(mean.index, mean[c], std[c], strict=False)]
    table.insert(0, "seeds", n)
    table = table.loc[mean.sort_values("fz0").index]                # best joint VaR/ES score first
    table.to_csv(os.path.join(out_dir, f"comparison_{split}.csv"), encoding="utf-8-sig")
    with open(os.path.join(out_dir, f"comparison_{split}.md"), "w", encoding="utf-8") as f:
        f.write(table.to_markdown())
    return table


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--seeds", nargs="+", type=int, default=[0])
    p.add_argument("--configs", nargs="+", default=list(CONFIGS))
    p.add_argument("--workers", type=int, default=4)
    p.add_argument("--out", default=os.path.join(ROOT, "results", "finance"))
    p.add_argument("--set", nargs="*", default=[], help="extra overrides for every run")
    p.add_argument("--collect-only", action="store_true")
    a = p.parse_args()
    os.makedirs(a.out, exist_ok=True)

    if not a.collect_only:
        jobs = [(c, CONFIGS[c], s) for c in a.configs for s in a.seeds]
        print(f"{len(jobs)} runs, {a.workers} at a time; logs in {a.out}/*.log", flush=True)
        with ThreadPoolExecutor(a.workers) as pool:
            for run, rc in pool.map(lambda j: run_one(*j, a.out, a.set), jobs):
                print(f"  {run}: {'ok' if rc == 0 else f'FAILED (exit {rc})'}", flush=True)

    for split in ("val", "test"):
        t = collect(a.out, split)
        if t is not None:
            with pd.option_context("display.width", 250, "display.max_columns", 30):
                print(f"\n=== {split} ===\n{t}")


if __name__ == "__main__":
    main()
