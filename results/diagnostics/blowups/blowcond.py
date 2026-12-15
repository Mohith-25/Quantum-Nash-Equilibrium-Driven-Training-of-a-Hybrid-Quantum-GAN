"""Are collapse days out-of-range conditions, and what does the generator do there?"""
import os, sys, numpy as np, pandas as pd, torch
sys.path.insert(0, os.getcwd())
from qnegan.config import load_config, resolve_path
from qnegan.finance.data import MarketData, COND_NAMES
from qnegan.finance.models import generate
torch.set_num_threads(4)
RUNS = {  # (run dir, generator key word) ; blowups first, stable references after
 "surr_s1 (blowup)": "results/finance_e1e2/surrogate6_qne_s1",
 "surr_bound_s0 (blowup)": "results/finance_e2b/surrogate6_qne_boundcond_s0",
 "q8_s2 (blowup)": "results/finance_v4/quantum8_qne_s2",
 "q6_bound_s2 (blowup)": "results/finance_e2b/quantum6_qne_boundcond_s2",
 "q6_s2 (stable)": "results/finance_v4/quantum6_qne_s2",
 "surr_s0 (stable)": "results/finance_e1e2/surrogate6_qne_s0",
 "gauss11_s0 (stable)": "results/finance_v4/classical11_qne_s0",
 "gauss11_s1 (stable)": "results/finance_v4/classical11_qne_s1",
}
DAYS = ["2020-03-12", "2020-03-16", "2020-03-18", "2020-03-27", "2020-03-31", "2020-04-01", "2025-04-04", "2025-04-10"]
data = None
out = []
for label, rd in RUNS.items():
    ck = torch.load(os.path.join(rd, "model.pt"), weights_only=False, map_location="cpu")
    cfg = ck["cfg"]
    if not os.path.exists(cfg["data"]["prices_path"]):
        cfg["data"]["prices_path"] = resolve_path(load_config()["data"]["prices_path"])
    if data is None:
        data = MarketData(cfg)
        tr, te = data.train.c.numpy(), data.test.c.numpy()
        lo, hi = tr.min(0), tr.max(0)
        dates = pd.Index(data.test.dates)
        print("train range (z):", dict(zip(COND_NAMES, zip(lo.round(2), hi.round(2)))))
        outside = ((te < lo) | (te > hi)).any(1)
        print(f"test days with any condition outside the training range: {outside.sum()} / {len(te)}")
        for dd in DAYS:
            i = dates.get_loc(pd.Timestamp(dd))
            print(dd, dict(zip(COND_NAMES, te[i].round(2))), "OUT" if outside[i] else "")
        w = data.weights
    G = ck["generators"]["QNE-GAN (single)"] if "QNE-GAN (single)" in ck["generators"] else list(ck["generators"].values())[0]
    torch.manual_seed(0)
    x = generate(G.eval(), data.test.c, 2000).numpy() * data.ret_scale      # GARCH innovations (T, n, d)
    port = x @ w                                                             # portfolio innovation (return space)
    mu, sd = port.mean(1), port.std(1)
    q = np.quantile(-port, .975, axis=1)                                     # 97.5% loss quantile in sigma units
    for dd in DAYS:
        i = dates.get_loc(pd.Timestamp(dd))
        out.append(dict(model=label, date=dd, mean=mu[i], std=sd[i], q975_loss=q[i]))
    out.append(dict(model=label, date="all-test median", mean=np.median(mu), std=np.median(sd), q975_loss=np.median(q)))
    # condition sweep: push the stress features (vol up, ret_5d and drawdown down) beyond the training range
    base = data.train.c.numpy().mean(0)
    stress_dir = np.array([1, 1, -1, 0.5, -1.0])
    for s in [0, 2, 4, 6, 8, 10]:
        c = torch.tensor(base + s * stress_dir, dtype=torch.float32)[None]
        torch.manual_seed(0)
        p = (generate(G, c, 4000).numpy()[0] * data.ret_scale) @ w
        out.append(dict(model=label, date=f"sweep {s} sd", mean=p.mean(), std=p.std(), q975_loss=np.quantile(-p, .975)))
r = pd.DataFrame(out)
pd.set_option("display.width", 250)
for k in ["mean", "q975_loss", "std"]:
    print(f"\n{k}:\n", r.pivot(index="date", columns="model", values=k).round(3).to_string())
