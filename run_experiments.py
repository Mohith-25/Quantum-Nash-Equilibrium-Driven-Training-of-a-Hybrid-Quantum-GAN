"""Run the full comparison grid and produce the summary table and figures.

  python run_experiments.py --exp ring --seeds 0 1 2
  python run_experiments.py --exp digits --seeds 0 1 2 --steps 1000
  python run_experiments.py --exp ring --gens quantum --shots 1000   # shot-noise ablation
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

from train import parse, run

# (label, method, consensus gamma). The last row is the proposed QNE optimiser.
CONFIGS = [
    ("Alt-GDA (standard)", "altgd", 0.0),
    ("Sim-GDA", "simgd", 0.0),
    ("Optimistic", "optimistic", 0.0),
    ("Extragradient", "extragrad", 0.0),
    ("QNE: Extragrad+Consensus", "extragrad", 0.1),
]


def _init_worker():
    import torch
    torch.set_num_threads(1)  # tiny models: one thread per process is fastest


def _run(argv):
    return run(parse(argv))


def _existing(out, exp, gen, method, gamma, seed):
    """Result of a finished run (for --skip-existing), or None."""
    import json
    path = os.path.join(out, f"{exp}_{gen}_{method}_g{gamma}_s{seed}", "result.json")
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    return None


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--exp", choices=["ring", "digits"], default="ring")
    p.add_argument("--gens", nargs="+", default=["quantum", "classical"])
    p.add_argument("--seeds", nargs="+", type=int, default=[0, 1, 2])
    p.add_argument("--steps", type=int)
    p.add_argument("--shots", type=int, default=0)
    p.add_argument("--gamma", type=float, default=0.1, help="gamma for the QNE row")
    p.add_argument("--eval-every", dest="eval_every", type=int, default=250)
    p.add_argument("--workers", type=int, default=max(1, (os.cpu_count() or 2) - 2),
                   help="parallel training processes")
    p.add_argument("--out", default=None)
    p.add_argument("--skip-existing", action="store_true", help="reuse finished runs (resume an interrupted grid)")
    a = p.parse_args()
    out = a.out or os.path.join("results", f"{a.exp}{'_shots' + str(a.shots) if a.shots else ''}")
    os.makedirs(out, exist_ok=True)

    jobs = []
    for gen in a.gens:
        for label, method, gamma in CONFIGS:
            gamma = a.gamma if gamma > 0 else 0.0
            for seed in a.seeds:
                argv = ["--exp", a.exp, "--gen", gen, "--method", method, "--gamma", str(gamma),
                        "--seed", str(seed), "--shots", str(a.shots), "--out", out,
                        "--eval-every", str(a.eval_every)]
                if a.steps:
                    argv += ["--steps", str(a.steps)]
                done = _existing(out, a.exp, gen, method, gamma, seed) if a.skip_existing else None
                jobs.append(((gen, label), argv, done))
    todo = [j for j in jobs if j[2] is None]
    print(f"{len(jobs)} runs ({len(jobs) - len(todo)} reused) on {a.workers} worker(s)")
    runs = defaultdict(list)
    with ProcessPoolExecutor(a.workers, initializer=_init_worker) as pool:
        futures = [(key, pool.submit(_run, argv) if done is None else None, done) for key, argv, done in jobs]
        for key, fut, done in futures:
            runs[key].append(done if fut is None else fut.result())

    # ---- summary table ------------------------------------------------------
    keys = ["modes_covered", "hq_frac", "mode_kl", "mmd", "duality_gap", "sec_per_step", "g_params"]
    rows = []
    for (gen, label), rs in runs.items():
        row = {"generator": gen, "optimiser": label}
        for k in keys:
            vals = [r["final"][k] for r in rs if k in r["final"]]
            if vals:
                row[k] = f"{np.mean(vals):.4f} ± {np.std(vals):.4f}"
        rows.append(row)
    cols = ["generator", "optimiser"] + [k for k in keys if k in rows[0]]
    with open(os.path.join(out, "summary.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader(); w.writerows(rows)
    print("\n" + " | ".join(cols))
    for r in rows:
        print(" | ".join(str(r.get(c, "")) for c in cols))

    # ---- curves: duality gap, MMD, game-gradient norm ------------------------
    for gen in a.gens:
        fig, ax = plt.subplots(1, 3, figsize=(15, 4))
        for label, _, _ in CONFIGS:
            rs = runs[(gen, label)]
            steps = [e["step"] for e in rs[0]["evals"]]
            for i, k in enumerate(["duality_gap", "mmd"]):
                v = np.array([[e[k] for e in r["evals"]] for r in rs])
                ax[i].plot(steps, v.mean(0), label=label)
                ax[i].fill_between(steps, v.mean(0) - v.std(0), v.mean(0) + v.std(0), alpha=0.15)
            g = np.array([[h["grad_norm2"] for h in r["history"]] for r in rs]).mean(0)
            win = max(1, len(g) // 50)
            ax[2].plot(np.convolve(g, np.ones(win) / win, mode="valid"), label=label)
        for axis, t in zip(ax, ["Duality gap (Nash gap)", "MMD", "Game-gradient norm ||ξ||² (smoothed)"]):
            axis.set_title(f"{a.exp} / {gen}: {t}"); axis.set_xlabel("step"); axis.set_yscale("log")
        ax[0].legend(fontsize=8)
        fig.tight_layout()
        fig.savefig(os.path.join(out, f"curves_{gen}.png"), dpi=130)
        plt.close(fig)
    print(f"\nSaved summary.csv and curves_*.png to {out}/ (per-run samples in sub-folders)")


if __name__ == "__main__":
    main()
