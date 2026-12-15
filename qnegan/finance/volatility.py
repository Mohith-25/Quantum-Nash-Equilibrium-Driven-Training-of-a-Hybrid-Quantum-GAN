"""Per-asset volatility filters used to standardise returns before the GAN sees them.

Filtered generation (the same idea that makes filtered historical simulation
strong) splits the problem in two:
  r_{i,t} = sigma_{i,t} * eps_{i,t}
* sigma_{i,t} is a one-step-ahead volatility forecast that uses returns up to t-1 only
  (GARCH(1,1) fitted by Gaussian quasi-maximum likelihood on the TRAINING split, or EWMA);
* the GAN learns the joint, regime-conditioned distribution of the standardised
  innovations eps_t, which is far more stationary than raw returns.
Scenarios are mapped back with r_hat = sigma_t * eps_hat.
"""
from dataclasses import dataclass, field

import numpy as np
from scipy.optimize import minimize

FILTERS = ("garch", "ewma", "none")


def ewma_variance(r, lam=0.94, init_var=None):
    """sigma^2_t = lam * sigma^2_{t-1} + (1 - lam) * r_{t-1}^2   (forecast for day t, info <= t-1)."""
    r = np.asarray(r, float)
    v = np.empty_like(r)
    v[0] = np.var(r[:250]) if init_var is None else init_var
    for t in range(1, len(r)):
        v[t] = lam * v[t - 1] + (1 - lam) * r[t - 1] ** 2
    return v


def garch_variance(r, omega, alpha, beta, init_var=None):
    """GARCH(1,1): sigma^2_t = omega + alpha r_{t-1}^2 + beta sigma^2_{t-1}  (info <= t-1)."""
    r = np.asarray(r, float)
    v = np.empty_like(r)
    v[0] = np.var(r[:250]) if init_var is None else init_var
    for t in range(1, len(r)):
        v[t] = omega + alpha * r[t - 1] ** 2 + beta * v[t - 1]
    return v


def _garch_nll(params, r, var_target):
    alpha, beta = params
    if alpha < 0 or beta < 0 or alpha + beta >= 0.9995:
        return 1e12
    omega = var_target * (1 - alpha - beta)              # variance targeting
    v = garch_variance(r, omega, alpha, beta, init_var=var_target)
    v = np.maximum(v, 1e-12)
    return 0.5 * np.sum(np.log(v) + r ** 2 / v)


def fit_garch11(r):
    """Gaussian QMLE of GARCH(1,1) with variance targeting. Returns (omega, alpha, beta)."""
    r = np.asarray(r, float) - np.mean(r)
    var_target = float(np.var(r))
    best = None
    for a0, b0 in [(0.05, 0.90), (0.10, 0.85), (0.03, 0.95)]:
        res = minimize(_garch_nll, x0=[a0, b0], args=(r, var_target), method="Nelder-Mead",
                       options={"xatol": 1e-6, "fatol": 1e-6, "maxiter": 2000})
        if best is None or res.fun < best.fun:
            best = res
    alpha, beta = (float(x) for x in best.x)
    return var_target * (1 - alpha - beta), alpha, beta


@dataclass
class VolFilter:
    """Fits on training rows only, then produces sigma for any history."""
    kind: str = "garch"
    lam: float = 0.94
    params: list = field(default_factory=list)       # per asset (omega, alpha, beta) for garch
    init_var: list = field(default_factory=list)

    def fit(self, train_returns):
        if self.kind not in FILTERS:
            raise ValueError(f"data.filter must be one of {FILTERS}, got {self.kind!r}")
        tr = np.asarray(train_returns, float)
        self.init_var = np.var(tr[:250], axis=0).tolist()
        if self.kind == "garch":
            self.params = [fit_garch11(tr[:, i]) for i in range(tr.shape[1])]
        return self

    def sigma(self, returns):
        """(T, d) returns -> (T+1, d) sigma forecasts. Row t is the forecast for day t
        (info <= t-1); the extra last row is the forecast for the day AFTER the data."""
        r = np.asarray(returns, float)
        T, d = r.shape
        if self.kind == "none":
            return np.ones((T + 1, d))
        ext = np.vstack([r, np.zeros((1, d))])          # dummy row; never used for its own forecast
        out = np.empty((T + 1, d))
        for i in range(d):
            if self.kind == "ewma":
                v = ewma_variance(ext[:, i], self.lam, self.init_var[i])
            else:
                om, a, b = self.params[i]
                v = garch_variance(ext[:, i], om, a, b, self.init_var[i])
            out[:, i] = np.sqrt(np.maximum(v, 1e-12))
        return out

    def to_dict(self):
        return {"kind": self.kind, "lam": self.lam, "params": [list(p) for p in self.params],
                "init_var": list(self.init_var)}

    @classmethod
    def from_dict(cls, d):
        return cls(kind=d["kind"], lam=d.get("lam", 0.94), params=[tuple(p) for p in d.get("params", [])],
                   init_var=d.get("init_var", []))
