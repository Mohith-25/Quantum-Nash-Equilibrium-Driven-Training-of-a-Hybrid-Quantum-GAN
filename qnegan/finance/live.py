"""Live next-day forecasts and their daily scorecard.

Every run (`qnegan predict`, meant to be scheduled once a day after the US close):

1. downloads the latest closing prices for the 8 ETFs (Yahoo Finance) into data/prices_live.csv,
   keeping only sessions that have finished (a still-trading day is dropped);
2. scores every open forecast whose day has now closed: did the portfolio land inside the
   predicted 90% range, and did it lose more than the 95% / 99% VaR?
3. makes the forecast for the NEXT trading day with the champion model, using the same
   leakage-free features as training (conditions and GARCH volatility use data up to the
   previous close only);
4. rewrites predictions/forecast_log.json, predictions/PREDICTIONS.md and one chart per day
   in predictions/charts/.

The model was trained on data up to 2017 and selected on 2018-2019, and its price file ends on
2025-10-31. Days after that are genuinely unseen. `--backfill-from` replays those days exactly as
the live job would have run them (each one only sees prices up to the day before) and marks them
"backfill", so the scorecard has a track record from day one. New days are marked "live".

Provenance (v4): every record carries `issued_at` (UTC time the forecast was computed) and
`mode` ("live" or "backfill"). A live record must be issued before its target session closes.
Modes are immutable: `check_provenance` refuses to write a log in which a record that was
stored as backfill has become live, and the scorecard reports live and backfilled days
separately. Before forecasting, the job checks that data/prices.csv still has the checksum the
champion was trained on.
"""
import datetime as dt
import hashlib
import json
import os
import time

import numpy as np
import pandas as pd

from qnegan.config import ROOT
from qnegan.finance import risk
from qnegan.finance.data import COND_NAMES, file_sha256, rolling_avg_corr
from qnegan.finance.service import ScenarioService
from qnegan.finance.volatility import VolFilter

PRED_DIR = os.path.join(ROOT, "predictions")
LOG_JSON = os.path.join(PRED_DIR, "forecast_log.json")
LOG_MD = os.path.join(PRED_DIR, "PREDICTIONS.md")
CHART_DIR = os.path.join(PRED_DIR, "charts")
LIVE_PRICES = os.path.join(ROOT, "data", "prices_live.csv")
TRAIN_PRICES = os.path.join(ROOT, "data", "prices.csv")
MODES = ("live", "backfill")


class ProvenanceError(RuntimeError):
    pass
QUANTILES = [0.01, 0.05, 0.25, 0.5, 0.75, 0.95, 0.99]

# NYSE full-day closures (used only to label the expected target date; scoring uses real data)
NYSE_HOLIDAYS = {
    "2025-11-27", "2025-12-25",
    "2026-01-01", "2026-01-19", "2026-02-16", "2026-04-03", "2026-05-25", "2026-06-19", "2026-07-03",
    "2026-09-07", "2026-11-26", "2026-12-25",
    "2027-01-01", "2027-01-18", "2027-02-15", "2027-03-26", "2027-05-31", "2027-06-18", "2027-07-05",
    "2027-09-06", "2027-11-25", "2027-12-24",
}


def next_trading_day(day):
    d = pd.Timestamp(day) + pd.Timedelta(days=1)
    while d.weekday() >= 5 or str(d.date()) in NYSE_HOLIDAYS:
        d += pd.Timedelta(days=1)
    return str(d.date())


def _ny_now():
    return pd.Timestamp.now(tz="America/New_York")


def fetch_prices(tickers, start, log=print):
    """Daily adjusted closes for finished sessions. Falls back to the cached file if Yahoo fails."""
    df = None
    for attempt in range(1, 4):
        try:
            import yfinance as yf
            raw = yf.download(tickers, start=start, auto_adjust=True, progress=False)["Close"]
            raw = raw[tickers].dropna(how="any")
            if not raw.empty:
                raw.index = pd.to_datetime(raw.index).tz_localize(None).normalize()
                df = raw
                break
            log(f"download attempt {attempt}: empty response")
        except Exception as e:  # network, rate limit
            log(f"download attempt {attempt} failed ({type(e).__name__}: {e})")
        time.sleep(5 * attempt)
    if df is None:
        log("download failed after 3 attempts; using cached prices")
    if df is None:
        if not os.path.exists(LIVE_PRICES):
            raise RuntimeError("no price data: Yahoo download failed and data/prices_live.csv does not exist")
        df = pd.read_csv(LIVE_PRICES, index_col=0, parse_dates=True)[tickers]
    now = _ny_now()
    today = pd.Timestamp(now.date())
    if (now.hour, now.minute) < (16, 30):            # today's bar is still moving: drop it
        df = df[df.index < today]
    df = df[df.index <= today]
    os.makedirs(os.path.dirname(LIVE_PRICES), exist_ok=True)
    out = df.copy()
    out.index = out.index.date
    out.index.name = "Date"
    out.to_csv(LIVE_PRICES)
    return df


