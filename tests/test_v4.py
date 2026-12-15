"""v4 additions: parameter matching, optimizer registry, FZ0 PSRO payoff, stress-inclusive validation,
Z2 Monte Carlo p-value, live/backfill provenance, API weight validation and determinism."""
import numpy as np
import pandas as pd
import pytest
import torch

from qnegan.config import ConfigError, load_config
from qnegan.finance.models import build_generator, count_params


def _gen(**m):
    base = {"generator": "quantum", "n_qubits": 6, "n_layers": 4, "head_hidden": 64}
    return build_generator({**base, **m}, 8, 5)


# --------------------------------------------------------------------------- parameter-count matching

@pytest.mark.parametrize("classical", [
    {"generator": "classical", "latent_dim": 11},                        # the v3 classical ablation
    {"generator": "classical", "latent_dim": 6, "match_params": True},   # v4 matched 6-latent control
])
def test_classical_controls_match_quantum_parameter_count(classical):
    q, c = count_params(_gen()), count_params(_gen(**classical))
    assert abs(c - q) / q <= 0.03, (q, c)


def test_generator_factory_latent_sizes():
    assert _gen().latent_dim == 6 and _gen(n_qubits=8).latent_dim == 8
    assert _gen(generator="classical").latent_dim == 11                  # default 2n - 1
    assert _gen(generator="classical", latent_dim=6).latent_dim == 6


# --------------------------------------------------------------------------- optimizer registry

def test_optimizer_registry_names_and_aliases():
    from qnegan.nash import OPTIMIZERS, optimizer_label, resolve_optimizer
    assert set(OPTIMIZERS) == {"alt_gda", "sim_gda", "optimistic", "extragradient", "qne"}
    assert resolve_optimizer("qne", 0.1) == ("extragrad", 0.1)
    assert resolve_optimizer("extragradient", 0.1) == ("extragrad", 0.0)   # plain methods fix gamma = 0
    assert resolve_optimizer("alt_gda", 0.5) == ("altgd", 0.0)
    assert optimizer_label("extragrad", 0.1) == "qne" and optimizer_label("altgd", 0) == "alt_gda"
    with pytest.raises(ValueError):
        resolve_optimizer("adam")
    with pytest.raises(ConfigError):
        load_config(overrides=["train.method=adam"])


@pytest.mark.parametrize("name", ["alt_gda", "sim_gda", "optimistic", "extragradient", "qne"])
def test_every_registered_optimizer_takes_a_step(name):
    from qnegan.models import Discriminator
    from qnegan.nash import GameTrainer
    torch.manual_seed(0)
    G = torch.nn.Sequential(torch.nn.Linear(2, 2))
    G.sample_latent = lambda b, device=None: torch.randn(b, 2)
    D = Discriminator(2, hidden=(8,))
    before = [p.detach().clone() for p in G.parameters()]
    st = GameTrainer(G, D, name, lr_g=1e-2, lr_d=1e-2, gamma=0.1).step(torch.randn(16, 2), torch.randn(16, 2))
    assert np.isfinite(st["loss_g"]) and any(not torch.equal(a, b) for a, b in zip(before, G.parameters(), strict=True))


# --------------------------------------------------------------------------- tail-sensitive PSRO payoff

class _Data:
    def __init__(self):
        g = torch.Generator().manual_seed(0)
        self.train = type("S", (), {"x": torch.randn(200, 2, generator=g), "c": torch.randn(200, 1, generator=g),
                                    "__len__": lambda s: 200})()

    def sample(self, n, split="train", generator=None, device=None):
        idx = torch.randint(200, (n,), generator=generator)
        return self.train.x[idx], self.train.c[idx]


class _CondG(torch.nn.Module):
    def __init__(self, scale):
        super().__init__()
        self.scale, self.latent_dim, self.lin = scale, 2, torch.nn.Linear(2, 2)

    def sample_latent(self, b, device=None):
        return torch.randn(b, 2, device=device)

    def forward(self, z, c):
        return self.scale * z + 0 * self.lin(z)


