"""Post-hoc test of the diagnosis: remove the generated conditional mean (and optionally fix the scale)."""
import glob, os, re, sys, numpy as np, pandas as pd, torch
sys.path.insert(0, os.getcwd())
from qnegan.config import load_config, resolve_path
from qnegan.finance.data import MarketData
from qnegan.finance.models import generate
from qnegan.finance import risk
torch.set_num_threads(6)
SP = os.path.dirname(__file__)
data, rows = None, []
for d in ["results/finance_v4", "results/finance_e1e2", "results/finance_e2b"]:
    for rd in sorted(glob.glob(f"{d}/*_s[0-9]")):
        name = os.path.basename(rd)
        if not re.fullmatch(r"(quantum6|quantum8|classical11|classical6|surrogate6)_qne(_headcond|_boundcond)?_s\d", name)                 or not os.path.exists(f"{rd}/model.pt"):
            continue
        ck = torch.load(f"{rd}/model.pt", weights_only=False, map_location="cpu"); cfg = ck["cfg"]
        G = ck["generators"].get("QNE-GAN (single)")
        if G is None: continue
        if data is None:
            if not os.path.exists(cfg["data"]["prices_path"]):
                cfg["data"]["prices_path"] = resolve_path(load_config()["data"]["prices_path"])
            data = MarketData(cfg); s = data.test
            L = risk.portfolio_losses(s.r[:, None, :], data.weights)[:, 0]
            Lasset = -np.expm1(s.r)
        torch.manual_seed(cfg["seed"])
        x = generate(G.eval(), s.c, 2000).numpy()                            # scaled innovations (T, n, d)
        variants = {"raw": x, "demeaned": x - x.mean(1, keepdims=True),
                    "demeaned+unit_sd": (x - x.mean(1, keepdims=True)) / x.std(1, keepdims=True)}
        row = dict(run=name, latent=name.split("_")[0], route=("head" if "headcond" in name else "bounded" if "boundcond" in name else "angles"))
        for k, v in variants.items():
            scen = data.to_returns(v, s.sigma)
            loss = risk.portfolio_losses(scen, data.weights)
            var, es = risk.var_es_from_scenarios(loss, .975)
            v99 = np.quantile(loss, .99, axis=1)
            av = np.quantile(-np.expm1(scen), .99, axis=1)
            row[f"fz0_{k}"] = risk.fz0_loss(L, var, es, .975)
            row[f"exc99_{k}"] = 100 * (L > v99).mean()
            row[f"worst_{k}"] = 100 * (Lasset > av).mean(0).max()
        rows.append(row); print(name, {k: round(v, 3) for k, v in row.items() if k.startswith("fz0")}, flush=True)
r = pd.DataFrame(rows); r.to_csv(os.path.join(SP, "demean.csv"), index=False)
pd.set_option("display.width", 250)
g = r.groupby("latent")
print("\nmedian FZ0 / blowups (FZ0 > -3) per latent; FHS = -3.712")
for k in ["raw", "demeaned", "demeaned+unit_sd"]:
    print(k, pd.DataFrame({"fz0_med": g[f"fz0_{k}"].median(), "blowups": g[f"fz0_{k}"].apply(lambda s: (s > -3).sum()),
          "n": g.size(), "beat_fhs": g[f"fz0_{k}"].apply(lambda s: (s < -3.712).sum()),
          "exc99_med": g[f"exc99_{k}"].median(), "worst_asset_med": g[f"worst_{k}"].median()}).round(3).to_string(), "\n")