def build_state(prices, ckpt):
    """Returns (rets, conds, sigma): conds/sigma row t = the inputs for forecasting day t
    (info <= t-1); both have one extra final row labelled 'next' for the day after the data."""
    d = ckpt["cfg"]["data"]
    rets = np.log(prices).diff().dropna()
    mkt = rets.mean(axis=1)
    vw, cw = d.get("vol_window", 20), d.get("corr_window", 60)
    cum = mkt.cumsum()
    now = pd.DataFrame({
        "log_vol_5d": np.log(mkt.rolling(5).std() + 1e-8),
        "log_vol_vw": np.log(mkt.rolling(vw).std() + 1e-8),
        "ret_5d": mkt.rolling(5).sum(),
        "avg_corr": rolling_avg_corr(rets.values, cw),
        "drawdown": cum - cum.rolling(cw).max(),
    }, index=rets.index)[COND_NAMES]
    vf = VolFilter.from_dict(ckpt["vol_filter"])
    sig = vf.sigma(rets.values)                                   # (T+1, d)
    idx = list(rets.index) + ["next"]
    conds = pd.DataFrame(np.vstack([np.full(len(COND_NAMES), np.nan), now.values]), index=idx, columns=COND_NAMES)
    sigma = pd.DataFrame(sig, index=idx, columns=rets.columns)
    return rets, conds, sigma


def _seed(as_of):
    return int(hashlib.sha256(str(as_of).encode()).hexdigest()[:8], 16)


def make_forecast(svc, model, cond, sigma, as_of, target, source, n=4000):
    if source not in MODES:
        raise ValueError(f"mode must be one of {MODES}")
    _, base, k = svc._resolve(model)
    w = np.asarray(svc.ckpt["weights"], float)
    scen = svc.scenarios(cond, n, model, seed=_seed(as_of), sigma=sigma)          # (n, d) log returns
    asset_simple = np.expm1(scen) * k                                           # calibration scales the spread
    port = asset_simple @ w                                                     # simple portfolio return
    losses = -port
    counts, edges = np.histogram(port * 100, bins=50)
    hum = svc.human_condition(cond)
    issued = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    return {
        "target_date": target, "as_of": str(as_of), "source": source, "mode": source, "issued_at": issued,
        "made_at": issued, "run": getattr(svc, "run_name", None),
        "levels": {"var": [0.95, 0.99], "es": 0.975},
        "model": model, "calibration": float(k), "n_scenarios": n,
        "regime": {k2: round(v, 4) for k2, v in hum.items()},
        "var95": float(np.quantile(losses, 0.95)), "var99": float(np.quantile(losses, 0.99)),
        "es975": float(risk.var_es_from_scenarios(losses[None], 0.975)[1][0]),
        "p_up": float((port > 0).mean()),
        "q": {f"{int(q * 100)}": float(np.quantile(port, q)) for q in QUANTILES},
        "hist": {"edges": [round(e, 4) for e in edges.tolist()], "counts": counts.tolist()},
        "assets": {t: {"q05": float(np.quantile(asset_simple[:, i], 0.05)),
                       "q50": float(np.quantile(asset_simple[:, i], 0.5)),
                       "q95": float(np.quantile(asset_simple[:, i], 0.95)),
                       "var99": float(np.quantile(-asset_simple[:, i], 0.99)),
                       "sigma": float(sigma[i])}
                   for i, t in enumerate(svc.tickers)},
        "outcome": None,
    }


