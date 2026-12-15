"""End-to-end QNE-GAN market-risk pipeline (one run).

Stages
  1. data: returns, volatility filter (fitted on train), regime conditions, splits
  2. train (G, D) with a Nash-seeking optimiser; every `eval_every` steps the generator
     is scored on VALIDATION (FZ0 of its VaR/ES forecasts) and the best checkpoint is kept
  3. PSRO: population meta-game over gated checkpoints -> exact LP equilibrium mixture
  4. VaR / ES backtests on validation and test against four industry baselines, plus a
     validation-calibrated variant of each GAN and Diebold-Mariano tests vs. FHS
  5. plots, manifest, tracking and a self-contained model.pt for the API / dashboard
The test split is never used for any choice (checkpoint, calibration, champion).
"""
import copy
import json
import os
import platform
import shutil
import time
from datetime import datetime, timezone

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
import torch  # noqa: E402

import qnegan  # noqa: E402
from qnegan.config import apply_overrides, config_hash, load_config, resolve_path, validate  # noqa: E402
from qnegan.device import configure_threads, describe, resolve_device  # noqa: E402
from qnegan.finance import risk  # noqa: E402
from qnegan.finance.data import MarketData, SplitSampler  # noqa: E402
from qnegan.finance.models import build_models, generate  # noqa: E402
from qnegan.finance.psro import PSRO  # noqa: E402
from qnegan.metrics import duality_gap  # noqa: E402
from qnegan.models import n_params  # noqa: E402
from qnegan.nash import GameTrainer, optimizer_label, resolve_optimizer  # noqa: E402
from qnegan.tracking import Tracker  # noqa: E402

BASELINES = ["Historical Sim (250d)", "Parametric Normal", "EWMA RiskMetrics", "Filtered Hist Sim"]
REFERENCE = "Filtered Hist Sim"


CHAMPION_RULE_VERSION = "v4.0"


def run_name(cfg):
    m, t = cfg["model"], cfg["train"]
    return (f'{m["generator"]}_{optimizer_label(t["method"], t["gamma"])}'
            f'{"_psro" if cfg["psro"]["enabled"] else ""}_s{cfg["seed"]}')


def seed_everything(seed, deterministic=True):
    """Seed every RNG the pipeline touches and (optionally) force deterministic torch kernels."""
    import random
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    if deterministic:
        torch.use_deterministic_algorithms(True, warn_only=True)
        os.environ.setdefault("CUBLAS_WORKSPACE_CONFIG", ":4096:8")
        torch.backends.cudnn.deterministic = True
        torch.backends.cudnn.benchmark = False


def peak_memory_mb():
    try:
        import psutil
        info = psutil.Process().memory_info()
        return round(getattr(info, "peak_wset", info.rss) / 2 ** 20, 1)
    except Exception:
        return None


# --------------------------------------------------------------------------- scoring helpers


def gan_forecasts(G, data, split, n, alphas, es_alpha, seed, asset_alpha=None, standardize=False):
    """Scenario-based VaR/ES forecasts for every day of a split.

    Returns (vs, es, scenarios), plus the (T, d) per-asset loss quantile when asset_alpha is given."""
    s = getattr(data, split)
    torch.manual_seed(seed)
    scen = data.to_returns(generate(G, s.c, n, standardize=standardize).numpy(), s.sigma)   # (T, n, d) log returns
    losses = risk.portfolio_losses(scen, data.weights)
    vs = {a: np.quantile(losses, a, axis=1) for a in alphas}
    _, es = risk.var_es_from_scenarios(losses, es_alpha)
    if asset_alpha is None:
        return vs, es, scen
    return vs, es, scen, np.quantile(-np.expm1(scen), asset_alpha, axis=1)


def realized_losses(data, split):
    return risk.portfolio_losses(getattr(data, split).r, data.weights)


def score_level(cfg):
    r = cfg["risk"]
    return r.get("score_level") or r["es_alpha"]


def standardized(cfg):
    return bool(cfg["risk"].get("standardize", False))


def exception_level(cfg):
    return cfg["risk"].get("exception_level", 0.99)


