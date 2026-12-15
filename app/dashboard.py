"""QNE-GAN risk dashboard (Streamlit, multi-page).

  qnegan dashboard            (or: streamlit run app/dashboard.py -- --results results/finance_v3_dev)

Eight pages (PAGE_TITLES below is the single source of truth, also used by the docs and a test):
Risk Overview · Data and Method · Forecast Track Record · Backtest Results · VaR Backtest Paths ·
Stress Lab · Equilibrium Diagnostics · Reports and Runs

Every output is a risk forecast for a long-only ETF portfolio, not a trading signal or
investment advice.
"""
import json
import os
import sys
import tempfile

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from qnegan import __version__  # noqa: E402
from qnegan.finance import live  # noqa: E402
from qnegan.finance.service import ServiceCache  # noqa: E402
from qnegan.registry import list_runs, load_champion, results_table  # noqa: E402

PAGE_TITLES = ["Risk Overview", "Data and Method", "Forecast Track Record", "Backtest Results",
               "VaR Backtest Paths", "Stress Lab", "Equilibrium Diagnostics", "Reports and Runs"]
DISCLAIMER = ("These are risk forecasts (loss ranges and limits) for research use. They are not trading signals "
              "or investment advice.")
CALIBRATION_CAVEAT = ("Calibration factors are fitted on the validation period. In v3 they were below one after a calm "
                      "validation period and made the test forecasts less cautious, so calibrated rows can lose coverage "
                      "when markets move from calm to stressed.")


def _results_arg():
    """`streamlit run app/dashboard.py -- --results <folder>` or QNE_RESULTS; default the newest folder with a champion."""
    if "--results" in sys.argv:
        return os.path.abspath(sys.argv[sys.argv.index("--results") + 1])
    default = os.path.join(ROOT, "results", "finance")
    for cand in ("finance_v4", "finance_v3_dev"):
        if os.path.exists(os.path.join(ROOT, "results", cand, "champion.json")):
            default = os.path.join(ROOT, "results", cand)
            break
    return os.environ.get("QNE_RESULTS", default)


RESULTS = _results_arg()

# palette (dark theme, see .streamlit/config.toml)
BG, CARD, LINE, MUTED, TEXT = "#0b1220", "#121b2e", "#22304d", "#8a97b1", "#e6ebf5"
TEAL, BLUE, AMBER, ROSE, GREEN, VIOLET, GREY = "#2dd4bf", "#5b8def", "#f5a524", "#f43f5e", "#22c55e", "#a78bfa", "#64748b"
VERDICT = {"hit": ("✅", "Right", GREEN), "above": ("🔼", "Up-side miss", BLUE),
           "breach95": ("⚠️", "VaR 95 breach", AMBER), "breach99": ("❌", "VaR 99 breach", ROSE)}

st.set_page_config(page_title="QNE-GAN Risk Desk", page_icon="◈", layout="wide", initial_sidebar_state="collapsed")

