# Repository audit (item 15): paper claims mapped to code, config and stored results

The main mechanism is `qnegan summarize`. It writes `paper/generated/MANIFEST.json`, which maps every generated
table and number macro to the stored files it was read from. `scripts/check_consistency.py` then fails if a fragment
is stale, a macro is undefined, or a hand-written decimal in the text matches no generated value or recomputed claim.

## Mismatches found and how each was fixed

| # | Paper (v3) | Code / stored result | Fix |
|---|---|---|---|
| 1 | Fig. 6 caption implied a 6-page dashboard; Section 7 said "seven-page" | `app/dashboard.py` had 7 pages | Dashboard now has 8 pages from one `PAGE_TITLES` list; the paper reads the count from `\NumDashPages`, and a test checks the titles |
| 2 | "Every completed run used n = 6" | `configs/finance.yaml` defaulted to `n_qubits: 8`, so a bare `qnegan train` did not reproduce the paper | Default set back to 6; 8 qubits is the `quantum8_qne` control |
| 3 | v3 ablations "launched with three seeds" (no qubit count given) | `results/finance/quantum_qne_{L6,ewma,nofilter,noise1pct}` logs show `G params=6248`, i.e. **8 qubits** | v4 ablations use the 6-qubit configuration explicitly; the paper says so |
| 4 | "background runs crashed on the training machine" (no cause) | Logs: `forrtl: error (200): program aborting due to window-CLOSE event`, exit 0xC000013A, not memory | Root cause in the paper (Section 7) and fixed in `qnegan/grid.py` |
| 5 | Test period called "untouched" (abstract, 1.1, 3.1, 6) | v3 changes were made after v2's test failure | Reworded everywhere; the forward track is presented as the cleaner evidence |
| 6 | SPY filtered kurtosis 2.1, HYG 6.1 | Recomputed from `data/prices.csv`: 2.15 and 6.17 | Now macros: 2.2 and 6.2 |
| 7 | Table 3 DM p 0.426 (classical single cal.) and 0.413 (EWMA) | `backtest_test.csv`: 0.4255 and 0.4125 | Table generated from the CSV (0.425 and 0.412) |
| 8 | Table 7: "266 scored days, 2 live" | `predictions/forecast_log.json` has grown since (by mode: live and backfill) | Table 7 and Fig. 15 are generated from the `mode` and `issued_at` fields and show live and backfill separately |
| 9 | "99% VaR is consistent with its target" | 1 breach in about 267 days; Kupiec has low power | Softened in Discussion and Conclusion |
| 10 | FZ0 / Z2 / calibration level not stated per table | `risk.es_alpha = 0.975` used for FZ0, Z2 and calibration; exceptions at 0.99 | Explicit `risk.exception_level` and `risk.score_level`; every table header states its level |
| 11 | No Z2 p-values | none | Monte Carlo p-value (`risk.z2_mc_pvalue`), recomputed for v3 from the stored `forecasts_test.npz` without retraining |
| 12 | "7 to 30 times more consistent" (3 seeds, population s.d.) | `run_experiments.py` used `np.std` (ddof = 0) | Re-estimated with 10 seeds, sample s.d., bootstrap CI and a Brown-Forsythe test |
| 13 | API served "the champion" | `app/api.py` defaulted to `results/finance`, which had no champion, and silently fell back to the latest run | Default results folder is the newest folder with a champion |
| 14 | Dashboard said the GAN was "trained to Nash equilibrium" | Equilibrium diagnostics are lower bounds; no equilibrium is guaranteed | Reworded to "trained with classical Nash-seeking dynamics (QNE)" |
| 15 | Section and caption headings | "Why the volatility filter was added" (Section 8.2) and the dashboard subtitle "Is the ... game actually converging?" | Statement-style headings throughout |
| 16 | "39 automated tests" | 39 in v3 | Count generated from the test files (`\NumTestCount`) |
| 17 | Champion rule described once | `registry.py` compared runs across all folders' runs without a version | Rule v4.0 versioned in `champion.json`; compares runs within one validation scheme |

## Claims verified without change

Each of these was checked against the cited source.

- Splits and day counts (2,457 / 503 / 1,467): `MarketData.summary()`.
- Parameter counts 5,936 (6 qubits) and 5,768 (classical, 11-latent); critic 18,433: run logs and `tests/test_v4.py`.
- GARCH persistence 0.983 (QQQ) to 0.995 (EFA): `vol_filter` parameters.
- v3 selected steps 750 and 1,250; duality gap 34 to 0.70; calibration factors 0.91, 0.86 and 1.72; mixture weights;
  W1, correlation and kurtosis errors; champion validation figures; and the 21 champion test exceptions: v3
  manifests, `metrics.jsonl`, `psro.json`, `backtest_*.csv` and `champion.json`.
- PSRO round table: `psro.json` histories (now generated).
- v2 exception rates (2.3% to 26%): `results/finance_v2/comparison_test.csv`.