def val_score(G, data, cfg):
    """FZ0 of the generator's (VaR, ES) forecasts at the score level on validation (lower is better)."""
    a = score_level(cfg)
    vs, es, _ = gan_forecasts(G, data, "val", cfg["train"]["val_scenarios"], [a], a, cfg["seed"] + 99,
                              standardize=standardized(cfg))
    return risk.fz0_loss(realized_losses(data, "val"), vs[a], es, a)


def block_fz0(G, data, cfg, n_blocks):
    """(n_blocks,) FZ0 of G's score-level (VaR, ES) on consecutive validation blocks (fz0 PSRO payoff)."""
    a = score_level(cfg)
    vs, es, _ = gan_forecasts(G, data, "val", cfg["train"]["val_scenarios"], [a], a, cfg["seed"] + 99,
                              standardize=standardized(cfg))
    daily = risk.fz0_series(realized_losses(data, "val"), vs[a], es, a)
    return np.array([b.mean() for b in np.array_split(daily, n_blocks)])


# --------------------------------------------------------------------------- stage 2: training


def train(cfg, data, device, tracker, log):
    t = cfg["train"]
    G, D = build_models(cfg, data)
    G, D = G.to(device), D.to(device)
    rule, gamma = resolve_optimizer(t["method"], t["gamma"])
    log(f"G params={n_params(G)}  D params={n_params(D)}  device={describe(device)}  "
        f"optimizer={optimizer_label(t['method'], t['gamma'])} (rule {rule}, gamma {gamma:g})  "
        f"latent_dim={G.latent_dim}  threads={torch.get_num_threads()}")
    if cfg["model"]["generator"] == "quantum" and cfg["model"]["n_qubits"] < data.dim:
        log(f"  warning: {cfg['model']['n_qubits']} qubits < {data.dim} assets; scenarios live on a "
            f"{cfg['model']['n_qubits']}-dimensional surface and some assets will be under-dispersed")
    trainer = GameTrainer(G, D, rule, t["lr_g"], t["lr_d"], gamma, grad_clip=t["grad_clip"])
    sampler = SplitSampler(data, "train", device)
    snapshots, best, t0, last_gap = [], (np.inf, None, 0), time.time(), None
    for step in range(1, t["steps"] + 1):
        x, c = data.sample(t["batch"], device=device)
        st = trainer.step((x, c), G.sample_latent(t["batch"], device=device))
        if not np.isfinite(st["loss_g"]) or not np.isfinite(st["loss_d"]):
            log(f"  step {step}: non-finite loss, stopping training early")
            break
        if step % 25 == 0:
            tracker.log(st, step, "train/")
        if step % t["eval_every"] == 0 or step == t["steps"]:
            G.eval()
            score = val_score(G, data, cfg)
            rec = {"val_fz0": score, "elapsed_s": time.time() - t0}
            if t["gap_steps"] > 0:
                rec["duality_gap"] = duality_gap(G, D, sampler, k=t["gap_steps"], lr_g=t["lr_g"], lr_d=t["lr_d"])
                last_gap = rec["duality_gap"]
            G.train()
            tracker.log(rec, step, "train/")
            snap = (copy.deepcopy(G).eval(), copy.deepcopy(D).eval())
            snapshots.append((step, *snap))
            if score < best[0]:
                best = (score, snap, step)
            log(f"  step {step}: loss_g={st['loss_g']:.3f} loss_d={st['loss_d']:.3f} "
                f"|xi|^2={st['grad_norm2']:.3g} val_FZ0={score:.4f}"
                + (f" gap={rec['duality_gap']:.3f}" if "duality_gap" in rec else "")
                + f" ({time.time() - t0:.0f}s)")
    if best[1] is None:
        raise RuntimeError("training produced no usable checkpoint")
    chosen = best if t["select_best"] else (None, snapshots[-1][1:], snapshots[-1][0])
    log(f"  selected checkpoint: step {chosen[2]} (validation FZ0 {best[0]:.4f} at step {best[2]})")
    return chosen[1][0], chosen[1][1], snapshots, {"selected_step": chosen[2], "best_val_fz0": best[0],
                                                   "train_seconds": time.time() - t0,
                                                   "g_params": n_params(G), "d_params": n_params(D),
                                                   "latent_dim": int(G.latent_dim),
                                                   "optimizer": optimizer_label(t["method"], t["gamma"]),
                                                   "final_duality_gap": last_gap}