st.markdown(f"""
<style>
  .block-container {{padding-top: 3.2rem; padding-bottom: 3rem; max-width: 1480px;}}
  h1, h2, h3 {{letter-spacing: -0.01em;}}
  [data-testid="stHeader"] {{background: {BG}cc; backdrop-filter: blur(6px);}}
  .hero {{background: linear-gradient(135deg, #12213f 0%, #0f1a30 55%, #0d2a2c 100%);
          border: 1px solid {LINE}; border-radius: 18px; padding: 22px 26px; margin-bottom: 18px;}}
  .hero .eyebrow {{color: {TEAL}; font-size: .78rem; font-weight: 600; letter-spacing: .12em; text-transform: uppercase;}}
  .hero .title {{font-size: 1.75rem; font-weight: 700; margin: 4px 0 2px 0; color: {TEXT};}}
  .hero .sub {{color: {MUTED}; font-size: .92rem;}}
  .chip {{display: inline-block; padding: 3px 10px; margin: 8px 6px 0 0; border-radius: 999px; font-size: .78rem;
          background: #1a2742; border: 1px solid {LINE}; color: {TEXT};}}
  .chip b {{color: {TEAL}; font-weight: 600;}}
  .kpis {{display: grid; grid-template-columns: repeat(auto-fit, minmax(170px, 1fr)); gap: 12px; margin: 6px 0 16px 0;}}
  .kpi {{background: {CARD}; border: 1px solid {LINE}; border-radius: 14px; padding: 14px 16px; position: relative; overflow: hidden;}}
  .kpi:before {{content: ""; position: absolute; left: 0; top: 0; bottom: 0; width: 3px; background: var(--tone);}}
  .kpi .l {{color: {MUTED}; font-size: .74rem; text-transform: uppercase; letter-spacing: .07em; font-weight: 600;}}
  .kpi .v {{font-size: 1.55rem; font-weight: 700; margin-top: 4px; color: {TEXT}; font-variant-numeric: tabular-nums;}}
  .kpi .s {{color: {MUTED}; font-size: .78rem; margin-top: 2px;}}
  .section {{font-size: .8rem; font-weight: 700; color: {MUTED}; text-transform: uppercase; letter-spacing: .1em;
             margin: 18px 0 6px 0; border-bottom: 1px solid {LINE}; padding-bottom: 6px;}}
  .forecast {{background: {CARD}; border: 1px solid {LINE}; border-radius: 16px; padding: 18px 20px;}}
  .forecast .big {{font-size: 2.1rem; font-weight: 750; color: {TEXT}; font-variant-numeric: tabular-nums;}}
  .forecast .lbl {{color: {MUTED}; font-size: .78rem; text-transform: uppercase; letter-spacing: .08em; font-weight: 600;}}
  .forecast .row {{display: flex; justify-content: space-between; padding: 7px 0; border-top: 1px solid {LINE}; font-size: .9rem;}}
  .forecast .row span:last-child {{font-weight: 600; font-variant-numeric: tabular-nums;}}
  .note {{color: {MUTED}; font-size: .82rem;}}
  [data-testid="stExpander"] details {{border: 1px solid {LINE}; border-radius: 12px; background: {CARD};}}
  [data-testid="stExpander"] summary:hover {{color: {TEAL};}}
  [data-testid="stMetric"] {{background: {CARD}; border: 1px solid {LINE}; border-radius: 12px; padding: 10px 14px;}}
  div[data-testid="stDataFrame"] {{border: 1px solid {LINE}; border-radius: 10px;}}
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------------------------------- helpers


def style(fig, h=340, title=None, legend=True):
    fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                      height=h, margin=dict(l=8, r=8, t=44 if title else 12, b=8),
                      title=dict(text=title or "", font=dict(size=14, color=TEXT), x=0, xanchor="left"),
                      font=dict(family="Inter, Segoe UI, sans-serif", size=12, color=MUTED),
                      legend=dict(orientation="h", y=1.02, yanchor="bottom", x=1, xanchor="right", bgcolor="rgba(0,0,0,0)")
                      if legend else None, showlegend=legend, hoverlabel=dict(bgcolor=CARD, bordercolor=LINE))
    fig.update_xaxes(gridcolor="#1b2740", zerolinecolor=LINE, linecolor=LINE)
    fig.update_yaxes(gridcolor="#1b2740", zerolinecolor=LINE, linecolor=LINE)
    return fig


def show(fig, key=None):
    st.plotly_chart(fig, width="stretch", config={"displaylogo": False}, key=key)


def hero(eyebrow, title, sub, chips=()):
    c = "".join(f'<span class="chip">{k} <b>{v}</b></span>' for k, v in chips)
    st.markdown(f'<div class="hero"><div class="eyebrow">{eyebrow}</div><div class="title">{title}</div>'
                f'<div class="sub">{sub}</div>{c}</div>', unsafe_allow_html=True)
    st.caption(DISCLAIMER)


def kpis(items):
    """items: (label, value, sub, colour)"""
    html = "".join(f'<div class="kpi" style="--tone:{c}"><div class="l">{lbl}</div><div class="v">{v}</div>'
                   f'<div class="s">{s}</div></div>' for lbl, v, s, c in items)
    st.markdown(f'<div class="kpis">{html}</div>', unsafe_allow_html=True)


def section(text):
    st.markdown(f'<div class="section">{text}</div>', unsafe_allow_html=True)


def pct(x, sign=False, d=2):
    return "–" if x is None or (isinstance(x, float) and np.isnan(x)) else (f"{x * 100:+.{d}f}%" if sign else f"{x * 100:.{d}f}%")


def nice_date(s):
    return pd.Timestamp(s).strftime("%a %d %b %Y")


@st.cache_resource
def services():
    return ServiceCache(size=4)


@st.cache_data(ttl=30)
def runs_df():
    return pd.DataFrame(list_runs(RESULTS))


@st.cache_data(ttl=30)
def comparison(split):
    path = os.path.join(RESULTS, f"comparison_{split}.csv")
    return pd.read_csv(path, index_col=0) if os.path.exists(path) else pd.DataFrame()


@st.cache_data(ttl=30)
def long_table(split):
    return results_table(RESULTS, split)


@st.cache_data
def _load_book(mtime):
    return live.load_log()


def book():
    mtime = os.path.getmtime(live.LOG_JSON) if os.path.exists(live.LOG_JSON) else 0
    return _load_book(mtime)


def finished_runs():
    df = runs_df()
    return df[df["status"] == "finished"] if not df.empty else df


def zone(n):
    return ("green", "🟢") if n <= 4 else (("yellow", "🟡") if n <= 9 else ("red", "🔴"))


def empty_state():
    st.info("No finished runs yet. Train with `qnegan grid --plan main --seeds 0 1 2`, or import a results "
            "bundle on the **Reports & runs** page.")


def records_frame(recs):
    rows = []
    for r in recs:
        o = r.get("outcome") or {}
        rows.append({"target": pd.Timestamp(r["target_date"]), "as_of": r["as_of"], "source": r["source"],
                     "q01": r["q"]["1"], "q05": r["q"]["5"], "q50": r["q"]["50"], "q95": r["q"]["95"],
                     "q99": r["q"]["99"], "var95": r["var95"], "var99": r["var99"], "es": r["es975"],
                     "p_up": r["p_up"], "actual": o.get("port_ret", np.nan), "verdict": o.get("verdict"),
                     "in_band": o.get("in_band"), "assets_in_band": o.get("assets_in_band")})
    return pd.DataFrame(rows)


# --------------------------------------------------------------------------- forecast charts


def fan_chart(df, h=380, title=None):
    fig = go.Figure()
    x = df["target"]
    fig.add_scatter(x=x, y=df["q99"] * 100, line=dict(width=0), hoverinfo="skip", showlegend=False)
    fig.add_scatter(x=x, y=df["q01"] * 100, fill="tonexty", fillcolor="rgba(91,141,239,.10)", line=dict(width=0),
                    name="98% range", hoverinfo="skip")
    fig.add_scatter(x=x, y=df["q95"] * 100, line=dict(width=0), hoverinfo="skip", showlegend=False)
    fig.add_scatter(x=x, y=df["q05"] * 100, fill="tonexty", fillcolor="rgba(91,141,239,.28)", line=dict(width=0),
                    name="90% range", hoverinfo="skip")
    fig.add_scatter(x=x, y=-df["var99"] * 100, mode="lines", name="VaR 99%", line=dict(color=ROSE, width=1.2, dash="dot"))
    done = df.dropna(subset=["actual"])
    for v, (_icon, label, col) in VERDICT.items():
        d = done[done["verdict"] == v]
        if len(d):
            fig.add_scatter(x=d["target"], y=d["actual"] * 100, mode="markers", name=label,
                            marker=dict(color=col, size=6 if v == "hit" else 10,
                                        symbol="circle" if v == "hit" else "diamond", line=dict(width=0)),
                            customdata=np.stack([d["q05"] * 100, d["q95"] * 100], -1),
                            hovertemplate="%{x|%d %b %Y}<br>actual %{y:+.2f}%<br>range %{customdata[0]:+.2f}% … "
                                          "%{customdata[1]:+.2f}%<extra>" + label + "</extra>")
    nxt = df[df["actual"].isna()]
    if len(nxt):
        r = nxt.iloc[-1]
        fig.add_scatter(x=[r["target"], r["target"]], y=[r["q05"] * 100, r["q95"] * 100], mode="lines+markers",
                        name="next-day forecast", line=dict(color=TEAL, width=4), marker=dict(size=9, color=TEAL))
    fig.update_yaxes(title="daily portfolio return (%)", ticksuffix="%")
    return style(fig, h, title)


def dist_chart(rec, h=300, key=None):
    e, c = np.array(rec["hist"]["edges"]), np.array(rec["hist"]["counts"])
    centers = (e[:-1] + e[1:]) / 2
    colors = [ROSE if x <= -rec["var99"] * 100 else (AMBER if x <= -rec["var95"] * 100 else BLUE) for x in centers]
    fig = go.Figure(go.Bar(x=centers, y=c / c.sum() * 100, width=np.diff(e), marker_color=colors, opacity=.85,
                           hovertemplate="%{x:+.2f}%: %{y:.1f}% of scenarios<extra></extra>", showlegend=False))
    for lbl, val, col in [("VaR 95", rec["var95"], AMBER), ("VaR 99", rec["var99"], ROSE)]:
        fig.add_vline(x=-val * 100, line=dict(color=col, dash="dash", width=1.2),
                      annotation=dict(text=f"{lbl} {-val * 100:.2f}%", font=dict(color=col, size=11)), annotation_position="top left")
    o = rec.get("outcome")
    if o:
        fig.add_vline(x=o["port_ret"] * 100, line=dict(color=TEXT, width=2.5),
                      annotation=dict(text=f"actual {o['port_ret'] * 100:+.2f}%", font=dict(color=TEXT, size=11)),
                      annotation_position="top right")
    fig.update_xaxes(title="portfolio return (%)", ticksuffix="%")
    fig.update_yaxes(title="share of scenarios (%)")
    return style(fig, h, "Scenario distribution" + (" vs actual" if o else ""), legend=False)


def asset_chart(rec, h=300):
    t = list(rec["assets"])
    a = rec["assets"]
    o = rec.get("outcome")
    fig = go.Figure()
    for i, k in enumerate(t):
        fig.add_scatter(x=[a[k]["q05"] * 100, a[k]["q95"] * 100], y=[k, k], mode="lines",
                        line=dict(color="rgba(91,141,239,.55)", width=12), showlegend=i == 0, name="90% range",
                        hovertemplate=f"{k}: {a[k]['q05'] * 100:+.2f}% … {a[k]['q95'] * 100:+.2f}%<extra></extra>")
    fig.add_scatter(x=[a[k]["q50"] * 100 for k in t], y=t, mode="markers", name="median",
                    marker=dict(color=MUTED, size=7, symbol="line-ns", line=dict(width=2, color=MUTED)))
    if o:
        ok = [o["assets"][k]["in_band"] for k in t]
        fig.add_scatter(x=[o["assets"][k]["ret"] * 100 for k in t], y=t, mode="markers", name="actual",
                        marker=dict(color=[GREEN if v else ROSE for v in ok], size=11, symbol="diamond",
                                    line=dict(width=1, color=BG)),
                        hovertemplate="%{y}: actual %{x:+.2f}%<extra></extra>")
    fig.add_vline(x=0, line=dict(color=LINE, width=1))
    fig.update_yaxes(autorange="reversed")
    fig.update_xaxes(title="return (%)", ticksuffix="%")
    return style(fig, h, "Per-ETF 90% range" + (" vs actual" if o else ""))


def forecast_card(rec):
    rg = rec["regime"]
    rows = [("Median return", pct(rec["q"]["50"], True)), ("Chance portfolio is up", f"{rec['p_up'] * 100:.0f}%"),
            ("VaR 95% (max loss, 1 in 20)", pct(rec["var95"])), ("VaR 99% (max loss, 1 in 100)", pct(rec["var99"])),
            ("Expected shortfall 97.5%", pct(rec["es975"])),
            ("20-day vol (annualised)", f"{rg['vol20_ann_pct']:.1f}%"), ("5-day return", f"{rg['ret5_pct']:+.2f}%"),
            ("Avg. correlation", f"{rg.get('avg_corr', float('nan')):.2f}"), ("Drawdown", f"{rg.get('drawdown_pct', 0):.1f}%")]
    body = "".join(f'<div class="row"><span>{a}</span><span>{b}</span></div>' for a, b in rows)
    st.markdown(f'<div class="forecast"><div class="lbl">90% range for {nice_date(rec["target_date"])}</div>'
                f'<div class="big">{pct(rec["q"]["5"], True)} <span style="color:{MUTED};font-weight:400">to</span> '
                f'{pct(rec["q"]["95"], True)}</div><div class="note" style="margin-bottom:8px">made after the '
                f'{rec["as_of"]} close · {rec["n_scenarios"]:,} scenarios</div>{body}</div>', unsafe_allow_html=True)


def day_detail(rec, key):
    o = rec.get("outcome")
    if o:
        icon, label, col = VERDICT[o["verdict"]]
        kpis([("Verdict", f"{icon} {label}", live.VERDICT_TEXT[o["verdict"]][1].split(": ", 1)[-1], col),
              ("Actual return", pct(o["port_ret"], True), f"predicted median {pct(rec['q']['50'], True)}", TEXT),
              ("Predicted 90% range", f"{pct(rec['q']['5'], True)} … {pct(rec['q']['95'], True)}",
               "inside" if o["in_band"] else "outside", GREEN if o["in_band"] else ROSE),
              ("VaR 99%", pct(rec["var99"]), "breached" if o["breach99"] else "held", ROSE if o["breach99"] else GREEN),
              ("ETFs in range", f"{o['assets_in_band']}/{len(o['assets'])}", "own 90% range", BLUE)])
    c1, c2 = st.columns(2)
    with c1:
        show(dist_chart(rec), key=f"d_{key}")
    with c2:
        show(asset_chart(rec), key=f"a_{key}")
    rows = []
    for t, a in rec["assets"].items():
        row = {"ETF": t, "5th pct": a["q05"], "median": a["q50"], "95th pct": a["q95"], "VaR 99%": a["var99"],
               "GARCH σ": a["sigma"]}
        if o:
            row["actual"] = o["assets"][t]["ret"]
            row["inside"] = "✅" if o["assets"][t]["in_band"] else "❌"
        rows.append(row)
    fmt = {k: "{:+.2%}" for k in ["5th pct", "median", "95th pct", "actual"]} | {"VaR 99%": "{:.2%}", "GARCH σ": "{:.2%}"}
    st.dataframe(pd.DataFrame(rows).set_index("ETF").style.format({k: v for k, v in fmt.items() if k in rows[0]}),
                 width="stretch")


# --------------------------------------------------------------------------- pages


def page_overview():
    champ = load_champion(RESULTS)
    b = book()
    recs = b.get("records", [])
    meta = b.get("meta", {})
    s = meta.get("summary", {})
    chips = [("Portfolio", "8 ETFs · equal weight"), ("Model", (champ or {}).get("model", "–")),
             ("Trained through", meta.get("trained_through", "–")), ("Prices through", meta.get("prices_through", "–")),
             ("Version", __version__)]
    hero("Risk Overview", "Next-day market risk for SPY · QQQ · IWM · EFA · EEM · TLT · HYG · GLD",
         "A hybrid quantum-classical GAN trained with classical Nash-seeking dynamics (QNE) generates thousands of next-day scenarios; "
         "from them come the predicted range, VaR and expected shortfall.", chips)
    if not recs:
        st.info("No forecasts yet. Run `qnegan predict --backfill-from 2025-11-03` (or the button on **Forecast Track Record**).")
    else:
        df = records_frame(recs)
        if s.get("scored"):
            kpis([("Right calls", pct(s["right_rate"], d=1), f"{s['scored']} scored days · target ≈95%", GREEN),
                  ("Inside 90% range", pct(s["hit_rate_band"], d=1), "target 90%", BLUE),
                  ("VaR 95 breaches", f"{s['n_breach95']}", f"{pct(s['breach95_rate'], d=1)} · target 5%", AMBER),
                  ("VaR 99 breaches", f"{s['n_breach99']}", f"{pct(s['breach99_rate'], d=1)} · target 1%", ROSE),
                  ("ETF-level coverage", pct(s["asset_band_rate"], d=1), "each ETF in its 90% range", VIOLET),
                  ("Live days", f"{s['live_scored']}", f"+ {s['scored'] - s['live_scored']} backfilled", TEAL)])
        nxt = [r for r in recs if not r.get("outcome")]
        left, right = st.columns([1, 2.1])
        with left:
            section("Next trading day")
            if nxt:
                forecast_card(nxt[-1])
            else:
                st.info("Every forecast is scored; run `qnegan predict` after the next close.")
        with right:
            section("Forecast vs reality · last 60 trading days")
            show(fan_chart(df.tail(61), h=440))
        if nxt:
            c1, c2 = st.columns(2)
            with c1:
                show(dist_chart(nxt[-1]), key="ov_dist")
            with c2:
                show(asset_chart(nxt[-1]), key="ov_asset")

    if not champ:
        return
    t = champ.get("test", {})
    section("Out-of-sample backtest 2020 – 2025 (COVID crash, 2022 rate shock)")
    test = long_table("test")
    fhs = test[(test["run"] == champ["run"]) & (test["model"] == "Filtered Hist Sim")]
    fhs = fhs.iloc[0] if len(fhs) else None
    kp = t.get("kupiec_p_99") or 0
    z, icon = zone(t.get("max_exceptions_250d") or 0)
    kpis([("Exceptions at 99%", pct(t.get("exc_rate_99", 0)),
           "target 1.00%" + (f" · FHS {pct(fhs['exc_rate_99'])}" if fhs is not None else ""), BLUE),
          ("Kupiec p-value", f"{kp:.3f}", "pass (> 0.05)" if kp > 0.05 else "fail", GREEN if kp > 0.05 else ROSE),
          ("Worst 250-day window", f"{icon} {int(t.get('max_exceptions_250d') or 0)}", f"Basel {z} zone", AMBER),
          ("Mean VaR 99%", pct(t.get("mean_var_99", 0)),
           f"{(t.get('mean_var_99', 0) / fhs['mean_var_99'] - 1) * 100:+.0f}% vs FHS" if fhs is not None else "", VIOLET),
          ("FZ0 score", f"{t.get('fz0', 0):.3f}", "lower is better" + (f" · FHS {fhs['fz0']:.3f}" if fhs is not None else ""), TEAL)])
    st.markdown(f'<div class="note">Champion <b>{champ["run"]} · {champ["model"]}</b>. Selection rule: {champ["rule"]}. '
                f'The test period is never used for selection.</div>', unsafe_allow_html=True)
    if not champ["passed_validation_backtest"]:
        st.warning("No GAN passed the validation backtest; the best available model is shown.")
    agg = comparison("test")
    left, right = st.columns([3, 2])
    with left:
        if not agg.empty:
            d = agg.reset_index().sort_values("exc_rate_99")
            fig = px.bar(d, x="exc_rate_99", y="model", orientation="h", error_x="exc_rate_99_ci95",
                         color="is_gan", color_discrete_map={True: TEAL, False: GREY},
                         labels={"exc_rate_99": "exception rate at 99% VaR", "model": ""})
            fig.add_vline(x=0.01, line_dash="dash", line_color=ROSE, annotation_text="1% target")
            fig.update_xaxes(tickformat=".1%")
            show(style(fig, 70 + 32 * len(d), "Test exception rate by model", legend=False))
    with right:
        z = _forecast_file(champ["run_dir"], "test")
        if z is not None and f"{champ['model']}|var0.99" in z.files:
            v, real = z[f"{champ['model']}|var0.99"], z["realized"]
            dates = pd.to_datetime(z["dates"])
            exc = (real > v).astype(int)
            yr = pd.Series(exc, index=dates).groupby(dates.year).agg(["sum", "count"])
            fig = go.Figure()
            fig.add_bar(x=yr.index.astype(str), y=yr["sum"], marker_color=[ROSE if s_ > c * 0.02 else TEAL for s_, c in
                                                                         zip(yr["sum"], yr["count"], strict=True)],
                        name="exceptions", hovertemplate="%{x}: %{y} exceptions<extra></extra>")
            fig.add_scatter(x=yr.index.astype(str), y=yr["count"] * 0.01, mode="lines+markers", name="expected (1%)",
                            line=dict(color=AMBER, dash="dash"))
            show(style(fig, 330, "99% VaR exceptions per year (champion)"))


def disclaimer(extra=None):
    st.caption(DISCLAIMER + ((" " + extra) if extra else ""))


def page_data_method():
    hero("Data and Method", "Real market data, date-based splits, validation-only choices",
         "Every finance result uses daily adjusted closes of eight real ETFs from Yahoo Finance. No synthetic data "
         "is used in any finance experiment; the ring and digits problems appear only as optimizer sanity checks.")
    section("Data")
    st.markdown(
        "- **Assets:** SPY, QQQ, IWM, EFA, EEM, TLT, HYG, GLD, held in equal weights (long-only).\n"
        "- **Training file:** `data/prices.csv`, 2008-01-02 to 2025-10-31, checksum verified at the start of every run.\n"
        "- **Forward file:** `data/prices_live.csv`, extended by the daily job; used only for post-cutoff forecasts.\n"
        "- **Cleaning:** adjusted closes, rows with any missing ticker dropped, log returns, 60-day warm-up dropped.\n"
        "- **Limits:** US-listed ETFs only, one portfolio, one-day horizon, adjusted (not tradable) prices.")
    section("Splits")
    st.dataframe(pd.DataFrame([
        ["Train", "2008-04-01 to 2017-12-29", "GARCH filter, scalers, GAN weights"],
        ["Validation", "2018-01-02 to 2019-12-31", "checkpoint, calibration factor, champion"],
        ["Test", "2020-01-02 to 2025-10-31", "reporting only"],
        ["Forward", "2025-11-03 onward", "daily forecasts (live or backfilled, labelled)"]],
        columns=["split", "dates", "used for"]), hide_index=True, width="stretch")
    st.markdown('<div class="note">The v2 to v3 design changes (volatility filter, sanity gate, per-asset champion '
                'rule) were made after v2 failed on the test period, so the 2020-2025 period is not untouched '
                'evidence for v3. The forward period after 31 Oct 2025 is the cleaner out-of-sample check.</div>',
                unsafe_allow_html=True)
    section("Method")
    st.markdown(
        "- **QNE** means a hybrid quantum generator trained with classical Nash-seeking dynamics "
        "(extragradient with consensus, then a PSRO meta-game). It does not mean equilibria of quantum games.\n"
        "- **Levels:** exceptions, Kupiec, Christoffersen and Basel zones at VaR 99%; FZ0, Z2, calibration and "
        "the champion score at (VaR 97.5%, ES 97.5%).\n"
        "- **Champion:** chosen on validation only (rule version stored in `champion.json`).")
    disclaimer(CALIBRATION_CAVEAT)


def page_predictions():
    b = book()
    recs = b.get("records", [])
    meta = b.get("meta", {})
    s = meta.get("summary", {})
    hero("Forecast Track Record", "Forecasts scored every trading day, live and backfilled shown separately",
         "After each US close the champion model forecasts the next session; the next run scores it against what "
         "actually happened. Backfilled days replay Nov 2025 onward exactly as the live job would have (each day "
         "only sees prices up to the day before); the model had never seen any of that data.",
         [("Updated", (meta.get("updated_at") or "–").replace("T", " ")[:16] + " UTC"),
          ("Prices through", meta.get("prices_through", "–")), ("Forecasts", f"{len(recs)}")])
    c = st.columns([1, 1, 1, 3])
    if c[0].button("Run today's prediction", type="primary", width="stretch"):
        with st.status("Fetching prices, scoring and forecasting…", expanded=True) as stt:
            try:
                live.run(RESULTS, log=lambda m: st.write(m))
                stt.update(label="Done", state="complete")
            except Exception as e:  # network or missing champion
                stt.update(label=f"Failed: {e}", state="error")
        st.rerun()
    if os.path.exists(live.LOG_MD):
        c[1].download_button("PREDICTIONS.md", open(live.LOG_MD, encoding="utf-8").read(), "PREDICTIONS.md",
                             width="stretch")
    if os.path.exists(live.LOG_JSON):
        c[2].download_button("forecast_log.json", open(live.LOG_JSON, encoding="utf-8").read(), "forecast_log.json",
                             width="stretch")
    if not recs:
        return st.info("No forecasts yet. Click **Run today's prediction**, or run "
                       "`qnegan predict --backfill-from 2025-11-03` once to build the history.")
    df = records_frame(recs)
    nxt = [r for r in recs if not r.get("outcome")]
    if nxt:
        r = nxt[-1]
        with st.expander(f"🔮  Next forecast · {nice_date(r['target_date'])} · 90% range "
                         f"{pct(r['q']['5'], True)} to {pct(r['q']['95'], True)} · VaR99 {pct(r['var99'])}", expanded=True):
            left, right = st.columns([1, 2.2])
            with left:
                forecast_card(r)
            with right:
                show(dist_chart(r), key="nx_d")
                show(asset_chart(r), key="nx_a")

    by_mode = s.get("by_mode") or live.summary(recs).get("by_mode", {})
    if by_mode:
        section("Live and backfilled forecasts")
        rows = []
        for mode in ("live", "backfill"):
            m = by_mode.get(mode) or {}
            if m.get("scored"):
                rows.append({"mode": mode, "days scored": m["scored"],
                             "first / last day": f"{m['first_target']} / {m['last_target']}",
                             "inside 90% range": pct(m["hit_rate_band"], d=1),
                             "VaR 95 breaches": m["n_breach95"], "VaR 99 breaches": m["n_breach99"],
                             "Kupiec p (99%)": round(m["kupiec_p_99"], 3)})
        st.dataframe(pd.DataFrame(rows), hide_index=True, width="stretch")
        disclaimer("Backfilled days were computed after the fact from prices up to each previous close; only live "
                   "days were issued in real time.")
    if s.get("scored"):
        section("Scorecard (all scored days)")
        kpis([("Right calls", pct(s["right_rate"], d=1), "inside range or up-side miss", GREEN),
              ("Inside 90% range", pct(s["hit_rate_band"], d=1), "target 90%", BLUE),
              ("VaR 95 breaches", f"{s['n_breach95']} ({pct(s['breach95_rate'], d=1)})",
               f"target 5% · Kupiec p {s['kupiec_p_95']:.3f}", AMBER),
              ("VaR 99 breaches", f"{s['n_breach99']} ({pct(s['breach99_rate'], d=1)})",
               f"target 1% · Kupiec p {s['kupiec_p_99']:.3f}", ROSE),
              ("Direction (up/down)", pct(s["direction_rate"], d=1), "≈50%: not a direction model", GREY)])
        if s["breach95_rate"] < 0.03:
            st.markdown(f'<div class="note">Reading the scorecard: VaR 95 broke on {pct(s["breach95_rate"], d=1)} of '
                        f'days against a 5% target, so the model is <b>conservative</b> on this period: it rarely '
                        f'under-states risk, but its loss limits are wider than they need to be.</div>',
                        unsafe_allow_html=True)

    section("Forecast vs reality")
    show(fan_chart(df, h=440), key="fan_all")
    done = df.dropna(subset=["actual"])
    if len(done):
        c1, c2, c3 = st.columns([2, 1.2, 1.6])
        with c1:
            roll = done.set_index("target")["in_band"].astype(float).rolling(40, min_periods=10).mean() * 100
            fig = go.Figure(go.Scatter(x=roll.index, y=roll, mode="lines", line=dict(color=TEAL, width=2),
                                       fill="tozeroy", fillcolor="rgba(45,212,191,.08)", name="hit rate"))
            fig.add_hline(y=90, line=dict(color=AMBER, dash="dash"), annotation_text="90% target")
            fig.update_yaxes(range=[60, 101], ticksuffix="%")
            show(style(fig, 300, "Rolling 40-day share inside the 90% range", legend=False))
        with c2:
            vc = done["verdict"].value_counts()
            fig = go.Figure(go.Pie(labels=[VERDICT[v][1] for v in vc.index], values=vc.values, hole=.62,
                                   marker=dict(colors=[VERDICT[v][2] for v in vc.index], line=dict(color=BG, width=2)),
                                   textinfo="value", sort=False))
            fig.add_annotation(text=f"<b>{len(done)}</b><br>days", showarrow=False, font=dict(size=15, color=TEXT))
            show(style(fig, 300, "Verdicts"))
        with c3:
            cov = {t: np.mean([r["outcome"]["assets"][t]["in_band"] for r in recs if r.get("outcome")])
                   for t in meta.get("tickers", [])}
            fig = go.Figure(go.Bar(x=list(cov), y=[v * 100 for v in cov.values()],
                                   marker_color=[GREEN if v >= .85 else AMBER for v in cov.values()],
                                   hovertemplate="%{x}: %{y:.1f}%<extra></extra>"))
            fig.add_hline(y=90, line=dict(color=AMBER, dash="dash"))
            fig.update_yaxes(range=[50, 100], ticksuffix="%")
            show(style(fig, 300, "Per-ETF coverage of its 90% range", legend=False))

    section("Daily log · click a day to expand")
    f = st.columns([2, 1, 1])
    picks = f[0].multiselect("Verdict", list(VERDICT), default=list(VERDICT),
                             format_func=lambda v: f"{VERDICT[v][0]} {VERDICT[v][1]}")
    src = f[1].selectbox("Source", ["all", "live", "backfill"])
    per = f[2].selectbox("Per page", [10, 20, 40], index=0)
    items = [r for r in reversed(recs) if r.get("outcome") and r["outcome"]["verdict"] in picks
             and (src == "all" or r["source"] == src)]
    if not items:
        return st.info("No days match these filters.")
    pages = (len(items) - 1) // per + 1
    page = st.number_input(f"Page (of {pages})", 1, pages, 1) if pages > 1 else 1
    for r in items[(page - 1) * per: page * per]:
        o = r["outcome"]
        icon, label, _ = VERDICT[o["verdict"]]
        tag = "" if r["source"] == "live" else "  ·  backfill"
        with st.expander(f"{icon}  {nice_date(r['target_date'])}  ·  actual {pct(o['port_ret'], True)}  ·  "
                         f"range {pct(r['q']['5'], True)} to {pct(r['q']['95'], True)}  ·  "
                         f"{o['assets_in_band']}/8 ETFs in range{tag}"):
            day_detail(r, r["as_of"])


def page_compare():
    hero("Backtest Results", "GAN models against industry baselines on 2020–2025",
         "Mean ± 95% confidence interval across seeds, sorted by FZ0 at (VaR 97.5%, ES 97.5%); exceptions at "
         "VaR 99%. dm_p_vs_fhs is the Diebold–Mariano p-value against filtered historical simulation.")
    summ = os.path.join(RESULTS, "summary")
    for name, title in (("optimizers", "Optimizer comparison on market data"),
                        ("controls", "Matched quantum and classical controls"),
                        ("validation", "Single and stress-inclusive validation"),
                        ("psro_payoff", "PSRO payoff: GAN value and FZ0")):
        path = os.path.join(summ, f"{name}.csv")
        if os.path.exists(path):
            section(title)
            st.dataframe(pd.read_csv(path), hide_index=True, width="stretch")
    disclaimer(CALIBRATION_CAVEAT)
    split = st.radio("Period", ["test", "val"], horizontal=True,
                     format_func=lambda s: "Test 2020–2025" if s == "test" else "Validation 2018–2019")
    agg = comparison(split)
    if agg.empty:
        return empty_state()
    from qnegan.grid import format_table
    only_gan = st.toggle("GAN models only", False)
    a = agg[agg["is_gan"]] if only_gan else agg
    st.dataframe(format_table(a), width="stretch")
    metric = st.selectbox("Chart metric", ["fz0", "exc_rate_99", "mean_var_99", "es_z2", "max_exceptions_250d",
                                           "pinball_99", "corr_err", "kurtosis_abs_err"])
    d = a.reset_index().dropna(subset=[metric]).sort_values(metric)
    err = f"{metric}_ci95" if f"{metric}_ci95" in d else None
    fig = px.bar(d, x=metric, y="model", orientation="h", error_x=err, color="is_gan",
                 color_discrete_map={True: TEAL, False: GREY}, labels={"model": ""})
    show(style(fig, 70 + 32 * len(d), metric, legend=False))
    with st.expander("Every run and model (raw)"):
        st.dataframe(long_table(split), width="stretch")


def _forecast_file(run_dir, split):
    path = os.path.join(run_dir, f"forecasts_{split}.npz")
    return np.load(path, allow_pickle=False) if os.path.exists(path) else None


def page_backtest():
    hero("VaR Backtest Paths", "Daily VaR forecasts against realised losses",
         "Each point is one out-of-sample day. Crosses mark exceptions: days the loss beat the VaR.")
    runs = finished_runs()
    if runs.empty:
        return empty_state()
    champ = load_champion(RESULTS) or {}
    names = runs["run"].tolist()
    c = st.columns(4)
    run = c[0].selectbox("Run", names, index=names.index(champ["run"]) if champ.get("run") in names else 0)
    split = c[1].selectbox("Period", ["test", "val"])
    z = _forecast_file(os.path.join(RESULTS, run), split)
    if z is None:
        return st.warning("This run has no saved forecasts.")
    models = sorted({k.split("|")[0] for k in z.files if "|" in k})
    default = [m for m in [champ.get("model"), "Filtered Hist Sim"] if m in models] or models[:1]
    chosen = c[2].multiselect("Models", models, default=default)
    levels = sorted({float(k.split("|var")[1]) for k in z.files if "|var" in k})
    alpha = c[3].selectbox("VaR level", levels, index=levels.index(0.99) if 0.99 in levels else 0)
    dates, realized = pd.to_datetime(z["dates"]), z["realized"]
    fig = go.Figure()
    fig.add_scatter(x=dates, y=realized * 100, mode="lines", name="realised loss", line=dict(color=GREY, width=0.8))
    palette = [TEAL, AMBER, ROSE, BLUE, VIOLET]
    stats_rows, rolling = [], go.Figure()
    for m, col in zip(chosen, palette, strict=False):
        key = f"{m}|var{alpha}"
        if key not in z.files:
            continue
        v = z[key]
        exc = realized > v
        fig.add_scatter(x=dates, y=v * 100, mode="lines", name=f"{m} VaR", line=dict(color=col, width=1.4))
        fig.add_scatter(x=dates[exc], y=realized[exc] * 100, mode="markers", name=f"{m} exceptions",
                        marker=dict(color=col, size=7, symbol="x"))
        if len(exc) >= 250:
            counts = np.convolve(exc.astype(int), np.ones(250, int), mode="valid")
            rolling.add_scatter(x=dates[249:], y=counts, mode="lines", name=m, line=dict(color=col))
        stats_rows.append({"model": m, "exceptions": int(exc.sum()), "rate": exc.mean(),
                           "expected": 1 - alpha, "mean VaR": v.mean()})
    fig.update_yaxes(title="daily loss (%)", ticksuffix="%")
    show(style(fig, 460))
    if stats_rows:
        st.dataframe(pd.DataFrame(stats_rows).set_index("model").style.format(
            {"rate": "{:.2%}", "expected": "{:.2%}", "mean VaR": "{:.4f}"}), width="stretch")
    if alpha == 0.99 and rolling.data:
        for lo, hi, colr in [(-0.5, 4.5, "rgba(34,197,94,.10)"), (4.5, 9.5, "rgba(245,165,36,.10)"),
                             (9.5, 30, "rgba(244,63,94,.10)")]:
            rolling.add_hrect(y0=lo, y1=hi, fillcolor=colr, line_width=0)
        show(style(rolling, 300, "Basel traffic light: 99% exceptions in the trailing 250 days"))
    t = pd.read_csv(os.path.join(RESULTS, run, f"backtest_{split}.csv"), index_col=0)
    with st.expander("Full backtest table for this run"):
        st.dataframe(t, width="stretch")


def page_stress():
    hero("Stress Lab", "Generated scenarios under a chosen market regime",
         "Pick a historical regime or set one by hand, change the weights, and the model regenerates the next-day "
         "distribution instantly. No refitting.")
    runs = runs_df()
    runs = runs[runs["has_model"]] if not runs.empty else runs
    if runs.empty:
        return empty_state()
    champ = load_champion(RESULTS) or {}
    names = runs["run"].tolist()
    c = st.columns([2, 2, 1])
    run = c[0].selectbox("Run", names, index=names.index(champ["run"]) if champ.get("run") in names else len(names) - 1)
    s = services().get(os.path.join(RESULTS, run))
    model = c[1].selectbox("Model", s.models, index=s.models.index(s.default_model))
    n = c[2].select_slider("Scenarios", [2000, 5000, 10000, 20000, 50000], value=10000)

    mode = st.radio("Market regime", ["Preset", "Custom"], horizontal=True)
    preset = None
    if mode == "Preset":
        preset = st.selectbox("Preset", list(s.presets))
        raw = s.presets[preset]["cond"]
        st.caption(" · ".join(f"{k}: {v:.2f}" for k, v in s.human_condition(raw).items()))
    else:
        base = s.human_condition(s.cond_next)
        cc = st.columns(5)
        v5 = cc[0].slider("5-day vol (ann. %)", 3.0, 150.0, float(round(base["vol5_ann_pct"], 1)))
        v20 = cc[1].slider("20-day vol (ann. %)", 3.0, 120.0, float(round(base["vol20_ann_pct"], 1)))
        r5 = cc[2].slider("5-day return (%)", -25.0, 15.0, float(round(base["ret5_pct"], 1)))
        corr = cc[3].slider("avg. correlation", -0.2, 1.0, float(round(base.get("avg_corr", 0.3), 2)))
        dd = cc[4].slider("drawdown (%)", -50.0, 0.0, float(round(base.get("drawdown_pct", 0.0), 1)))
        raw = s.raw_condition(v5, v20, r5, corr, dd)

    with st.expander("Portfolio weights", expanded=False):
        w_df = st.data_editor(pd.DataFrame({"ticker": s.tickers, "weight": [round(1 / len(s.tickers), 4)] * len(s.tickers)}),
                              hide_index=True, disabled=["ticker"], key=f"w_{run}", width="stretch")
    w = w_df["weight"].astype(float).values
    if not np.isfinite(w).all() or np.abs(w).sum() == 0:
        return st.error("Weights must be numbers and not all zero.")

    report, scen, losses = s.risk_report(raw, w, n, model, preset=preset)
    kpis([("VaR 95%", pct(report["VaR_95"]), "1-in-20 day loss", AMBER),
          ("VaR 99%", pct(report["VaR_99"]), "1-in-100 day loss", ROSE),
          ("ES 97.5%", pct(report["ES_97.5"]), "average loss in the tail", VIOLET),
          ("Calibration", f"×{report['calibration_factor']:.2f}", "validation-fitted scale", TEAL),
          ("Exposure", f"{np.abs(w).sum():.2f}", f"gross · net {w.sum():.2f}", BLUE)])
    left, right = st.columns(2)
    with left:
        k = report["calibration_factor"]
        fig = px.histogram(x=losses * k * 100, nbins=120, labels={"x": "portfolio loss (%)"})
        fig.update_traces(marker_color=BLUE, opacity=.85)
        for lbl, val, col in [("VaR 99%", report["VaR_99"], AMBER), ("ES 97.5%", report["ES_97.5"], ROSE)]:
            fig.add_vline(x=val * 100, line_color=col, line_dash="dash", annotation_text=lbl)
        show(style(fig, 380, "Next-day portfolio loss distribution", legend=False))
    with right:
        corr_m = np.corrcoef(scen.T)
        fig = px.imshow(corr_m, x=s.tickers, y=s.tickers, zmin=-1, zmax=1, color_continuous_scale="RdBu_r",
                        text_auto=".2f")
        show(style(fig, 380, "Scenario correlation", legend=False))
    av = pd.Series(report["asset_VaR_99"]).rename("VaR 99%")
    fig = px.bar(av * 100, labels={"index": "", "value": "stand-alone VaR 99% (%)"})
    fig.update_traces(marker_color=AMBER)
    show(style(fig, 300, "Stand-alone 99% VaR per asset", legend=False))


def page_nash():
    hero("Equilibrium Diagnostics", "Distance from equilibrium during training and in the PSRO meta-game",
         "Validation score, duality gap and game-gradient norm during training, then the PSRO meta-game. Both "
         "the duality gap and NashConv use approximate best responses, so they are lower bounds.")
    runs = finished_runs()
    if runs.empty:
        return empty_state()
    run = st.selectbox("Run", runs["run"].tolist())
    rd = os.path.join(RESULTS, run)
    recs = [json.loads(line) for line in open(os.path.join(rd, "metrics.jsonl"))]
    tr = pd.DataFrame([r for r in recs if r.get("step") is not None and any(k.startswith("train/") for k in r)])
    cols = st.columns(3)
    for col, key, title, log_y in [(cols[0], "train/val_fz0", "Validation FZ0 (selection score)", False),
                                   (cols[1], "train/duality_gap", "Duality gap", False),
                                   (cols[2], "train/grad_norm2", "Game-gradient norm ‖ξ‖²", True)]:
        if key in tr:
            d = tr.dropna(subset=[key])
            fig = px.line(d, x="step", y=key, markers=len(d) < 40, log_y=log_y)
            fig.update_traces(line_color=TEAL)
            fig.update_yaxes(title="")
            with col:
                show(style(fig, 280, title, legend=False))
    man = json.load(open(os.path.join(rd, "manifest.json")))
    st.caption(f"Selected checkpoint: step {man.get('selected_step')} · best validation FZ0 "
               f"{man.get('best_val_fz0', float('nan')):.4f}")
    path, mpath = os.path.join(rd, "psro.json"), os.path.join(rd, "psro_payoff.npy")
    if not os.path.exists(path):
        return st.info("This run did not use PSRO.")
    info, M = json.load(open(path)), np.load(mpath)
    left, right = st.columns([3, 2])
    fig = px.imshow(M, color_continuous_scale="Viridis", labels=dict(x="discriminator j", y="generator i"), text_auto=".2f")
    with left:
        show(style(fig, 440, "Meta-game payoff V(Gᵢ, Dⱼ) on validation data", legend=False))
    sig = pd.DataFrame({"generator": range(len(info["sigma_G"])), "σ_G": info["sigma_G"]})
    fig = px.bar(sig, x="generator", y="σ_G")
    fig.update_traces(marker_color=TEAL)
    with right:
        show(style(fig, 210, "Equilibrium mixture weights", legend=False))
        h = pd.DataFrame(info.get("history", []))
        if not h.empty:
            fig = px.line(h, x="iteration", y="exploitability", markers=True)
            fig.update_traces(line_color=AMBER)
            show(style(fig, 210, "Exploitability (NashConv)", legend=False))
    st.caption(f"Game value {info['value']:.4f} · best responses rejected by the sanity gate: "
               f"{info.get('rejected_best_responses', 0)}")


def page_reports():
    hero("Reports and Runs", "Registry, bundles and the generated report", f"Results folder: {os.path.relpath(RESULTS, ROOT)}")
    from qnegan.bundle import BundleError, export_results, import_results
    from qnegan.grid import collect
    c = st.columns(3)
    if c[0].button("Rebuild tables, champion and report", type="primary"):
        with st.spinner("Rebuilding…"):
            collect(RESULTS, log=lambda m: None)
        st.cache_data.clear()
        st.success("Rebuilt.")
    up = c[1].file_uploader("Import a results bundle (.zip from the notebook or `qnegan export`)", type="zip")
    if up is not None and c[1].button("Import bundle"):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "bundle.zip")
            with open(path, "wb") as f:
                f.write(up.getvalue())
            try:
                imported, skipped = import_results(path, RESULTS, log=lambda m: None)
                st.cache_data.clear()
                st.success(f"Imported {len(imported)} run(s); {len(skipped)} already present.")
            except BundleError as e:
                st.error(f"Bundle rejected: {e}")
    if c[2].button("Prepare export bundle"):
        with tempfile.TemporaryDirectory() as tmp:
            try:
                path, nruns = export_results(os.path.join(tmp, "qnegan_results.zip"), RESULTS)
                c[2].download_button(f"Download ({nruns} runs)", open(path, "rb").read(), "qnegan_results.zip")
            except BundleError as e:
                c[2].error(str(e))
    df = runs_df()
    if not df.empty:
        section("Run registry")
        st.dataframe(df[["run", "status", "source", "generator", "method", "gamma", "psro", "filter", "seed",
                         "seconds", "error"]], width="stretch", hide_index=True)
    rep = os.path.join(RESULTS, "report", "index.html")
    if os.path.exists(rep):
        section("Report")
        html_doc = open(rep, encoding="utf-8").read()
        st.download_button("Download report (HTML)", html_doc, "qnegan_report.html", "text/html")
        md = os.path.join(RESULTS, "report", "report.md")
        if os.path.exists(md):
            st.download_button("Download report (Markdown)", open(md, encoding="utf-8").read(), "qnegan_report.md")
        st.components.v1.html(html_doc, height=1400, scrolling=True)
    else:
        st.info("No report yet. Click **Rebuild tables, champion and report** after runs finish.")


_PAGE_FUNCS = [(page_overview, ":material/dashboard:", None), (page_data_method, ":material/dataset:", "data"),
               (page_predictions, ":material/event_upcoming:", "forecasts"),
               (page_compare, ":material/leaderboard:", "results"), (page_backtest, ":material/show_chart:", "backtest"),
               (page_stress, ":material/science:", "stress"), (page_nash, ":material/hub:", "equilibrium"),
               (page_reports, ":material/description:", "reports")]
pages = [st.Page(f, title=t, icon=i, url_path=u, default=u is None) if u else st.Page(f, title=t, icon=i, default=True)
         for (f, i, u), t in zip(_PAGE_FUNCS, PAGE_TITLES, strict=True)]
st.navigation(pages, position="top").run()
