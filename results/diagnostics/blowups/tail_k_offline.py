"""Offline check: fit a separate 99% scale k99 on validation (pinball loss at 99%) and apply it on test."""
import glob, os, sys, numpy as np, pandas as pd
sys.path.insert(0, os.getcwd())
from qnegan.finance import risk
grid = np.arange(0.5, 3.0001, 0.01)
rows = []
for rd in sorted(glob.glob("results/finance_std2/*_s[0-9]")):
    v, t = np.load(f"{rd}/forecasts_val.npz"), np.load(f"{rd}/forecasts_test.npz")
    for m in ["QNE-GAN (single)", "QNE-GAN (Nash mixture)", "Filtered Hist Sim"]:
        if f"{m}|var0.99" not in v.files:
            continue
        kv = grid[np.argmin([risk.pinball_loss(v["realized"], k * v[f"{m}|var0.99"], .99) for k in grid])]
        for lab, k in [("raw", 1.0), ("k99", kv)]:
            exc = t["realized"] > k * t[f"{m}|var0.99"]
            excv = v["realized"] > k * v[f"{m}|var0.99"]
            rows.append(dict(run=os.path.basename(rd), model=m, scale=lab, k99=k, val_exc=100 * excv.mean(),
                             test_exc=100 * exc.mean(), kupiec=risk.kupiec_pof(exc, .99)[1] > .05,
                             red=risk.basel_traffic_light(exc).get("pct_red", 0) > 0))
r = pd.DataFrame(rows)
r["fam"] = np.where(r.run.str.startswith("classical"), "Gaussian", "periodic")
print(len(v["realized"]), "val days", len(t["realized"]), "test days")
print(r.groupby(["model", "fam", "scale"]).agg(n=("run", "size"), k99=("k99", "median"), val_exc=("val_exc", "median"),
      test_exc=("test_exc", "median"), kupiec=("kupiec", "sum"), red=("red", "sum")).round(3).to_string())