def pick_population(snapshots, best_G, k=6):
    """Up to k evenly spaced checkpoints (always including the selected one)."""
    idx = np.unique(np.linspace(0, len(snapshots) - 1, min(k, len(snapshots))).round().astype(int))
    chosen = [snapshots[i][1:] for i in idx]
    if not any(g is best_G for g, _ in chosen):
        match = [s[1:] for s in snapshots if s[1] is best_G]
        chosen = chosen[:-1] + match if match else chosen
    return chosen


# --------------------------------------------------------------------------- stage 4: evaluation


def baseline_forecasts(cfg, data, split):
    """Baselines computed on the full chronological history, read off at the split's positions
    (works for contiguous and blocked validation alike; each forecast uses losses up to t-1)."""
    r = cfg["risk"]
    ea = score_level(cfg)
    alphas = sorted(set(r["alphas"]) | {ea, exception_level(cfg)})
    full = getattr(data, "full_r", None)
    if full is None:
        full = np.concatenate([data.train.r, data.val.r, data.test.r])
    hist = risk.portfolio_losses(full, data.weights)
    win, lam = r["hist_window"], r["ewma_lambda"]
    start = win
    s = getattr(data, split)
    pos = s.pos if getattr(s, "pos", None) is not None else (
        np.arange(len(s)) + {"val": len(data.train), "test": len(data.train) + len(data.val)}[split])
    if pos.min() < start:
        raise ValueError(f"{split} starts before the {win}-day baseline window is filled")
    idx = pos - start
    fns = {
        "Historical Sim (250d)": lambda a: risk.historical_simulation(hist, start, win, a, ea),
        "Parametric Normal": lambda a: risk.parametric_normal(hist, start, win, a, ea),
        "EWMA RiskMetrics": lambda a: risk.ewma_riskmetrics(hist, start, lam, a, ea),
        "Filtered Hist Sim": lambda a: risk.filtered_historical_simulation(hist, start, win, lam, a, ea),
    }
    out = {}
    for name, fn in fns.items():
        out[name] = ({a: fn(a)[0][idx] for a in alphas}, fn(ea)[1][idx])
    return out


def tail_calibrated(cfg):
    return bool(cfg["risk"].get("tail_calibrate", False))


def calibrated_forecasts(vs, es, avar, k, tail, xl):
    """(VaR by level, ES, per-asset VaR) of a calibrated model.

    Every level is scaled by the FZ0 factor k; with a tail calibration {"k", "k_assets"} the
    exception-level VaR uses its own pinball-fitted scale instead (never below a lower level's
    calibrated VaR), and so does the per-asset VaR."""
    cal = {a: k * v for a, v in vs.items()}
    if not tail:
        return cal, k * es, k * avar
    cal[xl] = np.maximum.reduce([tail["k"] * vs[xl]] + [cal[a] for a in cal if a < xl])
    return cal, k * es, np.asarray(tail["k_assets"], float) * avar


def evaluate(cfg, data, generators, split, log, calibration=None, tail=None):
    """Backtest every model on one split. `calibration` maps GAN name -> scale k (fitted on val);
    `tail` maps GAN name -> {"k", "k_assets"} exception-level scales (fitted on val, see fit_tail_calibration)."""
    r = cfg["risk"]
    ea, xl = score_level(cfg), exception_level(cfg)
    alphas = sorted(set(r["alphas"]) | {ea, xl})
    realized = realized_losses(data, split)
    forecasts = baseline_forecasts(cfg, data, split)
    dist, assets = {}, {}
    real_r = getattr(data, split).r
    for name, G in generators.items():
        t0 = time.time()
        vs, es, scen, avar = gan_forecasts(G, data, split, r["n_scenarios"], alphas, ea,
                                           cfg["seed"] + 7, asset_alpha=xl, standardize=standardized(cfg))
        forecasts[name] = (vs, es)
        dist[name] = risk.distribution_metrics(real_r, scen[:, 0, :], data.weights)
        assets[name] = risk.asset_backtest(real_r, avar, xl)
        if calibration and name in calibration:
            cv, ces, cav = calibrated_forecasts(vs, es, avar, calibration[name], (tail or {}).get(name), xl)
            forecasts[f"{name} (calibrated)"] = (cv, ces)
            assets[f"{name} (calibrated)"] = risk.asset_backtest(real_r, cav, xl)
        log(f"  [{split}] {name}: {scen.shape[0]} days x {scen.shape[1]} scenarios in {time.time() - t0:.0f}s")

    ref = risk.fz0_series(realized, forecasts[REFERENCE][0][ea], forecasts[REFERENCE][1], ea)
    rows = []
    for name, (vs, es) in forecasts.items():
        row = {"model": name, "is_gan": name not in BASELINES,
               **risk.backtest(realized, vs, es, sorted(set(r["alphas"]) | {xl}), ea, xl, r.get("z2_sims", 0)),
               "exception_level": xl, "score_level": ea}
        if name != REFERENCE:
            dm, p = risk.diebold_mariano(risk.fz0_series(realized, vs[ea], es, ea), ref)
            row.update({"dm_stat_vs_fhs": dm, "dm_p_vs_fhs": p})
        base = name.replace(" (calibrated)", "")
        row.update(dist.get(base, {}))
        row.update(assets.get(name, {}))
        if name.endswith("(calibrated)"):
            row["calibration_k"] = calibration[base]
            if tail and base in tail:
                row["calibration_k_tail"] = tail[base]["k"]
        rows.append(row)
    return pd.DataFrame(rows).set_index("model"), realized, forecasts, getattr(data, split).dates


