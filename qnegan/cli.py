"""`qnegan` command line.

  qnegan fetch-data                         download prices (Yahoo Finance) -> data/prices.csv
  qnegan train [--set k=v ...] [--name N]   one end-to-end run
  qnegan grid --plan main|full|smoke --seeds 0 1 2 [--background]
  qnegan collect                            rebuild comparison tables, registry, champion, report
  qnegan reevaluate [run ...]               re-score finished runs with the current metrics (no retraining)
  qnegan report                             rebuild the HTML / Markdown report only
  qnegan summarize [--out DIR]              CSV summaries and LaTeX fragments for the paper
  qnegan verify-data                        check data/prices.csv against the configured SHA-256
  qnegan status                             list runs and the current champion
  qnegan export results.zip                 bundle finished runs (e.g. on Kaggle / Colab)
  qnegan import-results results.zip         validate and add a bundle, then rebuild everything
  qnegan package-project [file.zip]        code + data zip to upload to Kaggle / Colab
  qnegan benchmark                          training and sampling throughput
  qnegan api [--port 8000]                  REST API (FastAPI / uvicorn)
  qnegan predict [--backfill-from DATE]    score yesterday, forecast the next trading day -> predictions/
  qnegan dashboard [--port 8501]            Streamlit dashboard
"""
import argparse
import os
import subprocess
import sys

from qnegan.config import ROOT, ConfigError, load_config


def _fetch(a):
    cfg = load_config()["data"]
    import pandas as pd
    import yfinance as yf
    tickers = a.tickers or cfg["tickers"]
    df = yf.download(tickers, start=a.start or cfg["start"], end=a.end or cfg["end"], auto_adjust=True,
                     progress=False)["Close"]
    df = df[tickers].dropna(how="any")
    if df.empty:
        sys.exit("no data returned (Yahoo may be rate-limiting; try again later)")
    out = a.out or os.path.join(ROOT, cfg["prices_path"])
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    df.index = pd.to_datetime(df.index).date
    df.index.name = "Date"
    df.to_csv(out)
    print(f"saved {df.shape[0]} days x {df.shape[1]} tickers ({df.index.min()} .. {df.index.max()}) to {out}")


PROJECT_ITEMS = ["qnegan", "app", "configs", "scripts", "tests", "notebooks", "pyproject.toml", "requirements.txt",
                 "requirements.lock", "Makefile", "README.md", "MODEL_CARD.md", "DATA.md", "CHANGELOG.md", "pytest.ini",
                 "run_experiments.py", "train.py", os.path.join("data", "prices.csv")]


def package_project(out_zip):
    """Zip the code, configs and cached prices so a notebook can run without Yahoo access."""
    import zipfile
    out_zip = os.path.abspath(out_zip)
    with zipfile.ZipFile(out_zip, "w", zipfile.ZIP_DEFLATED) as z:
        for item in PROJECT_ITEMS:
            src = os.path.join(ROOT, item)
            if os.path.isfile(src):
                z.write(src, item.replace(os.sep, "/"))
            elif os.path.isdir(src):
                for d, dirs, files in os.walk(src):
                    dirs[:] = [x for x in dirs if x not in ("__pycache__", ".ipynb_checkpoints")]
                    for f in files:
                        if not f.endswith(".pyc"):
                            full = os.path.join(d, f)
                            z.write(full, os.path.relpath(full, ROOT).replace(os.sep, "/"))
    return out_zip


def _background(argv, logfile):
    """Start this CLI again as a detached process that survives the terminal closing."""
    kwargs = {"cwd": ROOT, "stdout": open(logfile, "a"), "stderr": subprocess.STDOUT, "stdin": subprocess.DEVNULL,
              "env": dict(os.environ, FOR_DISABLE_CONSOLE_CTRL_HANDLER="1", PYTHONIOENCODING="utf-8")}
    if os.name == "nt":   # DETACHED_PROCESS | NEW_PROCESS_GROUP | CREATE_NO_WINDOW: no console that can be closed
        kwargs["creationflags"] = 0x00000008 | 0x00000200 | 0x08000000
    else:
        kwargs["start_new_session"] = True
    p = subprocess.Popen([sys.executable, "-m", "qnegan.cli", *argv], **kwargs)
    print(f"started in background (PID {p.pid}); progress: {logfile}")


