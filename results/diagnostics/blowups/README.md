# FZ0 blowup diagnosis (single generators, test 2020-2025)

- Blowups are not overstated ES. On a few stress days (16-18 Mar 2020, 27-31 Mar 2020, Apr 2025) the
  forecast VaR/ES go negative (the model predicts a gain in the 97.5% tail); ES is floored at MIN_RISK and one
  day contributes FZ0 ~ 29,500, i.e. >95% of the run's excess over FHS. Milder blowups are ES at 0.3-0.6x FHS
  for months (2022), giving 8-20% hit rates at 97.5%.
- Those days are inside the training condition range (only 2025-04-10 is outside): not extrapolation.
- Cause: generators learn a condition-dependent location shift of +-0.1 to +-0.9 sigma at stress score 3,
  while the data's conditional mean is +0.01 to +0.05 sigma. Sign is seed-dependent; positive shifts plus
  shrunken stress dispersion (sd 0.1-0.4 vs data 0.7 for the portfolio) produce the sign collapse.
- Post-hoc test (no refit, no test-set tuning): standardise each day's 2000 scenarios per asset to zero mean,
  unit sd before applying GARCH sigma. Periodic latents (45 runs): blowups 10 -> 0, median FZ0 -3.604 -> -3.764,
  beat FHS 12 -> 35, median worst-asset 99% exception rate 18-47% -> 2.9-4.2%. Demeaning alone makes it worse.
Scripts: blowdiag.py, blowcond.py, blowslope.py, demean.py (run from the project root with python -I).
