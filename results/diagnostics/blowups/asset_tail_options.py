"""Per-asset 99% VaR scale options for calibrated models (standardized scenarios), fitted on val, scored on test.
fz0_k: the FZ0 factor; per_asset: pinball per asset; port_tail: the portfolio pinball scale;
pooled: one pinball scale fitted on all assets' validation losses stacked."""
import glob, json, os, sys, numpy as np, pandas as pd, torch
sys.path.insert(0, os.getcwd())
from qnegan.config import load_config, resolve_path
from qnegan.finance import risk
from qnegan.finance.data import MarketData
from qnegan.pipeline import gan_forecasts
torch.set_num_threads(int(sys.argv[2]) if len(sys.argv) > 2 else 4)
part = int(sys.argv[1]) if len(sys.argv) > 1 else -1
data, rows = None, []
runs = sorted(glob.glob("results/finance_tail/*_s[0-9]"))
for j, rd in enumerate(runs):
    if part >= 0 and j % 3 != part:
        continue
    ck = torch.load(f"{rd}/model.pt", weights_only=False, map_location="cpu"); cfg = ck["cfg"]
    if data is None:
        if not os.path.exists(cfg["data"]["prices_path"]):
            cfg["data"]["prices_path"] = resolve_path(load_config()["data"]["prices_path"])
        data = MarketData(cfg)
    lv, lt = -np.expm1(data.val.r), -np.expm1(data.test.r)
    for name, G in ck["generators"].items():
        q = {}
        for sp in ("val", "test"):
            q[sp] = gan_forecasts(G.eval(), data, sp, cfg["risk"]["n_scenarios"], [.99], .975, cfg["seed"] + 7,
                                  asset_alpha=.99, standardize=True)[3]
        k, kt = ck["calibration"][name], ck["calibration_tail"][name]
        opts = {"fz0_k": np.full(lv.shape[1], k), "per_asset": np.asarray(kt["k_assets"]),
                "port_tail": np.full(lv.shape[1], kt["k"]),
                "pooled": np.full(lv.shape[1], risk.fit_quantile_scale(lv.ravel(), q["val"].ravel(), .99))}
        for o, ka in opts.items():
            exc = lt > ka * q["test"]
            rate = exc.mean(0)
            rows.append(dict(run=os.path.basename(rd), model=name, option=o, k_med=float(np.median(ka)),
                             worst=100 * rate.max(), mean=100 * rate.mean(),
                             asset_pass=np.mean([risk.kupiec_pof(exc[:, i], .99)[1] > .05 for i in range(exc.shape[1])]),
                             over3=(rate > .03).any()))
    print(os.path.basename(rd), flush=True)
pd.DataFrame(rows).to_csv(f"results/finance_tail/asset_tail_options_{part}.csv", index=False)
