"""Portable results bundles: export runs from one machine (e.g. Kaggle / Colab), import them here.

A bundle is a zip with BUNDLE.json at its root:
  {"format": 1, "code_version": "3.x", "created": ..., "files": {"<run>/<file>": "<sha256>", ...}}
Import validates the format, the code version (same major), every checksum, and
refuses paths that would escape the results folder (zip-slip). Then the registry,
champion and report are rebuilt.
"""
import hashlib
import json
import os
import shutil
import zipfile
from datetime import datetime, timezone

import qnegan
from qnegan.config import resolve_path
from qnegan.registry import list_runs

FORMAT = 1
RUN_FILES_REQUIRED = ("manifest.json", "config.json", "backtest_val.csv", "backtest_test.csv")


class BundleError(ValueError):
    pass


def _sha(data):
    return hashlib.sha256(data).hexdigest()


def export_results(out_zip, root="results/finance", runs=None, include_models=True):
    root = resolve_path(root)
    chosen = [r for r in list_runs(root) if r["status"] == "finished" and (runs is None or r["run"] in runs)]
    if not chosen:
        raise BundleError("no finished runs to export")
    files = {}
    os.makedirs(os.path.dirname(os.path.abspath(out_zip)) or ".", exist_ok=True)
    with zipfile.ZipFile(out_zip, "w", zipfile.ZIP_DEFLATED) as z:
        for r in chosen:
            for name in sorted(os.listdir(r["run_dir"])):
                if not include_models and name == "model.pt":
                    continue
                path = os.path.join(r["run_dir"], name)
                if not os.path.isfile(path):
                    continue
                with open(path, "rb") as f:
                    data = f.read()
                arc = f"{r['run']}/{name}"
                z.writestr(arc, data)
                files[arc] = _sha(data)
        z.writestr("BUNDLE.json", json.dumps({"format": FORMAT, "code_version": qnegan.__version__,
                                               "created": datetime.now(timezone.utc).isoformat(),
                                               "runs": [r["run"] for r in chosen], "files": files}, indent=2))
    return out_zip, len(chosen)


def _safe_member(name):
    norm = os.path.normpath(name).replace("\\", "/")
    if norm.startswith("../") or norm.startswith("/") or ":" in norm or norm == "..":
        raise BundleError(f"unsafe path in bundle: {name!r}")
    parts = norm.split("/")
    if len(parts) != 2 or not all(parts):
        raise BundleError(f"unexpected layout (expected <run>/<file>): {name!r}")
    return norm


def import_results(zip_path, root="results/finance", overwrite=False, rebuild_outputs=True, log=print):
    root = resolve_path(root)
    if not zipfile.is_zipfile(zip_path):
        raise BundleError("not a zip file")
    with zipfile.ZipFile(zip_path) as z:
        try:
            meta = json.loads(z.read("BUNDLE.json"))
        except KeyError:
            raise BundleError("BUNDLE.json missing: create bundles with `qnegan export` or the notebook") from None
        if meta.get("format") != FORMAT:
            raise BundleError(f"unsupported bundle format {meta.get('format')}")
        theirs, ours = str(meta.get("code_version", "0")).split(".")[0], qnegan.__version__.split(".")[0]
        if theirs != ours:
            raise BundleError(f"bundle made with QNE-GAN {meta.get('code_version')}, this is {qnegan.__version__}")
        files = meta.get("files", {})
        members = {_safe_member(n) for n in z.namelist() if n != "BUNDLE.json" and not n.endswith("/")}
        if members != set(files):
            raise BundleError("bundle contents do not match its file list")
        for name in files:                                   # verify every checksum before writing anything
            if _sha(z.read(name)) != files[name]:
                raise BundleError(f"checksum mismatch: {name}")
        runs = sorted({n.split("/")[0] for n in files})
        for run in runs:
            missing = [f for f in RUN_FILES_REQUIRED if f"{run}/{f}" not in files]
            if missing:
                raise BundleError(f"run {run} is incomplete (missing {', '.join(missing)})")
        imported, skipped = [], []
        os.makedirs(root, exist_ok=True)
        for run in runs:
            dest = os.path.join(root, run)
            if os.path.exists(dest) and not overwrite:
                skipped.append(run)
                continue
            tmp = dest + ".importing"
            shutil.rmtree(tmp, ignore_errors=True)
            os.makedirs(tmp)
            for name in [n for n in files if n.startswith(run + "/")]:
                with open(os.path.join(tmp, name.split("/", 1)[1]), "wb") as f:
                    f.write(z.read(name))
            mpath = os.path.join(tmp, "manifest.json")
            m = json.load(open(mpath))
            m["imported"] = {"from": os.path.basename(zip_path), "at": datetime.now(timezone.utc).isoformat(),
                             "original_source": m.get("source")}
            m["source"] = m.get("source") if m.get("source") not in (None, "local") else "imported"
            json.dump(m, open(mpath, "w"), indent=2)
            shutil.rmtree(dest, ignore_errors=True)
            os.replace(tmp, dest)
            imported.append(run)
    log(f"imported {len(imported)} run(s); skipped {len(skipped)} existing (use --overwrite to replace)")
    if rebuild_outputs and imported:
        from qnegan.grid import collect
        collect(root, log=log)
    return imported, skipped
