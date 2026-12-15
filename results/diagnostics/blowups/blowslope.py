"""Stress-direction location shift of every single generator vs its blowup status, plus the data's own conditional mean."""
import glob, os, sys, numpy as np, pandas as pd, torch
sys.path.insert(0, os.getcwd())
from qnegan.config import load_config, resolve_path
from qnegan.finance.data import MarketData
from qnegan.finance.models import generate
torch.set_num_threads(4)
SP = os.path.dirname(__file__)
runs = pd.read_csv(os.path.join(SP, "blowdiag_runs.csv"))
single = runs[runs.kind == "single"].set_index("run")
data, rows = None, []
for d in ["results/finance_v4", "results/finance_e1e2", "results/finance_e2b"]:
    for rd in sorted(glob.glob(f"{d}/*_s[0-9]")):
        name = os.path.basename(rd)
        if name not in single.index or not os.path.exists(f"{rd}/model.pt"): continue
        if not any(name.startswith(p) for p in ("quantum6_qne", "quantum8_qne", "classical11_qne_s", "classical6_qne_s", "surrogate6")): continue
        ck = torch.load(f"{rd}/model.pt", weights_only=False, map_location="cpu")
        if data is None:
            cfg = ck["cfg"]
            if not os.path.exists(cfg["data"]["prices_path"]):
                cfg["data"]["prices_path"] = resolve_path(load_config()["data"]["prices_path"])
            data = MarketData(cfg); w = data.weights
            stress = np.array([1, 1, -1, 0.5, -1.0]); stress = stress / np.linalg.norm(stress)
            for nm, s in [("train", data.train), ("test", data.test)]:
                sc = s.c.numpy() @ stress; pe = (s.x.numpy() * data.ret_scale) @ w
                for lo in (0, 1.5, 3):
                    m = sc > lo
                    print(f"data {nm}: stress score > {lo}: n={m.sum():4d}  portfolio innovation mean={pe[m].mean():+.3f} sd={pe[m].std():.3f}")
            base = data.train.c.numpy().mean(0)
        G = ck["generators"].get("QNE-GAN (single)")
        if G is None: continue
        G.eval(); res = {}
        for s in (0, 3):
            torch.manual_seed(0)
            p = (generate(G, torch.tensor(base + s * stress, dtype=torch.float32)[None], 4000).numpy()[0] * data.ret_scale) @ w
            res[s] = (p.mean(), p.std())
        torch.manual_seed(0)
        pt = (generate(G, data.test.c, 500).numpy() * data.ret_scale) @ w
        rows.append(dict(run=name, latent=name.split("_")[0], mean0=res[0][0], mean3=res[3][0], sd3=res[3][1],
                         shift=res[3][0] - res[0][0], neg_q975_days=int((np.quantile(-pt, .975, axis=1) <= 0).sum()),
                         fz0=single.loc[name, "fz0"], blowup=single.loc[name, "fz0"] > -3))
r = pd.DataFrame(rows); pd.set_option("display.width", 200)
print(r.sort_values("shift").round(3).to_string())
r["pos_shift"] = r.shift > 0
print(pd.crosstab([r.latent], [r.pos_shift, r.blowup]))
print("\nblowup rate | positive shift:", r[r.pos_shift].blowup.mean().round(2), " | negative shift:", r[~r.pos_shift].blowup.mean().round(2))
r.to_csv(os.path.join(SP, "blowslope.csv"), index=False)
