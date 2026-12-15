"""Self-contained results report (HTML with embedded charts, plus a Markdown copy).

  qnegan report            -> results/finance/report/index.html and report.md

Everything the reader needs is inside the one HTML file (no external assets), so
it can be opened offline, attached to an email or served by the API at /v1/report.
"""
import base64
import html
import io
import json
import os
from datetime import datetime, timezone

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

import qnegan  # noqa: E402
from qnegan.config import resolve_path  # noqa: E402
from qnegan.registry import load_champion, rebuild  # noqa: E402

INK, MUTED, ACCENT, GOOD, BAD = "#172033", "#5a6478", "#0d7f80", "#2c7a50", "#b8374a"
plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.edgecolor": "#c9d0dc", "axes.labelcolor": INK, "xtick.color": MUTED,
                     "ytick.color": MUTED, "axes.titleweight": "bold", "axes.titlesize": 10})


def _png(fig):
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=140, bbox_inches="tight")
    plt.close(fig)
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()


def _img_file(path):
    if not os.path.exists(path):
        return None
    with open(path, "rb") as f:
        return "data:image/png;base64," + base64.b64encode(f.read()).decode()


def _fmt(v, nd=4):
    if v is None or (isinstance(v, float) and not np.isfinite(v)):
        return "–"
    if isinstance(v, (int, np.integer)):
        return f"{v:,}"
    a = abs(v)
    return f"{v:.2e}" if (a != 0 and (a < 1e-3 or a >= 1e5)) else f"{v:.{nd}g}"


def _table_html(df, pct_cols=(), highlight=None):
    head = "".join(f"<th>{html.escape(str(c))}</th>" for c in [df.index.name or "model", *df.columns])
    rows = []
    for idx, row in df.iterrows():
        cls = ' class="hl"' if highlight and idx == highlight else ""
        cells = [f"<td>{html.escape(str(idx))}</td>"]
        for c, v in row.items():
            if isinstance(v, str):
                cells.append(f"<td class='n'>{html.escape(v)}</td>")
            elif c in pct_cols and v is not None and np.isfinite(v):
                cells.append(f"<td class='n'>{v * 100:.2f}%</td>")
            else:
                cells.append(f"<td class='n'>{_fmt(v)}</td>")
        rows.append(f"<tr{cls}>{''.join(cells)}</tr>")
    return f"<div class='tbl'><table><thead><tr>{head}</tr></thead><tbody>{''.join(rows)}</tbody></table></div>"


def _zone(max_exc):
    if max_exc is None:
        return "–", "n"
    return ("green", "g") if max_exc <= 4 else (("yellow", "y") if max_exc <= 9 else ("red", "r"))


# --------------------------------------------------------------------------- charts


def chart_metric(agg, col, title, ref=None, pct=False):
    d = agg.dropna(subset=[col]).sort_values(col)
    if d.empty:
        return None
    fig, ax = plt.subplots(figsize=(8.5, 0.32 * len(d) + 1.2))
    y = np.arange(len(d))
    vals = d[col].values * (100 if pct else 1)
    err = d.get(f"{col}_ci95", pd.Series(0, index=d.index)).fillna(0).values * (100 if pct else 1)
    colors = [ACCENT if g else "#9aa6ba" for g in d["is_gan"]]
    ax.barh(y, vals, xerr=err, color=colors, height=0.6, error_kw={"ecolor": INK, "lw": 0.8, "capsize": 2})
    ax.set_yticks(y, d.index, fontsize=8)
    ax.invert_yaxis()
    if ref is not None:
        ax.axvline(ref * (100 if pct else 1), color=BAD, lw=1, ls="--")
    ax.set_title(title)
    return _png(fig)


