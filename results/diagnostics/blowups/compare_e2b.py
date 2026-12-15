"""2x2 comparison for E1/E2 plus the classical reference, single generators and mixtures."""
import glob, os, re, sys, numpy as np, pandas as pd
sys.path.insert(0, os.getcwd())
from qnegan.finance.risk import fz0_series
CELLS = {  # variant -> (dir, latent, condition route)
    "quantum6_qne": ("results/finance_v4", "circuit 6q", "angles"),
    "quantum6_qne_headcond": ("results/finance_e1e2", "circuit 6q", "head"),
    "quantum8_qne": ("results/finance_v4", "circuit 8q", "angles"),
    "quantum8_qne_headcond": ("results/finance_e1e2", "circuit 8q", "head"),
    "surrogate6_qne": ("results/finance_e1e2", "surrogate 6", "angles"),
    "surrogate6_qne_headcond": ("results/finance_e1e2", "surrogate 6", "head"),
    "quantum6_qne_boundcond": ("results/finance_e2b", "circuit 6q", "bounded"),
    "quantum8_qne_boundcond": ("results/finance_e2b", "circuit 8q", "bounded"),
    "surrogate6_qne_boundcond": ("results/finance_e2b", "surrogate 6", "bounded"),
    "classical11_qne": ("results/finance_v4", "Gaussian 11", "head"),
}
W = {"covid_onset": ("2020-02-20", "2020-03-31"), "2022": ("2022-01-01", "2022-10-31")}
rows = []
for var, (d, lat, route) in CELLS.items():
    for f in sorted(glob.glob(f"{d}/{var}_s[0-9]/backtest_test.csv")):
        run = os.path.dirname(f); df = pd.read_csv(f); z = np.load(f"{run}/forecasts_test.npz")
        dates = pd.to_datetime(z["dates"]); L = z["realized"]
        fh = fz0_series(L, z["Filtered Hist Sim|var0.975"], z["Filtered Hist Sim|es"], 0.975)
        for _, r in df[df.is_gan].iterrows():
            if "calibrated" in r.model: continue
            m = r.model; kind = "mix" if "mixture" in m else "single"
            s = fz0_series(L, z[f"{m}|var0.975"], z[f"{m}|es"], 0.975)
            row = dict(variant=var, latent=lat, cond=route, kind=kind, exc=r.exc_rate_99 * 100,
                       kupiec=r.kupiec_p_99 > 0.05, fz0=r.fz0, blowup=r.fz0 > -3.0,
                       better=(r.dm_stat_vs_fhs < 0), sig_worse=(r.dm_stat_vs_fhs > 0) & (r.dm_p_vs_fhs < 0.05),
                       worst_asset=r.asset_exc_99_max * 100)
            for k, (a, b) in W.items():
                msk = (dates >= a) & (dates <= b); row[f"dFZ_{k}"] = np.mean(s[msk] - fh[msk])
            rows.append(row)
d = pd.DataFrame(rows)
agg = d.groupby(["kind", "latent", "cond"]).agg(
    seeds=("fz0", "size"), exc_med=("exc", "median"), kupiec=("kupiec", "sum"), fz0_med=("fz0", "median"),
    fz0_iqr=("fz0", lambda s: s.quantile(.75) - s.quantile(.25)), blowups=("blowup", "sum"),
    beat_fhs=("better", "sum"), sig_worse=("sig_worse", "sum"), worst_asset_med=("worst_asset", "median"),
    dFZ_covid=("dFZ_covid_onset", "median"), dFZ_2022=("dFZ_2022", "median"))
pd.set_option("display.width", 250)
print("FHS FZ0 = -3.712 (test, 2020-2025)\n")
print(agg.round(3).to_string())
d.to_csv("results/finance_e2b/e2b_per_seed.csv", index=False)
