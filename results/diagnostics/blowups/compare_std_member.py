"""Raw vs standardised scoring for every E1/E2/E2b cell: single, mixture, calibrated and uncalibrated."""
import glob, os, sys, numpy as np, pandas as pd
sys.path.insert(0, os.getcwd())
from qnegan.finance.risk import fz0_series
CELLS = {
    "classical11_qne": ("results/finance_v4", "Gaussian 11", "head"),
    "classical6_qne": ("results/finance_v4", "Gaussian 6", "head"),
    "quantum6_qne": ("results/finance_v4", "circuit 6q", "angles"),
    "quantum6_qne_headcond": ("results/finance_e1e2", "circuit 6q", "head"),
    "quantum6_qne_boundcond": ("results/finance_e2b", "circuit 6q", "bounded"),
    "quantum8_qne": ("results/finance_v4", "circuit 8q", "angles"),
    "quantum8_qne_headcond": ("results/finance_e1e2", "circuit 8q", "head"),
    "quantum8_qne_boundcond": ("results/finance_e2b", "circuit 8q", "bounded"),
    "surrogate6_qne": ("results/finance_e1e2", "surrogate 6", "angles"),
    "surrogate6_qne_headcond": ("results/finance_e1e2", "surrogate 6", "head"),
    "surrogate6_qne_boundcond": ("results/finance_e2b", "surrogate 6", "bounded"),
}
W = {"covid": ("2020-02-20", "2020-03-31"), "2022": ("2022-01-01", "2022-10-31")}
rows = []
for var, (d0, lat, route) in CELLS.items():
    for scoring, d in (("raw", d0), ("std_pooled", "results/finance_std"), ("std_member", "results/finance_std2")):
        for f in sorted(glob.glob(f"{d}/{var}_s[0-9]/backtest_test.csv")):
            run = os.path.dirname(f); df = pd.read_csv(f); z = np.load(f"{run}/forecasts_test.npz")
            dates = pd.to_datetime(z["dates"]); L = z["realized"]
            fh = fz0_series(L, z["Filtered Hist Sim|var0.975"], z["Filtered Hist Sim|es"], 0.975)
            for _, r in df[df.is_gan].iterrows():
                m = r.model
                s = fz0_series(L, z[f"{m}|var0.975"], z[f"{m}|es"], 0.975)
                row = dict(run=os.path.basename(run), variant=var, latent=lat, cond=route, scoring=scoring,
                           kind=("mix" if "mixture" in m else "single") + (" cal" if "calibrated" in m else ""),
                           exc=r.exc_rate_99 * 100, kupiec=r.kupiec_p_99 > 0.05, red=r.pct_red > 0, fz0=r.fz0,
                           blowup=r.fz0 > -3.0, better=r.dm_stat_vs_fhs < 0,
                           sig_better=(r.dm_stat_vs_fhs < 0) & (r.dm_p_vs_fhs < 0.05),
                           sig_worse=(r.dm_stat_vs_fhs > 0) & (r.dm_p_vs_fhs < 0.05),
                           worst_asset=r.asset_exc_99_max * 100, asset_pass=r.asset_kupiec_pass_frac,
                           z2=r.es_z2, k=r.get("calibration_k", np.nan))
                for k, (a, b) in W.items():
                    msk = (dates >= a) & (dates <= b); row[f"dFZ_{k}"] = np.mean(s[msk] - fh[msk])
                rows.append(row)
d = pd.DataFrame(rows)
out = os.path.join("results", "finance_std2"); d.to_csv(os.path.join(out, "std_member_per_seed.csv"), index=False)
pd.set_option("display.width", 260); pd.set_option("display.max_rows", 200)
agg = lambda g: g.agg(n=("fz0", "size"), fz0_med=("fz0", "median"), blowups=("blowup", "sum"),
                      beat_fhs=("better", "sum"), sig_better=("sig_better", "sum"), sig_worse=("sig_worse", "sum"),
                      exc_med=("exc", "median"), kupiec=("kupiec", "sum"), red=("red", "sum"),
                      worst_asset_med=("worst_asset", "median"), asset_pass_med=("asset_pass", "median"),
                      dFZ_covid=("dFZ_covid", "median"), dFZ_2022=("dFZ_2022", "median"), k_med=("k", "median"))
print("FHS test FZ0 = -3.712; exceptions at 99%; worst asset = max per-asset 99% exception rate (%)\n")
for kind in ["single", "single cal", "mix", "mix cal"]:
    print(f"=== {kind} ===")
    print(agg(d[d.kind == kind].groupby(["latent", "cond", "scoring"])).round(3).to_string(), "\n")
d["family"] = np.where(d.latent.str.startswith("Gaussian"), "Gaussian", "periodic (circuit+surrogate)")
print("=== pooled by latent family ===")
print(agg(d.groupby(["kind", "family", "scoring"])).round(3).to_string())
