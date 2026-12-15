"""Throughput benchmark: training steps/sec per configuration and scenario generation speed.

  qnegan benchmark --steps 30

Also times the extragradient step with the old deepcopy-based state restore so the
speed-up of the in-place snapshot is measured, not assumed.
"""
import copy
import time

import torch

from qnegan.config import load_config
from qnegan.device import describe, resolve_device
from qnegan.finance.models import ClassicalGenerator, ConditionalDiscriminator, HybridQuantumGenerator, generate
from qnegan.nash import GameTrainer


def _legacy(tr):
    """Reproduce the v2 extragradient restore (deepcopy of the optimiser state)."""
    tr._snapshot = lambda opt, params: (copy.deepcopy(opt.state_dict()), [p.detach().clone() for p in params])

    def restore(opt, params, snap):
        sd, vals = snap
        with torch.no_grad():
            for p, v in zip(params, vals, strict=False):
                p.copy_(v)
        opt.load_state_dict(sd)
    tr._restore = restore


def bench_train(gen, method, gamma, steps, device, batch=256, legacy=False, d=8, k=5):
    torch.manual_seed(0)
    G = (HybridQuantumGenerator(d, k) if gen == "quantum" else ClassicalGenerator(d, k, latent_dim=11)).to(device)
    D = ConditionalDiscriminator(d, k).to(device)
    tr = GameTrainer(G, D, method, 5e-3, 5e-4, gamma, grad_clip=10.0)
    if legacy:
        _legacy(tr)
    x, c = torch.randn(batch, d, device=device), torch.randn(batch, k, device=device)
    for _ in range(3):                                     # warm-up
        tr.step((x, c), G.sample_latent(batch, device=device))
    if device.type == "cuda":
        torch.cuda.synchronize()
    t0 = time.perf_counter()
    for _ in range(steps):
        tr.step((x, c), G.sample_latent(batch, device=device))
    if device.type == "cuda":
        torch.cuda.synchronize()
    return steps / (time.perf_counter() - t0)


def bench_generate(gen, device, n=200_000, k=5):
    G = (HybridQuantumGenerator(8, k) if gen == "quantum" else ClassicalGenerator(8, k, latent_dim=11)).to(device).eval()
    c = torch.randn(100, k)
    generate(G, c, 100)
    t0 = time.perf_counter()
    generate(G, c, n // 100)
    return n / (time.perf_counter() - t0)


def run(steps=30, device="auto", log=print):
    dev = resolve_device(load_config()["runtime"]["device"] if device == "auto" else device)
    log(f"device: {describe(dev)}  threads: {torch.get_num_threads()}")
    rows = []
    for gen in ("quantum", "classical"):
        for method, gamma in [("altgd", 0.0), ("optimistic", 0.0), ("extragrad", 0.1)]:
            sps = bench_train(gen, method, gamma, steps, dev)
            row = {"generator": gen, "method": method, "gamma": gamma, "steps_per_s": round(sps, 2)}
            if method == "extragrad":
                old = bench_train(gen, method, gamma, steps, dev, legacy=True)
                row.update({"v2_steps_per_s": round(old, 2), "speedup": round(sps / old, 2)})
            rows.append(row)
            log(f"  train  {gen:9s} {method:10s} γ={gamma:<4} {sps:8.2f} steps/s"
                + (f"   (v2 restore: {row['v2_steps_per_s']:.2f}, x{row['speedup']:.2f})" if "speedup" in row else ""))
        g = bench_generate(gen, dev)
        rows.append({"generator": gen, "method": "generate", "samples_per_s": round(g)})
        log(f"  sample {gen:9s} {g:12,.0f} scenarios/s")
    return rows
