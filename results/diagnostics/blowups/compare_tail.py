"""FZ0-only calibration (results/finance_std2) vs + tail calibration (results/finance_tail), both standardized."""
import glob, os, sys, numpy as np, pandas as pd
sys.path.insert(0, os.getcwd())
rows = []
for scoring, d in [("fz0_k", "results/finance_std2"), ("fz0_k+tail_k", "results/finance_tail")]:
    for rd in sorted(glob.glob(f"{d}/*_s[0-9]")):
        f = f"{rd}/backtest_test.csv"
        if not os.path.exists(f):
            continue
        t = pd.read_csv(f, index_col=0)
        a = pd.read_csv(f"{rd}/backtest_val.csv", index_col=0)
        for m in t.index:
            if "calibrated" not in m and m != "Filtered Hist Sim":
                continue
            r = t.loc[m]
            rows.append(dict(scoring=scoring, run=os.path.basename(rd), model=m,
                             fam="Gaussian" if os.path.basename(rd).startswith("classical") else "periodic",
                             val_exc99=100 * a.loc[m, "exc_rate_99"], exc99=100 * r["exc_rate_99"],
                             kupiec99=r["kupiec_p_99"] > .05, cc99=r["christ_cc_p_99"] > .05,
                             red=r.get("pct_red", 0) > 0, exc95=100 * r["exc_rate_95"], fz0=r["fz0"],
                             beat_fhs=r["fz0"] < t.loc["Filtered Hist Sim", "fz0"],
                             sig_better=(r.get("dm_p_vs_fhs", 1) < .05) and r["fz0"] < t.loc["Filtered Hist Sim", "fz0"],
                             asset_worst=100 * r.get("asset_exc_99_max", np.nan),
                             asset_pass=r.get("asset_kupiec_pass_frac", np.nan), k=r.get("calibration_k"),
                             k_tail=r.get("calibration_k_tail", np.nan)))
x = pd.DataFrame(rows)
x.to_csv("results/finance_tail/tail_vs_fz0k_per_seed.csv", index=False)
pd.set_option("display.width", 250)
print(x.groupby(["model", "fam", "scoring"]).agg(
    n=("run", "size"), val_exc99=("val_exc99", "median"), exc99=("exc99", "median"), kupiec99=("kupiec99", "sum"),
    cc99=("cc99", "sum"), red=("red", "sum"), exc95=("exc95", "median"), fz0=("fz0", "median"),
    beat_fhs=("beat_fhs", "sum"), sig_better=("sig_better", "sum"), asset_worst=("asset_worst", "median"),
    asset_pass=("asset_pass", "median"), k=("k", "median"), k_tail=("k_tail", "median")).round(3).to_string())