def chart_backtest(npz_path, model, alpha=0.99):
    if not os.path.exists(npz_path):
        return None, None
    z = np.load(npz_path, allow_pickle=False)
    dates = pd.to_datetime(z["dates"])
    realized = z["realized"]
    keys = [(model, f"{model}|var{alpha}"), ("Filtered Hist Sim", f"Filtered Hist Sim|var{alpha}")]
    fig, ax = plt.subplots(figsize=(11, 3.6))
    ax.plot(dates, realized * 100, color="#b5bdcb", lw=0.6, label="realised loss")
    exc_series = {}
    for (name, key), col in zip(keys, [ACCENT, "#a8680f"], strict=False):
        if key not in z:
            continue
        v = z[key]
        exc = realized > v
        exc_series[name] = exc
        ax.plot(dates, v * 100, color=col, lw=1.1, label=f"{name} VaR 99% ({exc.sum()} exceptions)")
        ax.scatter(dates[exc], realized[exc] * 100, s=9, color=col, zorder=3)
    ax.set_ylabel("daily loss (%)"); ax.legend(fontsize=8, loc="upper left", frameon=False)
    ax.set_title("Test period: 99% VaR against realised portfolio losses")
    band = _png(fig)

    fig, ax = plt.subplots(figsize=(11, 2.6))
    for (name, exc), col in zip(exc_series.items(), [ACCENT, "#a8680f"], strict=False):
        counts = np.convolve(exc.astype(int), np.ones(250, int), mode="valid")
        ax.plot(dates[249:], counts, color=col, lw=1.4, label=name)
    ax.axhspan(-0.5, 4.5, color=GOOD, alpha=0.08); ax.axhspan(4.5, 9.5, color="#a8680f", alpha=0.08)
    ax.axhspan(9.5, max(12, ax.get_ylim()[1]), color=BAD, alpha=0.08)
    ax.set_ylabel("exceptions / 250 d"); ax.set_title("Basel traffic light (rolling 250-day 99% exceptions)")
    ax.legend(fontsize=8, frameon=False)
    return band, _png(fig)


def chart_psro(run_dir):
    path, mpath = os.path.join(run_dir, "psro.json"), os.path.join(run_dir, "psro_payoff.npy")
    if not (os.path.exists(path) and os.path.exists(mpath)):
        return None
    info, M = json.load(open(path)), np.load(mpath)
    fig, ax = plt.subplots(1, 3, figsize=(13, 3.4), gridspec_kw={"width_ratios": [1.2, 1, 1]})
    im = ax[0].imshow(M, cmap="viridis"); fig.colorbar(im, ax=ax[0], shrink=0.8)
    ax[0].set_title("Meta-game payoff V(Gᵢ, Dⱼ)"); ax[0].set_xlabel("discriminator j"); ax[0].set_ylabel("generator i")
    ax[1].bar(range(len(info["sigma_G"])), info["sigma_G"], color=ACCENT); ax[1].set_title("Equilibrium mixture σ_G")
    h = info.get("history", [])
    if h:
        ax[2].plot([r["iteration"] for r in h], [r["exploitability"] for r in h], marker="o", color=INK)
    ax[2].set_title("Exploitability (NashConv)"); ax[2].set_xlabel("PSRO iteration")
    return _png(fig)


# --------------------------------------------------------------------------- report


CSS = """
:root{--ink:#172033;--muted:#5a6478;--line:#d9dee7;--bg:#f5f7fa;--acc:#0d7f80;--g:#2c7a50;--y:#a8680f;--r:#b8374a}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.55 "Segoe UI",system-ui,sans-serif}
.wrap{max-width:1180px;margin:0 auto;padding:36px 20px 64px;display:grid;gap:28px}
h1{font-size:30px;margin:0}h2{font-size:20px;margin:0 0 10px}h3{font-size:15px;margin:0}
p{margin:0;max-width:75ch}.muted{color:var(--muted)}.eyebrow{font:12px ui-monospace,Consolas,monospace;letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
section{background:#fff;border:1px solid var(--line);border-radius:10px;padding:22px;display:grid;gap:14px}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px}
.kpi{border:1px solid var(--line);border-radius:8px;padding:12px 14px}.kpi b{display:block;font-size:22px;font-variant-numeric:tabular-nums}
.kpi span{font-size:12px;color:var(--muted)}
.chip{display:inline-block;padding:1px 9px;border-radius:99px;border:1px solid;font:12px ui-monospace,Consolas,monospace}
.chip.g{color:var(--g)}.chip.y{color:var(--y)}.chip.r{color:var(--r)}.chip.n{color:var(--muted)}
.tbl{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:13px;font-variant-numeric:tabular-nums}
th,td{padding:7px 10px;border-bottom:1px solid var(--line);text-align:left;white-space:nowrap}
th{font:11px ui-monospace,Consolas,monospace;text-transform:uppercase;letter-spacing:.05em;color:var(--muted)}
td.n{text-align:right}tr.hl td{background:#e2f4f3;font-weight:600}
img{max-width:100%;height:auto;display:block}ul{margin:0;padding-left:20px}
"""


