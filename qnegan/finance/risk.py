"""Risk engine: VaR / ES forecasts, regulatory backtests and industry baselines.

Conventions: `losses` are positive numbers = -(portfolio simple return).
VaR_a is the a-quantile of the loss distribution; ES_a the mean loss beyond it.

Backtests implemented
  Kupiec (1995) proportion-of-failures LR test            -> correct exception *rate*
  Christoffersen (1998) independence + conditional coverage -> exceptions not *clustered*
  Basel traffic light (99% VaR, 250-day windows)          -> green <=4, yellow 5-9, red >=10
  Acerbi & Szekely (2014) Z2 statistic for ES               -> ~0 if ES is right, >0 if under-estimated
  Pinball (quantile) loss and Fissler-Ziegel FZ0 loss       -> proper scores to *rank* models
  Diebold-Mariano (1995) test on daily FZ0 losses            -> is one model *significantly* better?

Forecast hygiene: a VaR/ES forecast must satisfy 0 < VaR <= ES. Forecasts that
violate it are repaired with a small floor before scoring and counted in
`invalid_forecasts`, so a broken model can never produce an infinite score.
"""
import numpy as np
from scipy import stats

# --------------------------------------------------------------------------- scenarios -> risk


def portfolio_losses(log_returns, weights):
    """(..., d) log returns -> (...) portfolio losses (positive = money lost)."""
    simple = np.expm1(np.asarray(log_returns))
    return -(simple @ np.asarray(weights))


def var_es_from_scenarios(losses, alpha, es_alpha=None):
    """losses: (T, n) scenario losses per day -> VaR_alpha (T,), ES_es_alpha (T,)."""
    var = np.quantile(losses, alpha, axis=1)
    es_a = es_alpha or alpha
    thr = np.quantile(losses, es_a, axis=1, keepdims=True)
    tail = np.where(losses >= thr, losses, np.nan)
    return var, np.nanmean(tail, axis=1)


# --------------------------------------------------------------------------- baselines


def _rolling_windows(series, start, window):
    """Windows of `window` observations ending at t-1, for t in start..len-1."""
    return np.stack([series[t - window:t] for t in range(start, len(series))])


def historical_simulation(hist_losses, start, window, alpha, es_alpha):
    w = _rolling_windows(hist_losses, start, window)
    return var_es_from_scenarios(w, alpha, es_alpha)


def parametric_normal(hist_losses, start, window, alpha, es_alpha):
    w = _rolling_windows(hist_losses, start, window)
    mu, sd = w.mean(1), w.std(1, ddof=1)
    return _normal_var_es(mu, sd, alpha, es_alpha)


def _ewma_sigma(hist_losses, lam):
    var = np.empty_like(hist_losses)
    var[0] = hist_losses[:250].var()
    for t in range(1, len(hist_losses)):
        var[t] = lam * var[t - 1] + (1 - lam) * hist_losses[t - 1] ** 2   # uses info up to t-1
    return np.sqrt(var)


def ewma_riskmetrics(hist_losses, start, lam, alpha, es_alpha):
    sd = _ewma_sigma(hist_losses, lam)[start:]
    return _normal_var_es(np.zeros_like(sd), sd, alpha, es_alpha)


def filtered_historical_simulation(hist_losses, start, window, lam, alpha, es_alpha):
    """FHS (Barone-Adesi et al., 1999): EWMA-standardised residuals rescaled by today's vol."""
    sd = _ewma_sigma(hist_losses, lam)
    z = hist_losses / sd
    zw = _rolling_windows(z, start, window)
    var, es = var_es_from_scenarios(zw, alpha, es_alpha)
    return var * sd[start:], es * sd[start:]


def _normal_var_es(mu, sd, alpha, es_alpha):
    q = stats.norm.ppf(alpha)
    qe = stats.norm.ppf(es_alpha)
    return mu + sd * q, mu + sd * stats.norm.pdf(qe) / (1 - es_alpha)