def test_fz0_payoff_meta_game_picks_the_robust_mixture():
    from qnegan.finance.psro import PSRO
    from qnegan.models import Discriminator
    # generator A is good on block 0 and bad on block 1, B the reverse, C mediocre on both
    rows = {1.0: [-4.0, -1.0], 2.0: [-1.0, -4.0], 3.0: [-2.0, -2.0]}
    ps = PSRO(_Data(), eval_size=64, payoff="fz0", fz0_blocks=2, fz0_fn=lambda g, k: np.array(rows[g.scale]))

    class _D(Discriminator):
        def forward(self, x, c=None):
            return super().forward(x)
    for sc in rows:
        ps.add(_CondG(sc), _D(2, hidden=(4,)))
    sigma, tau = ps.solve()
    assert ps.M.shape == (3, 2)
    # the mixture of A and B (worst-block payoff -2.5) beats C (-2.0) and each pure strategy (-1.0)
    assert sigma[2] < 1e-6 and abs(sigma[0] - 0.5) < 1e-6 and abs(ps.value + 2.5) < 1e-6
    assert abs(tau.sum() - 1) < 1e-9


def test_psro_rejects_unknown_payoff():
    from qnegan.finance.psro import PSRO
    with pytest.raises(ValueError):
        PSRO(_Data(), eval_size=8, payoff="accuracy")


# --------------------------------------------------------------------------- stress-inclusive validation

def test_blocked_validation_is_leakage_free():
    from qnegan.finance.data import split_masks
    idx = pd.bdate_range("2008-01-01", "2025-10-31")
    dcfg = {"train_end": "2017-12-31", "val_end": "2019-12-31"}
    vcfg = load_config()["validation"] | {"scheme": "blocked_rolling"}
    tr, va, te = split_masks(idx, dcfg, vcfg)
    assert not (tr & va).any() and not (tr & te).any() and not (va & te).any()
    single = split_masks(idx, dcfg, {"scheme": "single"})
    assert (te == single[2]).all()                                     # test period identical in both schemes
    assert va[(idx >= "2011-08-01") & (idx <= "2011-08-31")].all()     # a stress episode is in validation
    pos = np.arange(len(idx))
    for a, b in vcfg["blocks"]:
        blk = pos[(idx >= a) & (idx <= b)]
        near = (pos >= blk.min() - vcfg["embargo_days"]) & (pos <= blk.max() + vcfg["embargo_days"])
        assert not (tr & near).any()                                   # embargo around every block


def test_validation_block_inside_test_period_is_refused():
    from qnegan.finance.data import split_masks
    idx = pd.bdate_range("2008-01-01", "2025-10-31")
    with pytest.raises(ValueError):
        split_masks(idx, {"train_end": "2017-12-31", "val_end": "2019-12-31"},
                    {"scheme": "blocked_rolling", "blocks": [["2020-02-01", "2020-04-30"]], "embargo_days": 5})


# --------------------------------------------------------------------------- explicit levels and Z2 p-value

def test_levels_are_explicit_config_keys():
    r = load_config()["risk"]
    assert r["exception_level"] == 0.99 and r["score_level"] == 0.975 and r["es_alpha"] == 0.975
    assert 0.99 in r["alphas"]
    with pytest.raises(ConfigError):
        load_config(overrides=["risk.score_level=0.99", "risk.es_alpha=0.975"])


def test_z2_pvalue_known_cases():
    from qnegan.finance.risk import z2_mc_pvalue
    rng = np.random.default_rng(3)
    T, v, e = 2000, np.full(2000, 0.02), np.full(2000, 0.03)
    hit = rng.random(T) < 0.025
    losses = np.where(hit, v + (e - v) * rng.exponential(1, T), rng.uniform(-0.02, 0.019, T))
    assert z2_mc_pvalue(losses, v, e, 0.975, n_sims=500) > 0.05          # correctly specified
    assert z2_mc_pvalue(losses, 0.6 * v, 0.6 * e, 0.975, n_sims=500) < 0.01   # ES far too small
    assert np.isnan(z2_mc_pvalue(losses, v, e, 0.975, n_sims=0))