def build_report(out_dir="results/finance"):
    out_dir = resolve_path(out_dir)
    runs, champ = rebuild(out_dir)
    champ = champ or load_champion(out_dir)
    agg = {s: pd.read_csv(os.path.join(out_dir, f"comparison_{s}.csv"), index_col=0)
           for s in ("val", "test") if os.path.exists(os.path.join(out_dir, f"comparison_{s}.csv"))}
    finished = [r for r in runs if r["status"] == "finished"]
    rep_dir = os.path.join(out_dir, "report")
    os.makedirs(rep_dir, exist_ok=True)
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    data_range = ""
    if finished:
        m = json.load(open(os.path.join(finished[0]["run_dir"], "manifest.json")))
        data_range = " · ".join(f"{k}: {v}" for k, v in (m.get("data_summary") or {}).items())

    parts, md = [], []
    parts.append(f"<header><div class='eyebrow'>QNE-GAN v{qnegan.__version__} · generated {now}</div>"
                 f"<h1>Market-risk backtest report</h1><p class='muted'>Hybrid quantum-classical GAN trained to a "
                 f"Nash equilibrium, forecasting 1-day VaR and Expected Shortfall for an equal-weight 8-ETF portfolio. "
                 f"{len(finished)} finished run(s). {html.escape(data_range)}</p></header>")
    md.append(f"# QNE-GAN market-risk backtest report\n\nGenerated {now} · {len(finished)} finished run(s).\n\n{data_range}\n")

    # ---- executive summary
    if champ:
        t = champ.get("test", {})
        zone, zc = _zone(t.get("max_exceptions_250d"))
        kup = t.get("kupiec_p_99")
        kup_chip = ("pass", "g") if (kup is not None and kup > 0.05) else ("fail", "r")
        dm_p, dm_s = t.get("dm_p_vs_fhs"), t.get("dm_stat_vs_fhs")
        if dm_p is None:
            dm_txt = "not available"
        elif dm_p < 0.05:
            dm_txt = "significantly better than FHS" if dm_s < 0 else "significantly worse than FHS"
        else:
            dm_txt = "not significantly different from FHS"
        flag = "" if champ["passed_validation_backtest"] else \
            "<p><span class='chip r'>warning</span> No GAN passed the validation backtest; the best one is shown.</p>"
        parts.append(f"""<section><h2>Executive summary</h2>
<p>Champion model (chosen on validation only): <b>{html.escape(champ['run'])} · {html.escape(champ['model'])}</b>.
Rule: {html.escape(champ['rule'])}.</p>{flag}
<div class='kpis'>
<div class='kpi'><span>Test exceptions at 99% (target 1%)</span><b>{_fmt((t.get('exc_rate_99') or 0) * 100, 3)}%</b></div>
<div class='kpi'><span>Kupiec coverage test</span><b><span class='chip {kup_chip[1]}'>{kup_chip[0]}</span></b><span>p = {_fmt(kup)}</span></div>
<div class='kpi'><span>Worst 250-day window</span><b><span class='chip {zc}'>{zone}</span></b><span>{_fmt(t.get('max_exceptions_250d'))} exceptions</span></div>
<div class='kpi'><span>Mean VaR 99%</span><b>{_fmt((t.get('mean_var_99') or 0) * 100, 3)}%</b><span>of portfolio value</span></div>
<div class='kpi'><span>Joint VaR/ES score (FZ0)</span><b>{_fmt(t.get('fz0'))}</b><span>vs FHS: {dm_txt}</span></div>
</div></section>""")
        md.append(f"## Executive summary\n\nChampion (validation-selected): **{champ['run']} · {champ['model']}**.\n\n"
                  f"| Test metric | Value |\n|---|---|\n| Exceptions at 99% | {_fmt((t.get('exc_rate_99') or 0) * 100, 3)}% |\n"
                  f"| Kupiec p | {_fmt(kup)} |\n| Worst 250-day window | {_fmt(t.get('max_exceptions_250d'))} ({zone}) |\n"
                  f"| Mean VaR 99% | {_fmt((t.get('mean_var_99') or 0) * 100, 3)}% |\n| FZ0 | {_fmt(t.get('fz0'))} ({dm_txt}) |\n")
    else:
        parts.append("<section><h2>Executive summary</h2><p>No finished runs yet. Run <code>qnegan grid</code>.</p></section>")

    # ---- comparison tables + charts
    from qnegan.grid import format_table
    for split, title in [("test", "Test period 2020 – 2025 (out of sample)"), ("val", "Validation 2018 – 2019")]:
        if split not in agg:
            continue
        a = agg[split]
        champ_label = None
        if champ:
            champ_label = f"{champ['run'].rsplit('_s', 1)[0]} · {champ['model'].replace('QNE-GAN ', '')}"
        parts.append(f"<section><h2>{title}</h2><p class='muted'>Mean ± 95% confidence interval across seeds. "
                     f"Sorted by FZ0 (lower is better). dm_p_vs_fhs is the Diebold–Mariano p-value against filtered "
                     f"historical simulation.</p>{_table_html(format_table(a), highlight=champ_label)}")
        if split == "test":
            for col, ttl, ref, pct in [("exc_rate_99", "Exception rate at 99% VaR (dashed: 1% target)", 0.01, True),
                                       ("fz0", "FZ0 joint VaR/ES loss (lower is better)", None, False)]:
                img = chart_metric(a, col, ttl, ref, pct)
                if img:
                    parts.append(f"<img alt='{ttl}' src='{img}'>")
        parts.append("</section>")
        md.append(f"## {title}\n\n{format_table(a).to_markdown()}\n")

    # ---- champion deep dive
    if champ and os.path.isdir(champ["run_dir"]):
        band, light = chart_backtest(os.path.join(champ["run_dir"], "forecasts_test.npz"), champ["model"])
        train_img = _img_file(os.path.join(champ["run_dir"], "training.png"))
        psro_img = chart_psro(champ["run_dir"])
        blocks = [f"<img alt='VaR band' src='{band}'>" if band else "",
                  f"<img alt='traffic light' src='{light}'>" if light else "",
                  "<h3>Training and equilibrium diagnostics</h3>" if (train_img or psro_img) else "",
                  f"<img alt='training' src='{train_img}'>" if train_img else "",
                  f"<img alt='PSRO' src='{psro_img}'>" if psro_img else ""]
        parts.append(f"<section><h2>Champion: {html.escape(champ['model'])}</h2>{''.join(blocks)}</section>")

    # ---- run registry
    if runs:
        reg = pd.DataFrame([{"run": r["run"], "status": r["status"], "source": r["source"],
                             "generator": r["generator"], "method": r["method"], "gamma": r["gamma"],
                             "psro": r["psro"], "filter": r["filter"], "seed": r["seed"],
                             "minutes": round((r["seconds"] or 0) / 60, 1)} for r in runs]).set_index("run")
        parts.append(f"<section><h2>Runs</h2>{_table_html(reg.astype(str))}</section>")

    parts.append("""<section><h2>Method and model card</h2><ul>
<li><b>Data:</b> daily adjusted closes of SPY, QQQ, IWM, EFA, EEM, TLT, HYG and GLD. Train 2008–2017, validation 2018–2019, test 2020 to the end of the data. Validation is used for checkpoint selection, calibration and the champion; the test split is used only for reporting.</li>
<li><b>Model:</b> per-asset GARCH(1,1) volatility forecasts (fitted on train, information up to t−1). The GAN generates the standardised innovations, conditioned on five regime features. The generator is a 6-qubit, 4-layer parameterised circuit (exact state-vector simulation) with a classical decoder; the classical ablation replaces the circuit with Gaussian noise.</li>
<li><b>Training:</b> extragradient with consensus optimisation (Nash-seeking dynamics), spectrally normalised discriminator, gradient clipping, validation-FZ0 checkpoint selection. PSRO builds a population meta-game and solves its exact mixed Nash equilibrium by linear programming; a sanity gate keeps diverged networks out of the mixture.</li>
<li><b>Evaluation:</b> Kupiec, Christoffersen, Basel traffic light, Acerbi–Szekely Z2, pinball and FZ0 scores, and Diebold–Mariano tests against filtered historical simulation. "Calibrated" variants rescale VaR/ES by one factor fitted on validation.</li>
<li><b>Limitations:</b> simulated (noise-free unless stated) quantum circuit; no quantum advantage is claimed. Equal-weight portfolio, 1-day horizon. Results depend on the 2020–2025 test window; three seeds give wide intervals.</li>
</ul></section>""")

    doc = (f"<!doctype html><html lang='en'><head><meta charset='utf-8'><meta name='viewport' "
           f"content='width=device-width,initial-scale=1'><title>QNE-GAN Risk Report</title><style>{CSS}</style>"
           f"</head><body><div class='wrap'>{''.join(parts)}</div></body></html>")
    path = os.path.join(rep_dir, "index.html")
    with open(path, "w", encoding="utf-8") as f:
        f.write(doc)
    with open(os.path.join(rep_dir, "report.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md))
    return path


if __name__ == "__main__":
    print(build_report())