def score(rec, date, simple_rets, weights):
    """Attach what really happened on `date` (simple returns per asset)."""
    port = float(simple_rets @ weights)
    loss = -port
    lo, hi = rec["q"]["5"], rec["q"]["95"]
    assets = {t: {"ret": float(r), "in_band": bool(rec["assets"][t]["q05"] <= r <= rec["assets"][t]["q95"])}
              for t, r in zip(rec["assets"], simple_rets, strict=True)}
    if loss > rec["var99"]:
        verdict = "breach99"
    elif loss > rec["var95"]:
        verdict = "breach95"
    elif port > hi:
        verdict = "above"
    else:
        verdict = "hit"
    rec["target_date"] = str(date)
    rec["outcome"] = {
        "port_ret": port, "port_loss": loss, "in_band": bool(lo <= port <= hi),
        "breach95": bool(loss > rec["var95"]), "breach99": bool(loss > rec["var99"]),
        "direction_hit": bool((port > 0) == (rec["p_up"] > 0.5)),
        "assets_in_band": int(sum(a["in_band"] for a in assets.values())),
        "assets": assets, "verdict": verdict,
        "scored_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
    }
    return rec


VERDICT_TEXT = {
    "hit": ("✅", "Right: inside the predicted 90% range, no VaR breach"),
    "above": ("🔼", "Wrong side up: gained more than the 95th percentile (no loss risk)"),
    "breach95": ("⚠️", "Wrong: loss exceeded the 95% VaR"),
    "breach99": ("❌", "Wrong: loss exceeded the 99% VaR"),
}


def migrate(rec):
    """v3 records -> v4 fields (mode from source, issued_at from made_at). Never changes a mode."""
    rec.setdefault("mode", rec.get("source"))
    rec.setdefault("issued_at", rec.get("made_at"))
    if rec["mode"] not in MODES:
        raise ProvenanceError(f"record {rec.get('as_of')} has unknown mode {rec['mode']!r}")
    return rec


def check_provenance(old_records, new_records):
    """Refuse a log in which a backfilled record became live, or a live record was issued after its
    target session closed (16:00 New York). Returns the number of records checked."""
    before = {r["as_of"]: r.get("mode", r.get("source")) for r in old_records}
    for r in new_records:
        if before.get(r["as_of"]) == "backfill" and r["mode"] != "backfill":
            raise ProvenanceError(f"record {r['as_of']} was backfilled and cannot be relabelled {r['mode']!r}")
        if r["mode"] != r.get("source", r["mode"]):
            raise ProvenanceError(f"record {r['as_of']}: mode and source disagree")
        if r["mode"] == "live" and r.get("issued_at") and r.get("target_date"):
            close = pd.Timestamp(f"{r['target_date']} 16:00", tz="America/New_York")
            if pd.Timestamp(r["issued_at"]) >= close:
                raise ProvenanceError(f"record {r['as_of']} is marked live but was issued after its target close")
    return len(new_records)


def load_log():
    if os.path.exists(LOG_JSON):
        with open(LOG_JSON, encoding="utf-8") as f:
            book = json.load(f)
        book["records"] = [migrate(r) for r in book["records"]]
        return book
    return {"meta": {}, "records": []}


def verify_training_prices(ckpt, log=print):
    """The champion's training price file must be unchanged (checksum stored in model.pt)."""
    want = ckpt.get("data_sha256")
    if not want or not os.path.exists(TRAIN_PRICES):
        log("warning: cannot verify data/prices.csv (no stored checksum or file missing)")
        return None
    got = file_sha256(TRAIN_PRICES)
    if got != want:
        raise ProvenanceError(f"data/prices.csv checksum {got[:12]}... differs from the champion's {want[:12]}...")
    return got


def _stats(done):
    if not done:
        return {"scored": 0}
    o = [r["outcome"] for r in done]
    return {
        "scored": len(done),
        "first_target": min(r["target_date"] for r in done), "last_target": max(r["target_date"] for r in done),
        "hit_rate_band": float(np.mean([x["in_band"] for x in o])),
        "n_breach95": int(sum(x["breach95"] for x in o)), "n_breach99": int(sum(x["breach99"] for x in o)),
        "breach95_rate": float(np.mean([x["breach95"] for x in o])),
        "breach99_rate": float(np.mean([x["breach99"] for x in o])),
        "asset_band_rate": float(np.mean([x["assets_in_band"] / len(x["assets"]) for x in o])),
        "direction_rate": float(np.mean([x["direction_hit"] for x in o])),
        "kupiec_p_95": float(risk.kupiec_pof(np.array([x["breach95"] for x in o]), 0.95)[1]),
        "kupiec_p_99": float(risk.kupiec_pof(np.array([x["breach99"] for x in o]), 0.99)[1]),
    }