# --------------------------------------------------------------------------- backtests


def kupiec_pof(exceptions, alpha):
    T, x = len(exceptions), int(np.sum(exceptions))
    p = 1 - alpha
    phat = x / T
    ll0 = (T - x) * np.log(1 - p) + x * np.log(p)
    ll1 = (T - x) * np.log(1 - phat) + x * np.log(phat) if 0 < x < T else 0.0
    lr = -2 * (ll0 - ll1)
    return lr, 1 - stats.chi2.cdf(lr, 1)


def christoffersen(exceptions, alpha):
    """Returns (LR_ind, p_ind, LR_cc, p_cc)."""
    e = np.asarray(exceptions, int)
    a, b = e[:-1], e[1:]
    n00, n01 = np.sum((a == 0) & (b == 0)), np.sum((a == 0) & (b == 1))
    n10, n11 = np.sum((a == 1) & (b == 0)), np.sum((a == 1) & (b == 1))

    def ll(n_stay, n_move, p):
        return (n_stay * np.log(1 - p) if n_stay else 0) + (n_move * np.log(p) if n_move else 0)

    p01 = n01 / max(n00 + n01, 1)
    p11 = n11 / max(n10 + n11, 1)
    p = (n01 + n11) / max(n00 + n01 + n10 + n11, 1)
    if p in (0, 1):
        lr_ind = 0.0
    else:
        lr_ind = -2 * (ll(n00 + n10, n01 + n11, p)
                       - ll(n00, n01, min(max(p01, 1e-12), 1 - 1e-12))
                       - ll(n10, n11, min(max(p11, 1e-12), 1 - 1e-12)))
    lr_pof, _ = kupiec_pof(e, alpha)
    lr_cc = lr_pof + lr_ind
    return lr_ind, 1 - stats.chi2.cdf(lr_ind, 1), lr_cc, 1 - stats.chi2.cdf(lr_cc, 2)


def basel_traffic_light(exceptions, window=250):
    """Zone counts over all rolling 250-day windows (99% VaR)."""
    e = np.asarray(exceptions, int)
    counts = np.convolve(e, np.ones(window, int), mode="valid")
    zones = np.where(counts <= 4, "green", np.where(counts <= 9, "yellow", "red"))
    return {"max_exceptions_250d": int(counts.max()),
            "pct_green": float(np.mean(zones == "green")),
            "pct_yellow": float(np.mean(zones == "yellow")),
            "pct_red": float(np.mean(zones == "red"))}


MIN_RISK = 1e-4   # 1 basis point: floor for VaR / ES used when scoring


def sanitize(var, es):
    """Return (var, es, n_invalid) with 0 < MIN_RISK <= var <= es enforced."""
    var, es = np.asarray(var, float), np.asarray(es, float)
    bad = ~np.isfinite(var) | ~np.isfinite(es) | (var < MIN_RISK) | (es < var)
    v = np.where(np.isfinite(var), np.maximum(var, MIN_RISK), MIN_RISK)
    e = np.where(np.isfinite(es), np.maximum(es, v), v)
    return v, e, int(bad.sum())


def acerbi_szekely_z2(losses, var, es, es_alpha):
    """Z2 = sum(L * 1{L > VaR} / ES) / (T (1 - a)) - 1. Expected 0; > 0 means ES too small."""
    var, es, _ = sanitize(var, es)
    hit = losses > var
    return float(np.sum(losses * hit / es) / (len(losses) * (1 - es_alpha)) - 1)


