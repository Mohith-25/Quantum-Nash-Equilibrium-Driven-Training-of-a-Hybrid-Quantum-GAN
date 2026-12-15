"""Consensus-weight (gamma) x circuit-depth sweep for the quantum ring generator.

  python sweep.py                       # default grid, 3 seeds
  python sweep.py --gammas 0.01 0.1 --layers 4 6 --seeds 0

Each depth also runs the Alt-GDA and Optimistic baselines so comparisons are
made at equal circuit capacity. Writes results/sweep/sweep.csv and heatmaps.
"""
import argparse
import csv
import os
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from run_experiments import _init_worker, _run

METRICS = ["modes_covered", "hq_frac", "mmd", "duality_gap", "sec_per_step"]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--gammas", nargs="+", type=float, default=[0.01, 0.03, 0.1, 0.3])
    p.add_argument("--layers", nargs="+", type=int, default=[4, 6, 8])
    p.add_argument("--seeds", nargs="+", type=int, default=[0, 1, 2])
    p.add_argument("--steps", type=int, default=2000)
    p.add_argument("--workers", type=int, default=max(1, (os.cpu_count() or 2) - 1))
    p.add_argument("--out", default=os.path.join("results", "sweep"))
    a = p.parse_args()
    os.makedirs(a.out, exist_ok=True)

    settings = [(f"QNE γ={g:g}", "extragrad", g) for g in a.gammas]
    settings += [("Alt-GDA", "altgd", 0.0), ("Optimistic", "optimistic", 0.0)]
    jobs = []
    for L in a.layers:
        for label, method, g in settings:
            for s in a.seeds:
                argv = ["--exp", "ring", "--gen", "quantum", "--method", method, "--gamma", str(g),
                        "--layers", str(L), "--seed", str(s), "--steps", str(a.steps),
                        "--eval-every", "500", "--out", a.out]
                jobs.append(((L, label), argv))
    print(f"{len(jobs)} runs on {a.workers} worker(s)")

    res = defaultdict(list)
    with ProcessPoolExecutor(a.workers, initializer=_init_worker) as pool:
        futs = [(k, pool.submit(_run, argv)) for k, argv in jobs]
        for k, f in futs:
            res[k].append(f.result()["final"])

    rows = []
    for (L, label), finals in sorted(res.items(), key=lambda kv: (kv[0][0], kv[0][1])):
        row = {"layers": L, "setting": label}
        for m in METRICS:
            v = [f[m] for f in finals]
            row[m + "_mean"], row[m + "_std"] = float(np.mean(v)), float(np.std(v))
        rows.append(row)
    with open(os.path.join(a.out, "sweep.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)

    labels = [s[0] for s in settings]
    fig, axes = plt.subplots(1, 4, figsize=(20, 4.5))
    for ax, m in zip(axes, ["mmd", "duality_gap", "modes_covered", "hq_frac"]):
        grid = np.array([[next(r[m + "_mean"] for r in rows if r["layers"] == L and r["setting"] == lab)
                          for lab in labels] for L in a.layers])
        im = ax.imshow(grid, cmap="viridis_r" if m in ("mmd", "duality_gap") else "viridis", aspect="auto")
        ax.set_xticks(range(len(labels)), labels, rotation=35, ha="right", fontsize=8)
        ax.set_yticks(range(len(a.layers)), [f"L={L}" for L in a.layers])
        for i in range(grid.shape[0]):
            for j in range(grid.shape[1]):
                ax.text(j, i, f"{grid[i, j]:.2f}", ha="center", va="center", fontsize=8, color="w")
        ax.set_title(m + (" (lower better)" if m in ("mmd", "duality_gap") else " (higher better)"))
        fig.colorbar(im, ax=ax, shrink=0.8)
    fig.tight_layout()
    fig.savefig(os.path.join(a.out, "sweep_heatmaps.png"), dpi=130)
    print(f"Saved {a.out}/sweep.csv and sweep_heatmaps.png")


if __name__ == "__main__":
    main()