def summary(records):
    done = [r for r in records if r.get("outcome")]
    if not done:
        return {"scored": 0}
    o = [r["outcome"] for r in done]
    live = [r for r in done if r.get("mode", r["source"]) == "live"]
    back = [r for r in done if r.get("mode", r["source"]) == "backfill"]
    return {
        "by_mode": {"live": _stats(live), "backfill": _stats(back), "all": _stats(done)},
        "scored": len(done), "live_scored": len(live), "backfill_scored": len(back),
        "hit_rate_band": float(np.mean([x["in_band"] for x in o])),
        "breach95_rate": float(np.mean([x["breach95"] for x in o])),
        "breach99_rate": float(np.mean([x["breach99"] for x in o])),
        "n_breach95": int(sum(x["breach95"] for x in o)), "n_breach99": int(sum(x["breach99"] for x in o)),
        "direction_rate": float(np.mean([x["direction_hit"] for x in o])),
        "asset_band_rate": float(np.mean([x["assets_in_band"] / len(x["assets"]) for x in o])),
        "right_rate": float(np.mean([x["verdict"] in ("hit", "above") for x in o])),
        "kupiec_p_95": float(risk.kupiec_pof(np.array([x["breach95"] for x in o]), 0.95)[1]),
        "kupiec_p_99": float(risk.kupiec_pof(np.array([x["breach99"] for x in o]), 0.99)[1]),
    }


def run(results_dir, model=None, backfill_from=None, charts=True, log=print):
    from qnegan.registry import load_champion
    champ = load_champion(results_dir)
    if not champ:
        raise RuntimeError(f"no champion in {results_dir}; run `qnegan collect --out {results_dir}` first")
    svc = ScenarioService(champ["run_dir"])
    svc.run_name = champ["run"]
    model = model or champ["model"]
    ck = svc.ckpt
    verify_training_prices(ck, log)
    w = np.asarray(ck["weights"], float)
    prices = fetch_prices(svc.tickers, ck["cfg"]["data"]["start"], log=log)
    rets, conds, sigma = build_state(prices, ck)
    simple = np.expm1(rets)
    last = rets.index[-1]
    log(f"prices through {last.date()} ({len(rets)} days)")

    book = load_log()
    old_records = [dict(r) for r in book["records"]]
    recs = {r["as_of"]: r for r in book["records"]}

    # 1) replay unseen history once (each day only sees data up to the previous close)
    if backfill_from:
        days = [d for d in rets.index if d >= pd.Timestamp(backfill_from)]
        new = 0
        for d in days:
            i = rets.index.get_loc(d)
            as_of = str(rets.index[i - 1].date())
            if as_of in recs:
                continue
            rec = make_forecast(svc, model, conds.loc[d].values, sigma.loc[d].values, as_of, str(d.date()), "backfill")
            recs[as_of] = score(rec, d.date(), simple.loc[d].values, w)
            new += 1
        log(f"backfilled {new} day(s) from {backfill_from}")

    # 2) score open forecasts whose day has now closed
    for as_of, rec in recs.items():
        if rec.get("outcome"):
            continue
        after = rets.index[rets.index > pd.Timestamp(as_of)]
        if len(after):
            d = after[0]
            score(rec, d.date(), simple.loc[d].values, w)
            log(f"scored {as_of} -> {d.date()}: {rec['outcome']['verdict']} "
                f"(return {rec['outcome']['port_ret'] * 100:+.2f}%, VaR99 {rec['var99'] * 100:.2f}%)")

    # 3) forecast the next trading day
    as_of = str(last.date())
    if as_of not in recs:
        target = next_trading_day(last)
        recs[as_of] = make_forecast(svc, model, conds.loc["next"].values, sigma.loc["next"].values, as_of, target, "live")
        r = recs[as_of]
        log(f"forecast for {target}: 90% range {r['q']['5'] * 100:+.2f}% .. {r['q']['95'] * 100:+.2f}%, "
            f"VaR95 {r['var95'] * 100:.2f}%, VaR99 {r['var99'] * 100:.2f}%, ES97.5 {r['es975'] * 100:.2f}%")
    else:
        log(f"forecast for the day after {as_of} already exists; nothing new to predict")

    records = sorted(recs.values(), key=lambda r: r["as_of"])
    check_provenance(old_records, records)
    book = {"meta": {"run": champ["run"], "model": model, "results_dir": os.path.relpath(results_dir, ROOT),
                     "tickers": svc.tickers, "weights": w.tolist(), "trained_through": svc.last_date,
                     "updated_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
                     "prices_through": as_of, "summary": summary(records)},
            "records": records}
    os.makedirs(PRED_DIR, exist_ok=True)
    with open(LOG_JSON, "w", encoding="utf-8") as f:
        json.dump(book, f, indent=1)
    if charts:
        write_charts(records)
    write_markdown(book)
    log(f"wrote {os.path.relpath(LOG_MD, ROOT)} ({len(records)} forecasts)")
    return book