def fit_calibration(cfg, data, generators):
    """One scale factor per GAN, fitted on VALIDATION by minimising FZ0 (see risk.fit_scale)."""
    r = cfg["risk"]
    ea = score_level(cfg)
    realized = realized_losses(data, "val")
    out = {}
    for name, G in generators.items():
        vs, es, _ = gan_forecasts(G, data, "val", r["n_scenarios"], [ea], ea, cfg["seed"] + 7,
                                  standardize=standardized(cfg))
        out[name] = risk.fit_scale(realized, vs[ea], es, ea)
    return out


def fit_tail_calibration(cfg, data, generators):
    """Exception-level scales per GAN, fitted on VALIDATION by pinball loss at that level.

    -> {name: {"k": portfolio scale, "k_assets": [one scale per asset]}}. The FZ0 factor fits the
    (VaR, ES) pair at the score level (97.5%); generated tails that are too thin beyond it leave the
    99% VaR under-covering, which this separate quantile fit corrects. Only used when the exception
    level differs from the score level."""
    r, xl, ea = cfg["risk"], exception_level(cfg), score_level(cfg)
    if abs(xl - ea) < 1e-12:
        return {}
    realized, asset_losses = realized_losses(data, "val"), -np.expm1(data.val.r)
    out = {}
    for name, G in generators.items():
        vs, _, _, avar = gan_forecasts(G, data, "val", r["n_scenarios"], [xl], ea, cfg["seed"] + 7,
                                       asset_alpha=xl, standardize=standardized(cfg))
        out[name] = {"k": risk.fit_quantile_scale(realized, vs[xl], xl),
                     "k_assets": risk.fit_quantile_scale(asset_losses, avar, xl).tolist()}
    return out


# --------------------------------------------------------------------------- plots


def plot_backtest(path, dates, realized, forecasts, names, alpha=0.99):
    fig, ax = plt.subplots(figsize=(13, 4.5))
    ax.plot(dates, realized * 100, color="0.6", lw=0.6, label="realised loss")
    for n in names:
        if n not in forecasts:
            continue
        v = forecasts[n][0][alpha]
        exc = realized > v
        line, = ax.plot(dates, v * 100, lw=1.1, label=f"{n} VaR{int(alpha * 100)} ({exc.sum()} exc.)")
        ax.scatter(dates[exc], realized[exc] * 100, s=10, color=line.get_color(), zorder=3)
    ax.set_ylabel("daily portfolio loss (%)")
    ax.set_title(f"{int(alpha * 100)}% VaR backtest (dots = exceptions)")
    ax.legend(fontsize=8, ncol=2)
    fig.tight_layout(); fig.savefig(path, dpi=130); plt.close(fig)


