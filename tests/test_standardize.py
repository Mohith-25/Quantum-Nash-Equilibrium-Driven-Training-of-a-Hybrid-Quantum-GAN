"""risk.standardize: per-day, per-asset standardised scenarios (scoring option)."""
import pytest
import torch

from qnegan.config import config_hash, load_config
from qnegan.finance.models import build_generator, generate, standardize_scenarios
from qnegan.pipeline import reevaluate


def test_standardize_scenarios_moments():
    x = 3.0 + 0.2 * torch.randn(7, 500, 4)
    z = standardize_scenarios(x)
    assert torch.allclose(z.mean(1), torch.zeros(7, 4), atol=1e-5)
    assert torch.allclose(z.std(1), torch.ones(7, 4), atol=1e-5)


def test_generate_flag_standardizes_each_condition():
    G = build_generator({"generator": "classical", "n_qubits": 6, "head_hidden": 16}, 3, 5)
    c = 5 * torch.randn(4, 5)
    torch.manual_seed(0)
    raw = generate(G, c, 300)
    torch.manual_seed(0)
    std = generate(G, c, 300, standardize=True)
    assert torch.allclose(std, standardize_scenarios(raw), atol=1e-6)
    assert torch.allclose(std.std(1), torch.ones(4, 3), atol=1e-5)


def test_default_keeps_config_hash():
    cfg = load_config()
    assert cfg["risk"]["standardize"] is False
    old = {**cfg, "risk": {k: v for k, v in cfg["risk"].items() if k != "standardize"}}
    assert config_hash(cfg) == config_hash(old)
    assert config_hash(load_config(overrides=["risk.standardize=true"])) != config_hash(cfg)


def test_reevaluate_rejects_non_scoring_overrides(tmp_path):
    with pytest.raises(ValueError, match="risk"):
        reevaluate(str(tmp_path), overrides=["model.n_qubits=8"])


def test_mixture_members_standardized_before_mixing():
    from qnegan.finance.models import _member_counts
    from qnegan.finance.psro import MixtureGenerator
    torch.manual_seed(0)
    a = build_generator({"generator": "classical", "n_qubits": 6, "head_hidden": 16}, 3, 5)
    b = build_generator({"generator": "classical", "n_qubits": 6, "head_hidden": 16}, 3, 5)
    with torch.no_grad():                         # member b: 1000x the scale of member a
        b.head[-1].weight.mul_(1000)
        b.head[-1].bias.add_(50)
    M = MixtureGenerator([a, b], [0.9, 0.1])
    x = generate(M, torch.randn(3, 5), 1000, standardize=True)
    assert x.shape == (3, 1000, 3)
    assert x.abs().max() < 10                     # no member dominates: every draw is on a unit scale
    assert torch.allclose(x.mean(1), torch.zeros(3, 3), atol=1e-4)
    assert torch.allclose(x.std(1), torch.ones(3, 3), atol=1e-2)
    assert _member_counts([0.9, 0.1], 1000).tolist() == [900, 100]
    assert _member_counts([0.999, 0.001], 1000).tolist() == [1000, 0]   # 1 draw cannot be standardised
    assert int(_member_counts([0.5, 0.3, 0.2], 7).sum()) == 7