def z2_mc_pvalue(losses, var, es, es_alpha, n_sims=2000, seed=0):
    """One-sided Monte Carlo p-value of the Acerbi-Szekely Z2 test (H1: ES too small).

    Null model (an assumption, stated in the paper): on each day the loss exceeds VaR_t with
    probability a = 1 - es_alpha, and given an exceedance the excess over VaR_t is exponential
    with mean ES_t - VaR_t, i.e. a generalised Pareto tail with shape 0 that reproduces the
    forecast VaR and ES exactly. p = share of simulated Z2 values >= the observed Z2."""
    if n_sims <= 0:
        return float("nan")
    var, es, _ = sanitize(var, es)
    T, a = len(var), 1 - es_alpha
    obs = acerbi_szekely_z2(losses, var, es, es_alpha)
    rng = np.random.default_rng(seed)
    sims = np.empty(n_sims)
    excess = np.maximum(es - var, 0.0)
    for k in range(n_sims):
        hit = rng.random(T) < a
        L = var + excess * rng.exponential(1.0, T)
        sims[k] = np.sum(L * hit / es) / (T * a) - 1
    return float((1 + np.sum(sims >= obs)) / (n_sims + 1))


def pinball_loss(losses, var, alpha):
    u = losses - var
    return float(np.mean(np.maximum(alpha * u, (alpha - 1) * u)))


def fz0_series(losses, var, es, es_alpha):
    """Daily Fissler-Ziegel FZ0 losses (Patton, Ziegel & Chen 2019) for joint (VaR, ES) forecasts.

    Return space: y = -loss, v = -VaR, e = -ES (both negative), tail probability a = 1 - es_alpha.
    """
    var, es, _ = sanitize(var, es)
    y, v, e = -np.asarray(losses, float), -var, -es
    a = 1 - es_alpha
    hit = (y <= v).astype(float)
    return -hit * (v - y) / (a * e) + v / e + np.log(-e) - 1


def fz0_loss(losses, var, es, es_alpha):
    return float(np.mean(fz0_series(losses, var, es, es_alpha)))


def diebold_mariano(loss_a, loss_b, lag=None):
    """DM test of equal predictive accuracy with a Newey-West (Bartlett) long-run variance.

    Returns (stat, two-sided p). stat < 0 means model A has the LOWER (better) loss."""
    d = np.asarray(loss_a, float) - np.asarray(loss_b, float)
    d = d[np.isfinite(d)]
    T = len(d)
    if T < 10 or np.allclose(d, 0):
        return 0.0, 1.0
    lag = int(lag if lag is not None else np.floor(4 * (T / 100) ** (2 / 9)))
    dc = d - d.mean()
    lrv = dc @ dc / T
    for k in range(1, lag + 1):
        lrv += 2 * (1 - k / (lag + 1)) * (dc[k:] @ dc[:-k]) / T
    if lrv <= 0:
        return 0.0, 1.0
    stat = d.mean() / np.sqrt(lrv / T)
    return float(stat), float(2 * (1 - stats.norm.cdf(abs(stat))))


def fit_scale(losses, var, es, es_alpha, grid=None):
    """Calibration factor k minimising FZ0(k*VaR, k*ES) on a CALIBRATION sample (validation only).

    FZ0 is a strictly consistent score for (VaR, ES), so its minimiser over k is the
    scale that makes the forecast best calibrated in both coverage and tail size."""
    grid = np.arange(0.5, 3.0001, 0.01) if grid is None else grid
    scores = [fz0_loss(losses, k * np.asarray(var), k * np.asarray(es), es_alpha) for k in grid]
    return float(grid[int(np.argmin(scores))])


def fit_quantile_scale(losses, var, alpha, grid=None):
    """Scale k minimising the pinball (quantile) loss of k*VaR at level alpha on a calibration sample.

    Works column-wise for (T, d) inputs (one k per asset). The pinball loss is strictly consistent for
    the alpha-quantile, so k is the scale whose exception rate is closest to 1 - alpha on that sample."""
    grid = np.arange(0.5, 3.0001, 0.01) if grid is None else grid
    L, V = np.asarray(losses, float), np.asarray(var, float)
    if L.ndim == 2:
        return np.array([fit_quantile_scale(L[:, i], V[:, i], alpha, grid) for i in range(L.shape[1])])
    return float(grid[int(np.argmin([pinball_loss(L, k * V, alpha) for k in grid]))])