def plot_training(path, run_dir, psro_hist):
    recs = [json.loads(line) for line in open(os.path.join(run_dir, "metrics.jsonl"))]
    series = lambda k: [(r["step"], r[k]) for r in recs if k in r and r["step"] is not None]
    fig, ax = plt.subplots(1, 4, figsize=(19, 3.8))
    for a, key, title in [(ax[0], "train/val_fz0", "Validation FZ0 (lower is better)"),
                          (ax[1], "train/duality_gap", "Duality gap"),
                          (ax[2], "train/grad_norm2", "Game-gradient norm ||ξ||²")]:
        pts = series(key)
        if pts:
            a.plot(*zip(*pts, strict=False), marker="o" if len(pts) < 40 else None)
        a.set_title(title); a.set_xlabel("step")
    ax[2].set_yscale("log")
    if psro_hist:
        ax[3].plot([h["iteration"] for h in psro_hist], [h["exploitability"] for h in psro_hist], marker="o")
    ax[3].set_title("PSRO exploitability (NashConv)"); ax[3].set_xlabel("PSRO iteration")
    fig.tight_layout(); fig.savefig(path, dpi=130); plt.close(fig)


# --------------------------------------------------------------------------- manifest


def _versions():
    from importlib import metadata
    out = {"python": platform.python_version(), "platform": platform.platform()}
    for pkg in ("torch", "numpy", "scipy", "pandas"):
        try:
            out[pkg] = metadata.version(pkg)
        except metadata.PackageNotFoundError:
            pass
    return out


def write_manifest(run_dir, **fields):
    path = os.path.join(run_dir, "manifest.json")
    m = json.load(open(path)) if os.path.exists(path) else {}
    m.update(fields)
    with open(path, "w") as f:
        json.dump(m, f, indent=2, default=str)
    return m


# --------------------------------------------------------------------------- main entry


