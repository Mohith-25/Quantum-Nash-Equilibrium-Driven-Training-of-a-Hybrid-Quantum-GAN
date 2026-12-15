"""E1 / E2: classical surrogate of the circuit and head-only condition routing."""
import math
import os

import pytest
import torch

from qnegan.config import config_hash, load_config
from qnegan.finance.models import HybridQuantumGenerator, SurrogateGenerator, build_generator, count_params


def _gen(**m):
    base = {"generator": "quantum", "n_qubits": 6, "n_layers": 4, "head_hidden": 64}
    return build_generator({**base, **m}, 8, 5)


@pytest.mark.parametrize("gen", ["quantum", "surrogate"])
def test_head_route_ignores_condition_inside_the_latent_features(gen):
    G = _gen(generator=gen, cond_route="head")
    assert G.cond_proj is None
    z = G.sample_latent(16)
    c1, c2 = torch.randn(16, 5), 50 * torch.randn(16, 5)      # far out-of-range conditions
    feats = G.quantum_features if gen == "quantum" else G.features
    assert torch.allclose(feats(z, c1), feats(z, c2))
    assert torch.isfinite(G(z, c2)).all()


@pytest.mark.parametrize("gen", ["quantum", "surrogate"])
def test_circuit_route_is_periodic_in_the_condition(gen):
    """The defect E2 targets: shifting the condition by one rotation period leaves the latent features unchanged."""
    G = _gen(generator=gen)
    with torch.no_grad():                    # condition 0 drives every angle with unit weight
        G.cond_proj.weight.zero_()
        G.cond_proj.weight[:, 0] = 1.0
    z, c = G.sample_latent(8), torch.randn(8, 5)
    dc = torch.zeros(5)
    dc[0] = 2 * math.pi                      # e.g. a volatility condition 2*pi s.d. further out
    feats = G.quantum_features if gen == "quantum" else G.features
    assert torch.allclose(feats(z, c), feats(z, c + dc), atol=1e-4)


def test_surrogate_shape_latent_and_size():
    G = _gen(generator="surrogate")
    assert isinstance(G, SurrogateGenerator) and G.latent_dim == 6
    z = G.sample_latent(1000)
    assert z.abs().max() <= math.pi
    assert G(z, torch.randn(1000, 5)).shape == (1000, 8)
    q = count_params(_gen())
    assert abs(count_params(G) - q) / q < 0.05                  # same head, comparable size


def test_default_route_keeps_v4_configs_and_hashes():
    G = _gen()
    assert isinstance(G, HybridQuantumGenerator) and G.cond_route == "circuit" and G.cond_proj is not None
    cfg = load_config()
    old = {**cfg, "model": {k: v for k, v in cfg["model"].items() if k != "cond_route"}}
    assert config_hash(cfg) == config_hash(old)                # finished v4 runs are not re-run
    assert config_hash(load_config(overrides=["model.cond_route=head"])) != config_hash(cfg)


def test_v4_run_still_counts_as_finished():
    from qnegan.grid import V4_OPT, run_is_done
    run = os.path.join("results", "finance_v4", "quantum6_qne_s0")
    if not os.path.exists(os.path.join(run, "manifest.json")):
        pytest.skip("v4 results not present")
    assert run_is_done(run, V4_OPT["quantum6_qne"] + ["seed=0"])


@pytest.mark.parametrize("gen", ["quantum", "surrogate"])
def test_bounded_route_cannot_wrap_and_matches_circuit_near_zero(gen):
    """E2b: offsets stay inside (-pi/2, pi/2), so a 2*pi condition shift changes the features,
    and small conditions give the same features as the unbounded circuit route."""
    G = _gen(generator=gen, cond_route="bounded")
    with torch.no_grad():
        G.cond_proj.weight.zero_()
        G.cond_proj.weight[:, 0] = 1.0
    z, c = G.sample_latent(8), torch.randn(8, 5)
    dc = torch.zeros(5)
    dc[0] = 2 * math.pi
    feats = G.quantum_features if gen == "quantum" else G.features
    assert not torch.allclose(feats(z, c), feats(z, c + dc), atol=1e-4)
    from qnegan.finance.models import COND_BOUND, _cond_offsets
    assert _cond_offsets(G, 1e3 * torch.randn(64, 5)).abs().max() < COND_BOUND + 1e-6
    small = 1e-3 * torch.randn(8, 5)
    G.cond_route = "circuit"
    ref = feats(z, small)
    G.cond_route = "bounded"
    assert torch.allclose(feats(z, small), ref, atol=1e-6)
