"""Tests for the v3 accuracy layer: volatility filter, scoring hygiene, DM test,
calibration, PSRO sanity gate, config validation and the extragradient restore."""
import copy

import numpy as np
import pytest
import torch

from qnegan.config import ConfigError, load_config
from qnegan.finance import risk
from qnegan.finance.models import ClassicalGenerator
from qnegan.finance.psro import generator_ok
from qnegan.finance.volatility import VolFilter, fit_garch11, garch_variance
from qnegan.models import Discriminator
from qnegan.nash import GameTrainer
from qnegan.quantum import RingQuantumGenerator


# ----------------------------------------------------------------- volatility filter
def _simulate_garch(T, omega, alpha, beta, seed=0):
    rng = np.random.default_rng(seed)
    r, v = np.empty(T), omega / (1 - alpha - beta)
    for t in range(T):
        r[t] = np.sqrt(v) * rng.standard_normal()
        v = omega + alpha * r[t] ** 2 + beta * v
    return r


def test_garch_fit_recovers_parameters():
    r = _simulate_garch(6000, 2e-6, 0.08, 0.90)
    om, a, b = fit_garch11(r)
    assert a == pytest.approx(0.08, abs=0.03) and b == pytest.approx(0.90, abs=0.04)
    assert a + b < 1


@pytest.mark.parametrize("kind", ["garch", "ewma", "none"])
def test_vol_filter_has_no_look_ahead(kind):
    r = _simulate_garch(800, 2e-6, 0.08, 0.90, seed=1)[:, None].repeat(2, axis=1)
    f = VolFilter(kind).fit(r[:500])
    s1 = f.sigma(r)
    r2 = r.copy(); r2[600] = 0.5                       # shock on day 600
    s2 = f.sigma(r2)
    assert np.allclose(s1[:601], s2[:601])              # forecasts for days <= 600 unchanged
    if kind != "none":
        assert s2[601, 0] > s1[601, 0]                  # the day after reacts


def test_vol_filter_roundtrip():
    f = VolFilter("garch").fit(_simulate_garch(1500, 2e-6, 0.08, 0.9)[:, None])
    g = VolFilter.from_dict(f.to_dict())
    r = np.random.default_rng(0).standard_normal((50, 1)) * 0.01
    assert np.allclose(f.sigma(r), g.sigma(r))


def test_garch_variance_uses_only_past():
    r = np.array([0.0, 0.1, 0.0])
    v = garch_variance(r, 1e-6, 0.1, 0.8, init_var=1e-4)
    assert v[1] == pytest.approx(1e-6 + 0.1 * 0 + 0.8 * 1e-4)


# ----------------------------------------------------------------- scoring hygiene
def test_fz0_is_finite_for_broken_forecasts():
    losses = np.random.default_rng(0).standard_normal(500) * 0.01
    bad_var = np.full(500, -0.02)                       # predicts a gain at the 97.5% level
    bad_es = np.full(500, -0.03)
    out = risk.backtest(losses, {0.975: bad_var, 0.99: bad_var}, bad_es, [0.99], 0.975)
    assert np.isfinite(out["fz0"]) and np.isfinite(out["es_z2"])
    assert out["invalid_forecasts"] == 500


def test_sanitize_enforces_ordering():
    v, e, n = risk.sanitize(np.array([0.02, 0.03, np.nan]), np.array([0.01, 0.04, 0.05]))
    assert (v <= e).all() and np.isfinite(v).all() and n == 2


def test_diebold_mariano_detects_better_model():
    rng = np.random.default_rng(0)
    a = rng.normal(0, 1, 2000)
    b = a + 0.2 + rng.normal(0, 0.1, 2000)
    stat, p = risk.diebold_mariano(a, b)
    assert stat < 0 and p < 1e-6
    assert risk.diebold_mariano(a, a)[1] == 1.0


def test_fit_scale_recovers_true_scale():
    rng = np.random.default_rng(3)
    losses = rng.standard_normal(5000) * 0.01
    true_var, true_es = 1.95996 * 0.01, 2.3378 * 0.01
    k = risk.fit_scale(losses, np.full(5000, true_var / 2), np.full(5000, true_es / 2), 0.975)
    assert k == pytest.approx(2.0, abs=0.15)


# ----------------------------------------------------------------- PSRO sanity gate
def test_generator_gate_rejects_diverged_generator():
    torch.manual_seed(0)
    real = (torch.randn(2048, 8), torch.randn(2048, 3))
    good = ClassicalGenerator(8, 3, latent_dim=11)
    with torch.no_grad():
        good.head[-1].weight.mul_(1.0)
    bad = copy.deepcopy(good)
    with torch.no_grad():
        bad.head[-1].weight.mul_(1e6)
    assert not generator_ok(bad, real, 10.0)[0]
    nan = copy.deepcopy(good)
    with torch.no_grad():
        nan.head[-1].bias.fill_(float("nan"))
    assert not generator_ok(nan, real, 10.0)[0]


# ----------------------------------------------------------------- config validation
def test_config_rejects_bad_values():
    with pytest.raises(ConfigError, match="train.method"):
        load_config(overrides=["train.method=adamw"])
    with pytest.raises(ConfigError, match="model.n_qubits"):
        load_config(overrides=["model.n_qubits=40"])
    with pytest.raises(ConfigError, match="trian"):
        load_config(overrides=["trian.steps=5"])
    with pytest.raises(ConfigError, match="dates"):
        load_config(overrides=["data.val_end=2010-01-01"])


def test_config_defaults_filled():
    cfg = load_config()
    assert cfg["data"]["filter"] in ("garch", "ewma", "none")
    assert cfg["runtime"]["device"] == "auto" and cfg["train"]["select_best"] is True


# ----------------------------------------------------------------- extragradient restore
def test_extragradient_restore_matches_reference():
    """The fast snapshot/restore must give exactly the same update as a full deepcopy."""
    def run(fast):
        torch.manual_seed(0)
        G, D = RingQuantumGenerator(n_qubits=3, n_layers=2), Discriminator(2, (16,))
        tr = GameTrainer(G, D, "extragrad", 1e-2, 1e-3, 0.1)
        if not fast:                                   # reference: deepcopy-based restore
            tr._snapshot = lambda opt, params: (copy.deepcopy(opt.state_dict()), [p.detach().clone() for p in params])

            def restore(opt, params, snap):
                sd, vals = snap
                with torch.no_grad():
                    for p, v in zip(params, vals, strict=False):
                        p.copy_(v)
                opt.load_state_dict(sd)
            tr._restore = restore
        for i in range(3):
            torch.manual_seed(10 + i)
            tr.step(torch.randn(32, 2), G.sample_latent(32))
        return torch.cat([p.detach().flatten() for p in G.parameters()] + [p.detach().flatten() for p in D.parameters()])
    assert torch.allclose(run(True), run(False), atol=1e-6)


def test_asset_backtest_flags_one_bad_asset():
    rng = np.random.default_rng(0)
    r = rng.standard_normal((2000, 3)) * 0.01
    var = np.full((2000, 3), 2.326 * 0.01)
    var[:, 2] *= 0.4                                    # third asset badly under-estimated
    out = risk.asset_backtest(r, var)
    assert out["asset_exc_99_max"] > 0.05 and out["asset_exc_99_min"] < 0.02
    assert out["asset_kupiec_pass_frac"] <= 2 / 3      # the bad asset always fails its own Kupiec test