def run(cfg, name=None, log_fn=print, source="local"):
    cfg = copy.deepcopy(cfg)
    cfg["data"]["prices_path"] = resolve_path(cfg["data"]["prices_path"])
    cfg["out_dir"] = resolve_path(cfg["out_dir"])
    name = name or run_name(cfg)
    run_dir = os.path.join(cfg["out_dir"], name)
    os.makedirs(run_dir, exist_ok=True)
    device = resolve_device(cfg["runtime"]["device"])
    configure_threads(cfg["runtime"]["threads"])
    seed_everything(cfg["seed"], cfg["runtime"].get("deterministic", True))

    def log(msg):
        log_fn(f"[{name}] {msg}")

    t_start = time.time()
    write_manifest(run_dir, name=name, status="running", source=source, code_version=qnegan.__version__,
                   config_hash=config_hash(cfg), started=datetime.now(timezone.utc).isoformat(),
                   device=describe(device), versions=_versions(), finished=None, error=None,
                   threads=torch.get_num_threads(), deterministic=bool(cfg["runtime"].get("deterministic", True)),
                   optimizer=optimizer_label(cfg["train"]["method"], cfg["train"]["gamma"]),
                   validation_scheme=(cfg.get("validation") or {}).get("scheme", "single"),
                   psro_payoff=cfg["psro"].get("payoff", "gan_value"),
                   levels={"exception": exception_level(cfg), "score": score_level(cfg)})
    try:
        data = MarketData(cfg)
        write_manifest(run_dir, data_sha256=data.data_sha256, data_summary=data.summary())
        log(f"data: {data.summary()}  filter={cfg['data']['filter']}")
        tracker = Tracker(run_dir, name, cfg, cfg["tracking"]["mlflow"])

        G, D, snapshots, train_info = train(cfg, data, device, tracker, log)
        generators = {"QNE-GAN (single)": G}

        psro_hist, psro_info = [], {}
        if cfg["psro"]["enabled"]:
            p = cfg["psro"]
            ps = PSRO(data, lr_g=cfg["train"]["lr_g"], lr_d=cfg["train"]["lr_d"], batch=cfg["train"]["batch"],
                      seed=cfg["seed"], grad_clip=cfg["train"]["grad_clip"], gate_ratio=p["gate_ratio"],
                      device=device, payoff=p.get("payoff", "gan_value"), fz0_blocks=p.get("fz0_blocks", 8),
                      fz0_fn=lambda g, k: block_fz0(g, data, cfg, k))
            for g, d in pick_population(snapshots, G):
                ok, worst = ps.gate(g)
                ps.add(g if ok else None, d)
                if not ok:
                    log(f"  checkpoint G rejected by sanity gate (scale ratio {worst:.3g})")
            if not ps.Gs:
                log("PSRO skipped: no checkpoint passed the sanity gate")
            else:
                log(f"PSRO: initial population {len(ps.Gs)} G x {len(ps.Ds)} D (payoffs on validation)")
                mix = ps.run(p["iterations"], p["br_steps"], log)
                psro_hist = ps.history
                for h in psro_hist:
                    tracker.log(h, h["iteration"], "psro/")
                generators["QNE-GAN (Nash mixture)"] = mix
                np.save(os.path.join(run_dir, "psro_payoff.npy"), ps.M)
                psro_info = {"payoff": ps.payoff, "sigma_G": ps.sigma.tolist(), "tau_D": ps.tau.tolist(), "value": ps.value,
                             "rejected_best_responses": ps.rejected, "history": psro_hist}
                with open(os.path.join(run_dir, "psro.json"), "w") as f:
                    json.dump(psro_info, f, indent=2)

        calibration = fit_calibration(cfg, data, generators) if cfg["risk"]["calibrate"] else None
        if calibration:
            log("calibration (fitted on validation): " + ", ".join(f"{k}: x{v:.2f}" for k, v in calibration.items()))
        tail = fit_tail_calibration(cfg, data, generators) if calibration and tail_calibrated(cfg) else None
        if tail:
            log("tail calibration (fitted on validation): " + ", ".join(f"{k}: x{v['k']:.2f}" for k, v in tail.items()))

        reports = {}
        for split in ("val", "test"):
            table, realized, forecasts, dates = evaluate(cfg, data, generators, split, log, calibration, tail)
            table.to_csv(os.path.join(run_dir, f"backtest_{split}.csv"))
            reports[split] = table
            tracker.log({f"{m}|{k}": v for m, row in table.iterrows() for k, v in row.items()
                         if isinstance(v, (int, float, np.floating)) and np.isfinite(v)}, None, f"{split}/")
            plot_backtest(os.path.join(run_dir, f"var_backtest_{split}.png"), dates, realized, forecasts,
                          [REFERENCE] + [n for n in forecasts if n not in BASELINES][:3])
            np.savez_compressed(
                os.path.join(run_dir, f"forecasts_{split}.npz"), dates=np.asarray(dates.strftime("%Y-%m-%d"), dtype="U10"),
                realized=realized,
                **{f"{n}|var{a}": v for n, (vs, _) in forecasts.items() for a, v in vs.items()},
                **{f"{n}|es": es for n, (_, es) in forecasts.items()})
        plot_training(os.path.join(run_dir, "training.png"), run_dir, psro_hist)

        cf = data.cond_frame
        sf = data.sigma_frame
        presets = {}
        for label, d in [("Calm market (Jun 2017)", "2017-06-15"), ("COVID crash (16 Mar 2020)", "2020-03-16"),
                         ("2022 rate shock (13 Jun 2022)", "2022-06-13")]:
            i = cf.index.get_indexer([pd.Timestamp(d)], method="nearest")[0]
            presets[label] = {"cond": cf.iloc[i].tolist(), "sigma": sf.iloc[i].tolist(), "date": str(cf.index[i].date())}
        presets[f"Next trading day (after {data.last_date.date()})"] = {
            "cond": data.cond_next.tolist(), "sigma": data.sigma_next.tolist(), "date": "next"}
        torch.save({"format": 3, "cfg": cfg, "generators": {k: copy.deepcopy(g).cpu() for k, g in generators.items()},
                    "calibration": calibration or {}, "calibration_tail": tail or {}, "presets": presets,
                    **data.state()},
                   os.path.join(run_dir, "model.pt"))
        tracker.close()

        cols = ["exc_rate_99", "kupiec_p_99", "christ_cc_p_99", "max_exceptions_250d", "pct_red",
                "mean_var_99", "es_z2", "fz0", "dm_p_vs_fhs"]
        with pd.option_context("display.width", 250, "display.max_columns", 30, "display.precision", 4):
            log("test backtest:\n" + str(reports["test"][[c for c in cols if c in reports["test"]]]))
        write_manifest(run_dir, status="finished", finished=datetime.now(timezone.utc).isoformat(),
                       seconds=time.time() - t_start, **train_info, peak_memory_mb=peak_memory_mb(),
                       psro_support=(int(sum(s > 1e-4 for s in psro_info["sigma_G"])) if psro_info else None),
                       calibration=calibration or {}, calibration_tail=tail or {})
        log(f"done -> {run_dir} ({time.time() - t_start:.0f}s)")
        return reports
    except Exception as e:
        write_manifest(run_dir, status="failed", error=f"{type(e).__name__}: {e}",
                       finished=datetime.now(timezone.utc).isoformat())
        raise