def backtest(losses, var_by_alpha, es, alphas, es_alpha, exception_level=0.99, z2_sims=0):
    """Full report for one model. var_by_alpha: {alpha: (T,) VaR}.

    Exceptions, Kupiec, Christoffersen and pinball are reported at every level in `alphas`; the
    Basel traffic light uses `exception_level` (99%); Z2, its p-value and FZ0 use the pair
    (VaR_es_alpha, ES_es_alpha) with es_alpha = the score level (97.5%)."""
    out = {}
    for a in alphas:
        v = var_by_alpha[a]
        exc = losses > v
        lr, p = kupiec_pof(exc, a)
        _, p_ind, _, p_cc = christoffersen(exc, a)
        tag = f"{int(round(a * 100))}"
        out.update({f"exc_rate_{tag}": float(exc.mean()), f"expected_{tag}": 1 - a,
                    f"kupiec_p_{tag}": float(p), f"christ_ind_p_{tag}": float(p_ind),
                    f"christ_cc_p_{tag}": float(p_cc), f"mean_var_{tag}": float(v.mean()),
                    f"pinball_{tag}": pinball_loss(losses, v, a)})
        if abs(a - exception_level) < 1e-9:
            out.update(basel_traffic_light(exc))
    v_es = var_by_alpha.get(es_alpha)
    if v_es is not None:
        out["invalid_forecasts"] = sanitize(v_es, es)[2]
        out["es_z2"] = acerbi_szekely_z2(losses, v_es, es, es_alpha)
        if z2_sims:
            out["es_z2_p"] = z2_mc_pvalue(losses, v_es, es, es_alpha, z2_sims)
        out["fz0"] = fz0_loss(losses, v_es, es, es_alpha)
        out["mean_es"] = float(np.mean(es))
    return out


# --------------------------------------------------------------------------- per-asset (desk-level) backtests


def asset_backtest(realized_log_returns, asset_var, alpha=0.99):
    """Per-asset 99% VaR coverage: realized (T, d) log returns vs asset_var (T, d) loss quantiles.

    A portfolio VaR can look fine while individual assets are badly mis-specified (offsetting
    errors), so banks also backtest each desk or position. Returns summary statistics."""
    losses = -np.expm1(np.asarray(realized_log_returns))
    exc = losses > np.asarray(asset_var)
    rates = exc.mean(axis=0)
    pvals = np.array([kupiec_pof(exc[:, i], alpha)[1] for i in range(exc.shape[1])])
    return {"asset_exc_99_mean": float(rates.mean()), "asset_exc_99_max": float(rates.max()),
            "asset_exc_99_min": float(rates.min()), "asset_kupiec_pass_frac": float(np.mean(pvals > 0.05))}


# --------------------------------------------------------------------------- distribution quality


def distribution_metrics(real_returns, fake_returns, weights):
    """real/fake: (T, d) log returns, one fake draw per real day (same conditions)."""
    d = real_returns.shape[1]
    w1 = np.mean([stats.wasserstein_distance(real_returns[:, i], fake_returns[:, i]) for i in range(d)])
    kurt_err = np.mean(np.abs(stats.kurtosis(real_returns, axis=0) - stats.kurtosis(fake_returns, axis=0)))
    corr_err = np.linalg.norm(np.corrcoef(real_returns.T) - np.corrcoef(fake_returns.T)) / d
    lp_r, lp_f = portfolio_losses(real_returns, weights), portfolio_losses(fake_returns, weights)
    return {"w1_assets": float(w1), "kurtosis_abs_err": float(kurt_err),
            "corr_err": float(corr_err),
            "w1_portfolio": float(stats.wasserstein_distance(lp_r, lp_f))}