# --------------------------------------------------------------------------- outputs


def _chart_path(rec):
    return os.path.join(CHART_DIR, f"{rec['as_of']}_{'scored' if rec.get('outcome') else 'open'}.png")


def write_charts(records):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    os.makedirs(CHART_DIR, exist_ok=True)
    for rec in records:
        path = _chart_path(rec)
        if os.path.exists(path):
            continue
        stale = os.path.join(CHART_DIR, f"{rec['as_of']}_open.png")
        if rec.get("outcome") and os.path.exists(stale):
            os.remove(stale)
        fig, (a, b) = plt.subplots(1, 2, figsize=(10, 3.2), dpi=80, gridspec_kw={"width_ratios": [1.2, 1]})
        e, c = np.array(rec["hist"]["edges"]), np.array(rec["hist"]["counts"])
        a.bar((e[:-1] + e[1:]) / 2, c, width=np.diff(e), color="#5b8def", alpha=.75)
        a.axvline(-rec["var95"] * 100, color="#d99a1e", ls="--", lw=1.2, label="VaR 95%")
        a.axvline(-rec["var99"] * 100, color="#d4485c", ls="--", lw=1.2, label="VaR 99%")
        if rec.get("outcome"):
            a.axvline(rec["outcome"]["port_ret"] * 100, color="#111", lw=2, label="actual")
        a.set_title(f"Portfolio return forecast for {rec['target_date']}", fontsize=10)
        a.set_xlabel("next-day return (%)", fontsize=8)
        a.legend(fontsize=7, frameon=False)
        a.tick_params(labelsize=7)
        t = list(rec["assets"])
        y = np.arange(len(t))
        lo = [rec["assets"][k]["q05"] * 100 for k in t]
        hi = [rec["assets"][k]["q95"] * 100 for k in t]
        b.hlines(y, lo, hi, color="#5b8def", lw=6, alpha=.45, label="90% range")
        if rec.get("outcome"):
            act = [rec["outcome"]["assets"][k]["ret"] * 100 for k in t]
            col = ["#2a9d6a" if rec["outcome"]["assets"][k]["in_band"] else "#d4485c" for k in t]
            b.scatter(act, y, c=col, s=28, zorder=3, label="actual")
        b.axvline(0, color="#999", lw=.6)
        b.set_yticks(y, t, fontsize=8)
        b.invert_yaxis()
        b.set_title("Per-ETF 90% range" + (" vs actual" if rec.get("outcome") else ""), fontsize=10)
        b.tick_params(labelsize=7)
        fig.tight_layout()
        fig.savefig(path)
        plt.close(fig)


def _pct(x, sign=False):
    return f"{x * 100:+.2f}%" if sign else f"{x * 100:.2f}%"