def reevaluate(run_dir, log_fn=print, overrides=None, out_dir=None):
    """Re-score a finished run from its saved model.pt (no retraining): backtests, forecasts, plots.

    Used when the evaluation protocol gains new metrics. Calibration factors are reused
    (they were fitted on validation when the run was trained).

    overrides: scoring-only config changes (e.g. ["risk.standardize=true"]); calibration is then refitted
    on validation under the new scoring. out_dir: write a copy of the run to out_dir/<run name> (manifest,
    config and a model.pt carrying the new config) and leave the original run untouched."""
    bad = [o for o in overrides or [] if not o.startswith("risk.")]
    if bad:
        raise ValueError(f"reevaluate only accepts risk.* overrides (scoring), got {bad}")
    ck = torch.load(os.path.join(run_dir, "model.pt"), weights_only=False, map_location="cpu")
    cfg, name = ck["cfg"], os.path.basename(run_dir)
    if overrides:
        cfg = validate(apply_overrides(cfg, overrides))
    if not os.path.exists(cfg["data"]["prices_path"]):
        cfg["data"]["prices_path"] = resolve_path(load_config()["data"]["prices_path"])
    data = MarketData(cfg)

    def log(m):
        log_fn(f"[{name}] {m}")

    generators = {k: g.eval() for k, g in ck["generators"].items()}
    if overrides and cfg["risk"].get("calibrate", True):
        ck["calibration"] = fit_calibration(cfg, data, generators)
    if ck.get("calibration") and tail_calibrated(cfg) and (overrides or "calibration_tail" not in ck):
        ck["calibration_tail"] = fit_tail_calibration(cfg, data, generators)
    elif not tail_calibrated(cfg):
        ck["calibration_tail"] = {}
    if out_dir:
        dest = os.path.join(out_dir, name)
        os.makedirs(dest, exist_ok=True)
        for f in ("manifest.json", "psro.json", "metrics.jsonl"):
            if os.path.exists(os.path.join(run_dir, f)):
                shutil.copy2(os.path.join(run_dir, f), dest)
        with open(os.path.join(dest, "config.json"), "w") as f:
            json.dump(cfg, f, indent=2, default=str)
        ck["cfg"] = cfg
        torch.save(ck, os.path.join(dest, "model.pt"))
        write_manifest(dest, config_hash=config_hash(cfg), rescored_from=os.path.abspath(run_dir),
                       rescore_overrides=list(overrides or []), calibration=ck.get("calibration") or {},
                       calibration_tail=ck.get("calibration_tail") or {})
        run_dir = dest
    for split in ("val", "test"):
        table, realized, forecasts, dates = evaluate(cfg, data, generators, split, log, ck.get("calibration"),
                                                     ck.get("calibration_tail"))
        table.to_csv(os.path.join(run_dir, f"backtest_{split}.csv"))
        plot_backtest(os.path.join(run_dir, f"var_backtest_{split}.png"), dates, realized, forecasts,
                      [REFERENCE] + [n for n in forecasts if n not in BASELINES][:3])
        np.savez_compressed(
            os.path.join(run_dir, f"forecasts_{split}.npz"),
            dates=np.asarray(dates.strftime("%Y-%m-%d"), dtype="U10"), realized=realized,
            **{f"{n}|var{a}": v for n, (vs, _) in forecasts.items() for a, v in vs.items()},
            **{f"{n}|es": es for n, (_, es) in forecasts.items()})
    write_manifest(run_dir, reevaluated=datetime.now(timezone.utc).isoformat(), code_version=qnegan.__version__)
    log("re-evaluated")


def main(argv=None):
    import argparse
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--config", default=None)
    p.add_argument("--set", nargs="*", default=[], help="dotted overrides, e.g. train.steps=500")
    p.add_argument("--name", default=None)
    a = p.parse_args(argv)
    return run(load_config(a.config, a.set), a.name, log_fn=lambda m: print(m, flush=True))


if __name__ == "__main__":
    main()