def _utf8_stdio():
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")   # Windows consoles default to cp1252
        except (AttributeError, ValueError):
            pass


def main(argv=None):
    _utf8_stdio()
    os.environ.setdefault("PYTHONIOENCODING", "utf-8")
    argv = list(sys.argv[1:] if argv is None else argv)
    p = argparse.ArgumentParser(prog="qnegan", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    f = sub.add_parser("fetch-data", help="download prices")
    f.add_argument("--tickers", nargs="+"); f.add_argument("--start"); f.add_argument("--end"); f.add_argument("--out")

    t = sub.add_parser("train", help="one end-to-end run")
    t.add_argument("--config"); t.add_argument("--set", nargs="*", default=[]); t.add_argument("--name")

    g = sub.add_parser("grid", help="main comparison and ablations (resumable)")
    from qnegan.grid import PLANS
    g.add_argument("--plan", choices=sorted(PLANS), default="main")
    g.add_argument("--threads", type=int, default=None, help="threads per run (recorded in each manifest)")
    g.add_argument("--retries", type=int, default=1, help="retries for a failed run")
    g.add_argument("--dry-run", action="store_true", help="list the runs still to do and the time estimate")
    g.add_argument("--seeds", nargs="+", type=int, default=[0, 1, 2])
    g.add_argument("--workers", type=int, default=None)
    g.add_argument("--set", nargs="*", default=[], help="extra overrides for every run")
    g.add_argument("--out", default="results/finance")
    g.add_argument("--smoke", action="store_true", help="tiny runs for a quick end-to-end check")
    g.add_argument("--background", action="store_true", help="detach and keep running after you close the terminal")

    sub.add_parser("collect", help="rebuild tables, registry, champion and report").add_argument("--out", default="results/finance")
    rv = sub.add_parser("reevaluate", help="re-score finished runs from their saved models (no retraining)")
    rv.add_argument("runs", nargs="*", help="run names (default: all finished runs)")
    rv.add_argument("--out", default="results/finance")
    rv.add_argument("--set", nargs="*", default=[], help="scoring overrides, e.g. risk.standardize=true")
    rv.add_argument("--to", default=None, help="write re-scored copies here instead of overwriting the runs")
    sub.add_parser("report", help="rebuild the report").add_argument("--out", default="results/finance")
    sub.add_parser("summarize", help="CSV summaries + LaTeX fragments for the paper").add_argument(
        "--out", default="results/finance_v4")
    vd = sub.add_parser("verify-data", help="check data/prices.csv against the checksum in the config")
    vd.add_argument("--config")
    sub.add_parser("status", help="runs and champion").add_argument("--out", default="results/finance")

    e = sub.add_parser("export", help="bundle finished runs into a zip")
    e.add_argument("zip"); e.add_argument("--out", default="results/finance"); e.add_argument("--no-models", action="store_true")
    i = sub.add_parser("import-results", help="import a results bundle")
    i.add_argument("zip"); i.add_argument("--out", default="results/finance"); i.add_argument("--overwrite", action="store_true")

    pk = sub.add_parser("package-project", help="zip code + data for Kaggle / Colab")
    pk.add_argument("zip", nargs="?", default="qnegan_project.zip")

    b = sub.add_parser("benchmark", help="throughput benchmark")
    b.add_argument("--steps", type=int, default=30); b.add_argument("--device", default="auto")

    api = sub.add_parser("api", help="REST API"); api.add_argument("--host", default="127.0.0.1"); api.add_argument("--port", type=int, default=8000)
    pr = sub.add_parser("predict", help="score yesterday's forecast and forecast the next trading day")
    pr.add_argument("--out", default="results/finance_v3_dev", help="results folder holding the champion")
    pr.add_argument("--model", help="model name (default: the champion)")
    pr.add_argument("--backfill-from", help="replay unseen days from this date (YYYY-MM-DD) as backfill")
    pr.add_argument("--no-charts", action="store_true")
    dash = sub.add_parser("dashboard", help="Streamlit dashboard"); dash.add_argument("--port", type=int, default=8501)

    a = p.parse_args(argv)
    try:
        if a.cmd == "fetch-data":
            _fetch(a)
        elif a.cmd == "predict":
            from qnegan.finance.live import run as predict_run
            out = a.out if os.path.isabs(a.out) else os.path.join(ROOT, a.out)
            predict_run(out, a.model, a.backfill_from, charts=not a.no_charts, log=lambda m: print(m, flush=True))
        elif a.cmd == "train":
            from qnegan.pipeline import run
            run(load_config(a.config, a.set), a.name, log_fn=lambda m: print(m, flush=True))
        elif a.cmd == "grid":
            if a.background:
                rest = [x for x in argv if x != "--background"]
                os.makedirs(os.path.join(ROOT, "results"), exist_ok=True)
                return _background(rest, os.path.join(ROOT, "results", "grid.log"))
            from qnegan.grid import run_grid
            failed = run_grid(a.plan, a.seeds, a.workers, a.out, a.set, a.smoke, log=lambda m: print(m, flush=True),
                              threads=a.threads, retries=a.retries, dry_run=a.dry_run)
            if failed:
                sys.exit(f"{len(failed)} run(s) failed: {', '.join(failed)} (see their .log files)")
        elif a.cmd == "collect":
            from qnegan.grid import collect
            collect(a.out)
        elif a.cmd == "reevaluate":
            from qnegan.grid import collect
            from qnegan.pipeline import reevaluate
            from qnegan.registry import list_runs
            for r in list_runs(a.out):
                if r["status"] == "finished" and r["has_model"] and (not a.runs or r["run"] in a.runs):
                    reevaluate(r["run_dir"], log_fn=lambda m: print(m, flush=True), overrides=a.set, out_dir=a.to)
            collect(a.to or a.out)
        elif a.cmd == "summarize":
            from qnegan.summaries import summarize
            summarize(a.out)
        elif a.cmd == "verify-data":
            from qnegan.config import resolve_path
            from qnegan.finance.data import file_sha256
            cfg = load_config(a.config)["data"]
            path = resolve_path(cfg["prices_path"])
            if not os.path.exists(path):
                sys.exit(f"{path} not found; run `qnegan fetch-data`")
            got = file_sha256(path)
            if cfg.get("sha256") and got != cfg["sha256"]:
                sys.exit(f"checksum mismatch: {got} != {cfg['sha256']}")
            print(f"ok: {os.path.relpath(path, ROOT)} sha256={got}")
        elif a.cmd == "report":
            from qnegan.report import build_report
            print(build_report(a.out))
        elif a.cmd == "status":
            from qnegan.registry import list_runs, load_champion
            for r in list_runs(a.out):
                print(f"{r['status']:9s} {r['run']:40s} {r['source']:9s} {(r['seconds'] or 0) / 60:6.1f} min")
            c = load_champion(a.out)
            print(f"\nchampion: {c['run']} · {c['model']}" if c else "\nno champion yet (run `qnegan collect`)")
        elif a.cmd == "export":
            from qnegan.bundle import export_results
            path, n = export_results(a.zip, a.out, include_models=not a.no_models)
            print(f"exported {n} run(s) to {path}")
        elif a.cmd == "import-results":
            from qnegan.bundle import import_results
            import_results(a.zip, a.out, overwrite=a.overwrite)
        elif a.cmd == "package-project":
            print(package_project(a.zip))
        elif a.cmd == "benchmark":
            from qnegan.benchmark import run as bench
            bench(a.steps, a.device)
        elif a.cmd == "api":
            import uvicorn
            uvicorn.run("app.api:app", host=a.host, port=a.port, app_dir=ROOT)
        elif a.cmd == "dashboard":
            sys.exit(subprocess.call([sys.executable, "-m", "streamlit", "run",
                                      os.path.join(ROOT, "app", "dashboard.py"), "--server.port", str(a.port)], cwd=ROOT))
    except ConfigError as err:
        sys.exit(str(err))


if __name__ == "__main__":
    main()