def write_markdown(book):
    m, recs = book["meta"], book["records"]
    s = m["summary"]
    open_recs = [r for r in recs if not r.get("outcome")]
    L = ["# Daily next-day forecasts: 8-ETF portfolio",
         "",
         f"Model **{m['model']}** (run `{m['run']}`) · equal-weight {', '.join(m['tickers'])} · "
         f"prices through **{m['prices_through']}** · updated {m['updated_at']} UTC",
         "",
         "Each forecast is made after a US close, for the next trading day, using only prices up to that close. "
         "It is a *risk* forecast (a range and a loss limit), not a price or direction call.",
         "",
         "**Right or wrong?** ✅ the portfolio landed inside the predicted 90% range with no VaR breach · "
         "🔼 it rose more than the 95th percentile (a miss, but on the safe side) · ⚠️ the loss exceeded the "
         "95% VaR · ❌ the loss exceeded the 99% VaR. A well-calibrated model is still expected to miss the "
         "90% range on about 1 day in 10 and the 95% VaR on about 1 day in 20.",
         ""]
    for r in open_recs:
        L += [f"## 🔮 Next forecast: {r['target_date']} (made after the {r['as_of']} close)", "",
              "| Measure | Value |", "|---|---|",
              f"| 90% range for the portfolio | {_pct(r['q']['5'], True)} to {_pct(r['q']['95'], True)} |",
              f"| Median return | {_pct(r['q']['50'], True)} |",
              f"| Chance the portfolio is up | {r['p_up'] * 100:.0f}% |",
              f"| VaR 95% / VaR 99% (max loss) | {_pct(r['var95'])} / {_pct(r['var99'])} |",
              f"| Expected shortfall 97.5% | {_pct(r['es975'])} |",
              f"| Regime | 20-day vol {r['regime']['vol20_ann_pct']:.1f}% ann. · 5-day return "
              f"{r['regime']['ret5_pct']:+.2f}% · avg corr {r['regime'].get('avg_corr', float('nan')):.2f} |",
              "",
              "| ETF | 5th pct | Median | 95th pct | VaR 99% |", "|---|---|---|---|---|"]
        L += [f"| {t} | {_pct(a['q05'], True)} | {_pct(a['q50'], True)} | {_pct(a['q95'], True)} | {_pct(a['var99'])} |"
              for t, a in r["assets"].items()]
        L += ["", f"![forecast](charts/{os.path.basename(_chart_path(r))})", ""]
    if s.get("scored"):
        L += ["## 📊 Track record", "",
              f"{s['scored']} scored days: {s['live_scored']} issued live, {s['scored'] - s['live_scored']} backfilled "
              "(replayed after the job was set up, each using only prices up to the previous close). "
              "These are risk forecasts, not trading signals or investment advice.", "",
              "| Check | Result | Expected if calibrated |", "|---|---|---|",
              f"| Right (inside range or safe-side miss) | {s['right_rate'] * 100:.1f}% | ~95% |",
              f"| Inside the 90% range | {s['hit_rate_band'] * 100:.1f}% | 90% |",
              f"| Loss beyond VaR 95% | {s['n_breach95']} days ({s['breach95_rate'] * 100:.1f}%) | 5% |",
              f"| Loss beyond VaR 99% | {s['n_breach99']} days ({s['breach99_rate'] * 100:.1f}%) | 1% |",
              f"| ETFs inside their own 90% range | {s['asset_band_rate'] * 100:.1f}% | 90% |",
              f"| Direction (up/down) | {s['direction_rate'] * 100:.1f}% | ~50% (not a direction model) |",
              ""]
    L += ["## 🗓️ Daily log (newest first, click a day to expand)", ""]
    for r in reversed(recs):
        o = r.get("outcome")
        if not o:
            continue
        icon, text = VERDICT_TEXT[o["verdict"]]
        tag = " · live" if r.get("mode", r["source"]) == "live" else " · backfill"
        L += ["<details>",
              f"<summary>{icon} <b>{r['target_date']}</b>: actual {_pct(o['port_ret'], True)} · "
              f"range {_pct(r['q']['5'], True)} to {_pct(r['q']['95'], True)} · VaR99 {_pct(r['var99'])}{tag}</summary>",
              "",
              f"**{text}.** Forecast made after the {r['as_of']} close. "
              f"{o['assets_in_band']}/{len(o['assets'])} ETFs landed inside their own 90% range.",
              "",
              "| ETF | Predicted 90% range | Actual | Inside? |", "|---|---|---|---|"]
        L += [f"| {t} | {_pct(r['assets'][t]['q05'], True)} to {_pct(r['assets'][t]['q95'], True)} | "
              f"{_pct(a['ret'], True)} | {'✅' if a['in_band'] else '❌'} |" for t, a in o["assets"].items()]
        L += ["", f"![{r['target_date']}](charts/{os.path.basename(_chart_path(r))})", "", "</details>", ""]
    with open(LOG_MD, "w", encoding="utf-8") as f:
        f.write("\n".join(L))
