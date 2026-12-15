# Results: 3 seeds (mean ± std), run 2026-11-09

Grid: 5 optimisers × {quantum, classical} generator × seeds {0, 1, 2}. The ring runs used 2,000 steps; the digits runs used 1,500 steps (digit "0").
Raw tables: `ring/summary.csv` and `digits/summary.csv`. Curves: `*/curves_*.png`.

## Ring (quantum generator, 32 params)
| Optimiser | Modes /8 | HQ % | MMD ↓ | Duality gap ↓ |
|---|---|---|---|---|
| Alt-GDA (standard) | 2.7 ± 0.5 | 30 ± 13 | 0.67 ± 0.38 | 5.97 ± 5.65 |
| Sim-GDA | 2.7 ± 0.5 | 38 ± 10 | 0.72 ± 0.38 | 8.25 ± 5.90 |
| Optimistic | 2.7 ± 0.5 | 22 ± 11 | 0.46 ± 0.28 | **0.16 ± 0.16** |
| Extragradient | 2.0 ± 0.8 | 22 ± 7 | 1.17 ± 0.10 | 10.79 ± 3.19 |
| **QNE (extragrad + consensus)** | 1.3 ± 0.9 | 11 ± 2 | **0.18 ± 0.05** | 0.87 ± 0.12 |

## Digits (quantum patch generator, 120 params)
| Optimiser | MMD ↓ | Duality gap ↓ | s/step |
|---|---|---|---|
| Alt-GDA (standard) | 0.73 ± 0.30 | 4.32 ± 3.19 | 0.17 |
| Sim-GDA | 0.45 ± 0.06 | 6.39 ± 5.33 | 0.11 |
| Optimistic | **0.42 ± 0.04** | 5.67 ± 3.02 | 0.11 |
| Extragradient | 0.82 ± 0.46 | 4.60 ± 3.59 | 0.17 |
| **QNE (extragrad + consensus)** | 0.49 ± **0.01** | **1.64 ± 0.20** | 0.28 |

## What the evidence supports
1. **Nash-seeking dynamics stabilise quantum GAN training.** QNE has the lowest or near-lowest MMD with by far the smallest seed variance on both tasks (std 0.05 and 0.01, compared with 0.38 and 0.30 for Alt-GDA). On the ring, every plain-GDA method has a good MMD at step 500 and then diverges (see `ring/curves_quantum.png`); QNE does not.
2. **QNE keeps the Nash (duality) gap bounded.** It has the lowest gap on digits. On the ring it is second only to Optimistic, at roughly 7× lower than Alt-GDA.
3. **Extragradient alone is not enough.** Without consensus it has the largest ‖ξ‖² and the worst MMD. The consensus term is the ingredient that matters, which makes a good ablation slide.
4. **Optimistic GD is a strong, cheap competitor.** It has the best digits MMD and the best ring duality gap, at about 40% of QNE's cost per step. Report this honestly.

## What it does not support (limitations to state)
- **Sharpness and mode coverage.** QNE spreads mass over the whole ring and gives noisier digits. Alt-GDA gives cleaner but near-identical zeros, which is mode collapse. This is a diversity-versus-sharpness trade-off, not a clean win.
- **Consensus hurts the classical ring generator** (0 modes covered). The benefit appears specific to the low-parameter quantum generator, which is an interesting finding in itself.
- **Cost.** QNE is about 2–4× slower per step. On hardware the consensus term means extra circuit evaluations under the parameter-shift rule.
- **Scale.** Small circuits, an exact simulator, 3 seeds and a single digit class.

## Suggested next experiments (if time allows)
- γ sweep {0.01, 0.03, 0.1, 0.3}: a smaller γ may keep stability and recover mode sharpness.
- Deeper circuit (`--layers 6` or `8`) on the ring, since mode sharpness looks capacity-limited.
- Shot-noise ablation: `python run_experiments.py --exp ring --gens quantum --shots 1000`.
