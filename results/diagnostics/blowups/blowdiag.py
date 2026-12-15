"""Where does FZ0 blow up? Per-day decomposition of every uncalibrated GAN forecast."""
import glob, os, sys, numpy as np, pandas as pd
sys.path.insert(0, os.getcwd())
from qnegan.finance.risk import fz0_series, sanitize
DIRS = ["results/finance_v4", "results/finance_e1e2", "results/finance_e2b"]
PAT = ["quantum6_qne", "quantum8_qne", "classical11_qne", "classical6_qne", "surrogate6_qne",
       "quantum6_qne_headcond", "quantum8_qne_headcond", "surrogate6_qne_headcond",
       "quantum6_qne_boundcond", "quantum8_qne_boundcond", "surrogate6_qne_boundcond"]
rows, days = [], []
for d in DIRS:
    for v in PAT:
        for run in sorted(glob.glob(f"{d}/{v}_s[0-9]")):
            if not os.path.exists(f"{run}/forecasts_test.npz"): continue
            z = np.load(f"{run}/forecasts_test.npz"); L = z["realized"]; dates = pd.to_datetime(z["dates"])
            fv, fe = z["Filtered Hist Sim|var0.975"], z["Filtered Hist Sim|es"]
            fh = fz0_series(L, fv, fe, .975)
            for m in ("QNE-GAN (single)", "QNE-GAN (Nash mixture)"):
                if f"{m}|es" not in z.files: continue
                var, es = z[f"{m}|var0.975"], z[f"{m}|es"]
                s = fz0_series(L, var, es, .975); diff = s - fh
                order = np.argsort(-diff); top = order[:5]
                hit = L > var
                rows.append(dict(run=os.path.basename(run), kind="mix" if "mixture" in m else "single",
                    fz0=s.mean(), excess=diff.mean(), top5_share=diff[top].sum() / max(diff.sum(), 1e-9),
                    top1_date=str(dates[order[0]].date()), top1_diff=diff[order[0]],
                    es_min=es.min(), es_over_fhs_med=np.median(es / fe), es_over_fhs_min=np.min(es / fe),
                    es_over_fhs_max=np.max(es / fe), es_var_min=np.min(es / var),
                    hitrate=hit.mean(), nonpos_es=(es <= 0).sum(), nan=np.isnan(es).sum()))
                for i in top:
                    days.append(dict(run=os.path.basename(run), kind=rows[-1]["kind"], date=str(dates[i].date()),
                        diff=diff[i], loss=L[i], var=var[i], es=es[i], fhs_var=fv[i], fhs_es=fe[i], hit=bool(hit[i])))
r = pd.DataFrame(rows); r["blowup"] = r.fz0 > -3
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 30)
print(r[r.blowup].round(4).to_string())
print("\nnon-blowups summary:\n", r[~r.blowup][["es_over_fhs_med","es_over_fhs_min","es_over_fhs_max","es_var_min","hitrate"]].describe().round(3))
dd = pd.DataFrame(days); bl = set(r[r.blowup].run + r[r.blowup].kind)
dd = dd[(dd.run + dd.kind).isin(bl)]
print("\nTop days in blowups:\n", dd.round(4).to_string())
r.to_csv(os.path.join(os.path.dirname(__file__), "blowdiag_runs.csv"), index=False)
dd.to_csv(os.path.join(os.path.dirname(__file__), "blowdiag_days.csv"), index=False)
