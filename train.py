"""Train one GAN configuration and save history, metrics and sample plots.

Examples
  python train.py --exp ring --gen quantum --method extragrad --gamma 0.1
  python train.py --exp digits --gen quantum --method altgd --steps 1500
"""
import argparse
import json
import os
import time

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import torch

from qnegan.data import DigitsData, RingData
from qnegan.metrics import duality_gap, mmd_rbf, ring_metrics
from qnegan.models import ClassicalGenerator, Discriminator, n_params
from qnegan.nash import METHODS, OPTIMIZERS, GameTrainer
from qnegan.quantum import PatchQuantumGenerator, RingQuantumGenerator

DEFAULTS = {
    "ring":   {"steps": 2000, "batch": 128, "lr_g": 1e-2, "lr_d": 1e-3},
    "digits": {"steps": 1500, "batch": 32,  "lr_g": 1e-2, "lr_d": 1e-3},
}


def build(cfg):
    if cfg["exp"] == "ring":
        data = RingData()
        if cfg["gen"] == "quantum":
            G = RingQuantumGenerator(n_qubits=4, n_layers=cfg["layers"] or 4, shots=cfg["shots"])
        else:
            G = ClassicalGenerator(latent_dim=4, out_dim=2, hidden=(4,))
        D = Discriminator(2, hidden=(64, 64))
    else:
        data = DigitsData(digit=None if cfg["digit"] < 0 else cfg["digit"])
        if cfg["gen"] == "quantum":
            G = PatchQuantumGenerator(n_qubits=5, n_ancilla=1, depth=cfg["layers"] or 6,
                                      n_gen=4, shots=cfg["shots"])
        else:
            G = ClassicalGenerator(latent_dim=5, out_dim=64, hidden=(2,), sigmoid=True)
        D = Discriminator(64, hidden=(64, 16))
    return data, G, D


def evaluate(cfg, data, G, D):
    n = 2000 if cfg["exp"] == "ring" else 500
    with torch.no_grad():
        fake = G(G.sample_latent(n))
    out = {"mmd": mmd_rbf(fake, data.sample(n))}
    if cfg["exp"] == "ring":
        out.update(ring_metrics(fake, data))
    out["duality_gap"] = duality_gap(G, D, data, k=cfg["gap_steps"],
                                     lr_g=cfg["lr_g"], lr_d=cfg["lr_d"])
    return out, fake


def save_samples(cfg, data, fake, path, title):
    fig = plt.figure(figsize=(4, 4))
    if cfg["exp"] == "ring":
        real = data.sample(1000)
        plt.scatter(real[:, 0], real[:, 1], s=2, c="lightgray", label="real")
        plt.scatter(fake[:1000, 0], fake[:1000, 1], s=2, c="tab:blue", label="generated")
        plt.xlim(-1.6, 1.6); plt.ylim(-1.6, 1.6); plt.gca().set_aspect("equal")
        plt.legend(loc="upper right", fontsize=7)
    else:
        grid = fake[:16].view(4, 4, 8, 8).permute(0, 2, 1, 3).reshape(32, 32)
        plt.imshow(grid, cmap="gray"); plt.axis("off")
    plt.title(title, fontsize=9)
    fig.savefig(path, dpi=130, bbox_inches="tight")
    plt.close(fig)


def run(cfg):
    torch.manual_seed(cfg["seed"])
    data, G, D = build(cfg)
    trainer = GameTrainer(G, D, cfg["method"], cfg["lr_g"], cfg["lr_d"], cfg["gamma"])
    name = cfg.get("name") or f'{cfg["exp"]}_{cfg["gen"]}_{cfg["method"]}_g{cfg["gamma"]}_s{cfg["seed"]}'
    if cfg["layers"]:
        name += f'_L{cfg["layers"]}'
    out_dir = os.path.join(cfg["out"], name)
    os.makedirs(out_dir, exist_ok=True)
    print(f"[{name}] G params={n_params(G)}  D params={n_params(D)}")

    history, evals, t0 = [], [], time.time()
    for step in range(1, cfg["steps"] + 1):
        st = trainer.step(data.sample(cfg["batch"]), G.sample_latent(cfg["batch"]))
        st["step"] = step
        history.append(st)
        if step % cfg["eval_every"] == 0 or step == cfg["steps"]:
            m, fake = evaluate(cfg, data, G, D)
            m["step"], m["time"] = step, time.time() - t0
            evals.append(m)
            print("  " + "  ".join(f"{k}={v:.4g}" if isinstance(v, float) else f"{k}={v}"
                                   for k, v in m.items()))
    save_samples(cfg, data, fake, os.path.join(out_dir, "samples.png"), name)
    final = dict(evals[-1], g_params=n_params(G), d_params=n_params(D),
                 sec_per_step=(time.time() - t0) / cfg["steps"])
    with open(os.path.join(out_dir, "result.json"), "w") as f:
        json.dump({"config": cfg, "final": final, "evals": evals, "history": history}, f)
    torch.save({"G": G.state_dict(), "D": D.state_dict()}, os.path.join(out_dir, "model.pt"))
    return {"config": cfg, "final": final, "evals": evals, "history": history, "dir": out_dir}


def parse(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--exp", choices=["ring", "digits"], default="ring")
    p.add_argument("--gen", choices=["quantum", "classical"], default="quantum")
    p.add_argument("--method", choices=list(METHODS) + list(OPTIMIZERS), default="extragrad",
                   help="update rule (v3 names) or optimizer registry name (alt_gda, sim_gda, optimistic, extragradient, qne)")
    p.add_argument("--gamma", type=float, default=0.0, help="consensus-optimisation weight")
    p.add_argument("--steps", type=int)
    p.add_argument("--batch", type=int)
    p.add_argument("--lr-g", dest="lr_g", type=float)
    p.add_argument("--lr-d", dest="lr_d", type=float)
    p.add_argument("--layers", type=int, default=0, help="circuit layers (0 = default)")
    p.add_argument("--shots", type=int, default=0, help="simulate finite shots (0 = exact)")
    p.add_argument("--digit", type=int, default=0, help="digit class, -1 = all")
    p.add_argument("--eval-every", dest="eval_every", type=int, default=250)
    p.add_argument("--gap-steps", dest="gap_steps", type=int, default=50)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--out", default="results")
    cfg = vars(p.parse_args(argv))
    for k, v in DEFAULTS[cfg["exp"]].items():
        if cfg[k] is None:
            cfg[k] = v
    return cfg


if __name__ == "__main__":
    run(parse())
