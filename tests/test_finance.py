"""Unit tests for the finance stack.  Run:  python -m pytest -q"""
import os

import numpy as np
import pytest
import torch

from qnegan.config import apply_overrides, load_config
from qnegan.finance import risk
from qnegan.finance.models import ClassicalGenerator, HybridQuantumGenerator, generate
from qnegan.finance.psro import MixtureGenerator, solve_zero_sum

HAS_DATA = os.path.exists(load_config()["data"]["prices_path"])


# ----------------------------------------------------------------- Nash solver
def test_matching_pennies_is_uniform():
    sigma, tau, v = solve_zero_sum([[1, -1], [-1, 1]])
    assert np.allclose(sigma, [0.5, 0.5], atol=1e-6) and np.allclose(tau, [0.5, 0.5], atol=1e-6)
    assert abs(v) < 1e-9


def test_rock_paper_scissors():
    M = np.array([[0, 1, -1], [-1, 0, 1], [1, -1, 0]])   # row player minimises
    sigma, tau, v = solve_zero_sum(M)
    assert np.allclose(sigma, 1 / 3, atol=1e-6) and np.allclose(tau, 1 / 3, atol=1e-6)


def test_dominated_strategy_gets_zero_weight():
    M = np.array([[1.0, 2.0], [3.0, 4.0]])    # row 0 dominates (always lower loss)
    sigma, tau, v = solve_zero_sum(M)
    assert sigma[0] == pytest.approx(1.0) and v == pytest.approx(2.0)


# ----------------------------------------------------------------- risk maths
def test_kupiec_accepts_correct_rate_and_rejects_wrong():
    e = np.zeros(1000, bool); e[::100] = True            # exactly 1 %
    assert risk.kupiec_pof(e, 0.99)[1] > 0.9
    e2 = np.zeros(1000, bool); e2[::20] = True           # 5 %
    assert risk.kupiec_pof(e2, 0.99)[1] < 1e-6


def test_christoffersen_detects_clustering():
    clustered = np.zeros(1000, bool); clustered[500:510] = True
    spread = np.zeros(1000, bool); spread[::100] = True
    assert risk.christoffersen(clustered, 0.99)[1] < 0.01
    assert risk.christoffersen(spread, 0.99)[1] > 0.5


def test_traffic_light_zones():
    e = np.zeros(250, bool); e[:4] = True
    assert risk.basel_traffic_light(e)["pct_green"] == 1.0
    e[:12] = True
    assert risk.basel_traffic_light(e)["pct_red"] == 1.0


def test_scenario_var_es_match_normal_theory():
    rng = np.random.default_rng(0)
    losses = rng.standard_normal((1, 400_000))
    var, es = risk.var_es_from_scenarios(losses, 0.99, 0.99)
    assert var[0] == pytest.approx(2.326, abs=0.02)
    assert es[0] == pytest.approx(2.665, abs=0.03)


def test_normal_var_es_closed_form():
    var, es = risk._normal_var_es(np.array([0.0]), np.array([1.0]), 0.975, 0.975)
    assert var[0] == pytest.approx(1.95996, abs=1e-4) and es[0] == pytest.approx(2.33780, abs=1e-4)


def test_proper_scores_prefer_true_quantile():
    rng = np.random.default_rng(1)
    losses = rng.standard_normal(200_000)
    good, bad = np.full_like(losses, 2.326), np.full_like(losses, 1.5)
    assert risk.pinball_loss(losses, good, 0.99) < risk.pinball_loss(losses, bad, 0.99)
    v, e = np.full_like(losses, 1.96), np.full_like(losses, 2.338)
    assert risk.fz0_loss(losses, v, e, 0.975) < risk.fz0_loss(losses, v * 0.7, e * 0.7, 0.975)


def test_es_z2_near_zero_when_correct():
    rng = np.random.default_rng(2)
    losses = rng.standard_normal(200_000)
    z2 = risk.acerbi_szekely_z2(losses, np.full_like(losses, 1.96), np.full_like(losses, 2.338), 0.975)
    assert abs(z2) < 0.05


def test_baselines_use_only_past_data():
    """Changing tomorrow's loss must not change today's VaR forecast."""
    rng = np.random.default_rng(3)
    h = rng.standard_normal(600) * 0.01
    v1 = risk.historical_simulation(h, 300, 250, 0.99, 0.975)[0]
    h2 = h.copy(); h2[400] = 10.0
    v2 = risk.historical_simulation(h2, 300, 250, 0.99, 0.975)[0]
    assert np.allclose(v1[:101], v2[:101])                 # forecasts for t <= 400 unchanged
    e1 = risk.ewma_riskmetrics(h, 300, 0.94, 0.99, 0.975)[0]
    e2 = risk.ewma_riskmetrics(h2, 300, 0.94, 0.99, 0.975)[0]
    assert np.allclose(e1[:101], e2[:101])


# ----------------------------------------------------------------- models
def test_generators_shapes_and_mixture():
    torch.manual_seed(0)
    q = HybridQuantumGenerator(out_dim=8, cond_dim=3, n_qubits=4, n_layers=2)
    cl = ClassicalGenerator(out_dim=8, cond_dim=3, latent_dim=q.latent_dim)
    c = torch.randn(5, 3)
    assert q(q.sample_latent(5), c).shape == (5, 8)
    assert generate(q, c, 7).shape == (5, 7, 8)
    assert cl(cl.sample_latent(5), c).shape == (5, 8)
    mix = MixtureGenerator([q, q], [0.3, 0.7])
    assert mix(mix.sample_latent(5), c).shape == (5, 8)
    feats = q.quantum_features(q.sample_latent(5), c)
    assert feats.abs().max() <= 1 + 1e-5


def test_noise_shrinks_expectations():
    torch.manual_seed(0)
    q = HybridQuantumGenerator(8, 3, n_qubits=4, n_layers=3)
    z, c = q.sample_latent(4), torch.randn(4, 3)
    clean = q.quantum_features(z, c)
    q.noise_p = 0.1
    assert torch.allclose(q.quantum_features(z, c), clean * 0.9 ** 3, atol=1e-6)


# ----------------------------------------------------------------- config & data
def test_config_overrides():
    cfg = apply_overrides(load_config(), ["train.steps=12", "model.generator=classical", "risk.alphas=[0.9]"])
    assert cfg["train"]["steps"] == 12 and cfg["model"]["generator"] == "classical"
    assert cfg["risk"]["alphas"] == [0.9]


@pytest.mark.skipif(not HAS_DATA, reason="run scripts/fetch_data.py first")
def test_no_time_leakage():
    from qnegan.finance.data import MarketData
    d = MarketData(load_config())
    assert d.train.dates.max() < d.val.dates.min() <= d.val.dates.max() < d.test.dates.min()
    # standardisation uses training statistics only
    assert np.allclose(d.train.x.std(0).numpy(), 1.0, atol=1e-3)