# --------------------------------------------------------------------------- live / backfill provenance

def _rec(as_of, mode, issued="2026-11-20T05:00:00+00:00", target="2026-11-20"):
    return {"as_of": as_of, "mode": mode, "source": mode, "issued_at": issued, "target_date": target}


def test_backfilled_forecast_cannot_become_live():
    from qnegan.finance.live import ProvenanceError, check_provenance, migrate
    old = [_rec("2026-11-19", "backfill")]
    assert check_provenance(old, old) == 1
    with pytest.raises(ProvenanceError):
        check_provenance(old, [_rec("2026-11-19", "live")])
    with pytest.raises(ProvenanceError):            # live but issued after the target session closed
        check_provenance([], [_rec("2026-11-19", "live", issued="2026-11-21T01:00:00+00:00")])
    v3 = migrate({"as_of": "x", "source": "backfill", "made_at": "t"})
    assert v3["mode"] == "backfill" and v3["issued_at"] == "t"


def test_summary_reports_live_and_backfill_separately():
    from qnegan.finance.live import summary
    out = {"in_band": True, "breach95": False, "breach99": False, "direction_hit": True,
           "assets_in_band": 8, "assets": {str(i): {} for i in range(8)}, "verdict": "hit"}
    recs = [dict(_rec(f"2026-11-{d:02d}", m, target=f"2026-11-{d + 1:02d}"), outcome=out)
            for d, m in [(2, "backfill"), (3, "backfill"), (4, "live")]]
    s = summary(recs)
    assert s["by_mode"]["live"]["scored"] == 1 and s["by_mode"]["backfill"]["scored"] == 2


# --------------------------------------------------------------------------- API weight validation

def test_api_weights_must_be_long_only_and_sum_to_one():
    from pydantic import ValidationError

    from app.api import RiskRequest
    assert RiskRequest(preset="x", weights=[0.5, 0.5]).weights == [0.5, 0.5]
    for bad in ([0.7, 0.7], [1.2, -0.2], [float("nan"), 1.0]):
        with pytest.raises(ValidationError):
            RiskRequest(preset="x", weights=bad)


# --------------------------------------------------------------------------- determinism smoke test

def test_training_is_deterministic_for_fixed_seed_and_threads():
    from qnegan.nash import GameTrainer
    from qnegan.pipeline import seed_everything

    def train_once():
        seed_everything(7, deterministic=True)
        torch.set_num_threads(1)
        G = _gen(n_qubits=3, n_layers=2, head_hidden=8)
        D = torch.nn.Sequential(torch.nn.Linear(13, 8), torch.nn.LeakyReLU(0.2), torch.nn.Linear(8, 1))
        Dc = type("Dc", (torch.nn.Module,), {"forward": lambda s, x, c: D(torch.cat([x, c], 1)).squeeze(-1)})()
        Dc.add_module("net", D)
        tr = GameTrainer(G, Dc, "qne", lr_g=5e-3, lr_d=5e-4, gamma=0.1, grad_clip=10)
        for _ in range(5):
            x, c = torch.randn(32, 8), torch.randn(32, 5)
            tr.step((x, c), G.sample_latent(32))
        return torch.cat([p.detach().flatten() for p in G.parameters()])

    assert torch.equal(train_once(), train_once())


def test_dashboard_page_titles_are_statements():
    import ast
    import pathlib
    src = pathlib.Path(__file__).resolve().parents[1] / "app" / "dashboard.py"
    tree = ast.parse(src.read_text(encoding="utf-8"))
    titles = next(ast.literal_eval(n.value) for n in ast.walk(tree)
                  if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", None) == "PAGE_TITLES")
    assert len(titles) == 8
    assert all("?" not in t and not t.lower().startswith("why") for t in titles)
