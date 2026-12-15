"""Registry / champion rule and results-bundle validation (fast, synthetic run folders)."""
import json
import os
import zipfile

import pandas as pd
import pytest

from qnegan.bundle import BundleError, export_results, import_results
from qnegan.registry import rebuild, select_champion


def _fake_run(root, name, val_rows, test_rows, status="finished", seed=0):
    d = os.path.join(root, name)
    os.makedirs(d)
    json.dump({"status": status, "source": "local", "started": f"2026-01-0{seed + 1}", "seconds": 60},
              open(os.path.join(d, "manifest.json"), "w"))
    json.dump({"seed": seed, "model": {"generator": "quantum"}, "train": {"method": "extragrad", "gamma": 0.1},
               "psro": {"enabled": True}, "data": {"filter": "garch"}}, open(os.path.join(d, "config.json"), "w"))
    for split, rows in (("val", val_rows), ("test", test_rows)):
        pd.DataFrame(rows).set_index("model").to_csv(os.path.join(d, f"backtest_{split}.csv"))
    return d


def _row(model, fz0, kup=0.5, red=0.0, is_gan=True, exc=0.01):
    return {"model": model, "is_gan": is_gan, "fz0": fz0, "kupiec_p_99": kup, "pct_red": red, "exc_rate_99": exc,
            "max_exceptions_250d": 4}


def test_champion_uses_validation_only_and_requires_passing(tmp_path):
    root = str(tmp_path)
    # A: best validation FZ0 but fails Kupiec on validation -> must not win
    _fake_run(root, "a_s0", [_row("QNE-GAN (single)", -5.0, kup=0.001), _row("Filtered Hist Sim", -3.9, is_gan=False)],
              [_row("QNE-GAN (single)", -9.9), _row("Filtered Hist Sim", -3.7, is_gan=False)])
    # B: passes, mediocre test score; C: passes with the better validation score -> champion
    _fake_run(root, "b_s0", [_row("QNE-GAN (single)", -3.8)], [_row("QNE-GAN (single)", -9.0)], seed=1)
    _fake_run(root, "c_s0", [_row("QNE-GAN (Nash mixture)", -4.0)], [_row("QNE-GAN (Nash mixture)", -3.0)], seed=2)
    # failed runs are ignored
    _fake_run(root, "d_s0", [_row("QNE-GAN (single)", -99.0)], [_row("QNE-GAN (single)", -99.0)], status="failed")
    champ = select_champion(root)
    assert (champ["run"], champ["model"]) == ("c_s0", "QNE-GAN (Nash mixture)")
    assert champ["passed_validation_backtest"] and champ["test"]["fz0"] == -3.0   # test reported, not used


def test_champion_flagged_when_nothing_passes(tmp_path):
    root = str(tmp_path)
    _fake_run(root, "a_s0", [_row("QNE-GAN (single)", -2.0, kup=0.0)], [_row("QNE-GAN (single)", -2.0)])
    champ = select_champion(root)
    assert champ["run"] == "a_s0" and not champ["passed_validation_backtest"]


def test_bundle_roundtrip_and_tamper_detection(tmp_path):
    src, dst = str(tmp_path / "src"), str(tmp_path / "dst")
    os.makedirs(src)
    _fake_run(src, "q_s0", [_row("QNE-GAN (single)", -4.0)], [_row("QNE-GAN (single)", -4.0)])
    zpath, n = export_results(str(tmp_path / "b.zip"), src)
    assert n == 1
    imported, skipped = import_results(zpath, dst, rebuild_outputs=False, log=lambda m: None)
    assert imported == ["q_s0"] and os.path.exists(os.path.join(dst, "q_s0", "backtest_test.csv"))
    assert json.load(open(os.path.join(dst, "q_s0", "manifest.json")))["source"] == "imported"
    assert import_results(zpath, dst, rebuild_outputs=False, log=lambda m: None)[1] == ["q_s0"]   # no overwrite

    # tampered file -> checksum mismatch
    bad = str(tmp_path / "bad.zip")
    with zipfile.ZipFile(zpath) as zin, zipfile.ZipFile(bad, "w") as zout:
        for item in zin.namelist():
            data = zin.read(item)
            zout.writestr(item, data + b"x" if item.endswith("backtest_test.csv") else data)
    with pytest.raises(BundleError, match="checksum"):
        import_results(bad, str(tmp_path / "dst2"), rebuild_outputs=False, log=lambda m: None)


def test_bundle_rejects_path_traversal(tmp_path):
    evil = str(tmp_path / "evil.zip")
    with zipfile.ZipFile(evil, "w") as z:
        z.writestr("../outside.txt", b"x")
        z.writestr("BUNDLE.json", json.dumps({"format": 1, "code_version": "3.0.0", "files": {"../outside.txt": ""}}))
    with pytest.raises(BundleError, match="unsafe|layout"):
        import_results(evil, str(tmp_path / "dst"), rebuild_outputs=False, log=lambda m: None)
    assert not os.path.exists(tmp_path / "outside.txt")


def test_rebuild_writes_registry(tmp_path):
    _fake_run(str(tmp_path), "q_s0", [_row("QNE-GAN (single)", -4.0)], [_row("QNE-GAN (single)", -4.0)])
    runs, champ = rebuild(str(tmp_path))
    assert len(runs) == 1 and champ["run"] == "q_s0"
    assert os.path.exists(tmp_path / "registry.json") and os.path.exists(tmp_path / "champion.json")


def test_champion_requires_per_asset_sanity(tmp_path):
    root = str(tmp_path)
    good_port_bad_asset = {**_row("QNE-GAN (single)", -5.0), "asset_exc_99_max": 0.08}
    fine = {**_row("QNE-GAN (single)", -4.0), "asset_exc_99_max": 0.015}
    _fake_run(root, "a_s0", [good_port_bad_asset], [good_port_bad_asset])
    _fake_run(root, "b_s0", [fine], [fine], seed=1)
    assert select_champion(root)["run"] == "b_s0"
