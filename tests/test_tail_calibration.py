import numpy as np

from qnegan.config import config_hash, load_config
from qnegan.finance import risk
from qnegan.pipeline import calibrated_forecasts


def test_quantile_scale_hits_coverage():
    rng = np.random.default_rng(0)
    L = rng.standard_t(4, 20000)                      # fat-tailed losses
    v = np.full_like(L, np.quantile(rng.standard_normal(200000), .99))   # thin-tailed (normal) 99% VaR
    k = risk.fit_quantile_scale(L, v, .99)
    assert k > 1.1                                    # needs to widen
    assert abs((L > k * v).mean() - .01) < .002


def test_quantile_scale_per_asset():
    rng = np.random.default_rng(1)
    L = rng.standard_normal((20000, 2)) * [1.0, 2.0]
    v = np.full_like(L, 2.326)
    k = risk.fit_quantile_scale(L, v, .99)
    assert k.shape == (2,) and abs(k[0] - 1) < .06 and abs(k[1] - 2) < .1


def test_calibrated_forecasts_tail_and_monotone():
    vs = {.95: np.array([1.0, 1.0]), .975: np.array([1.2, 1.2]), .99: np.array([1.3, 1.3])}
    es, avar = np.array([1.5, 1.5]), np.ones((2, 3))
    cv, ces, cav = calibrated_forecasts(vs, es, avar, 1.1, None, .99)
    assert np.allclose(cv[.99], 1.43) and np.allclose(ces, 1.65) and np.allclose(cav, 1.1)
    tail = {"k": 1.5, "k_assets": [1.0, 2.0, 3.0]}
    cv, ces, cav = calibrated_forecasts(vs, es, avar, 1.1, tail, .99)
    assert np.allclose(cv[.99], 1.95) and np.allclose(cv[.975], 1.32) and np.allclose(ces, 1.65)
    assert np.allclose(cav, [[1, 2, 3], [1, 2, 3]])
    cv, *_ = calibrated_forecasts(vs, es, avar, 1.1, {"k": .5, "k_assets": [1, 1, 1]}, .99)
    assert np.allclose(cv[.99], 1.32)                 # never below the calibrated 97.5% VaR


def test_hash_unchanged_when_off():
    cfg = load_config()
    h = config_hash(cfg)
    cfg["risk"]["tail_calibrate"] = False
    assert config_hash(cfg) == h
    cfg["risk"]["tail_calibrate"] = True
    assert config_hash(cfg) != h
