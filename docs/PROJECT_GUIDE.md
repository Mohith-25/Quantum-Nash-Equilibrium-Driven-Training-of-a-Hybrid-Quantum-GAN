# Quantum Nash Equilibrium-Driven Optimized Training of GANs — Project Guide

A mentor-style roadmap from fundamentals to a finished, presentable project.
The code in this repository implements everything described here.

---

## 0. The one-paragraph pitch (memorise this)

A GAN is a **two-player zero-sum game**: the generator G and discriminator D
should meet at a **Nash equilibrium**, but standard training (simultaneous or
alternating gradient descent) does not actually seek one: it rotates around it,
oscillates and mode-collapses. Quantum GANs (QGANs) make this worse: they have
tiny parameter counts, flat loss landscapes (barren plateaus) and noisy
gradients, yet almost every QGAN paper still trains with plain Adam/SGD.
**We build a hybrid quantum-classical GAN whose quantum generator is trained
with Nash-equilibrium-seeking game dynamics (extragradient, optimistic
gradient, consensus optimisation), and we measure how close training gets to an
equilibrium with an explicit "Nash gap" (duality gap and game-gradient norm).**
The quantum generator's Born-rule output is itself a *mixed strategy*, which
links the quantum and game-theory halves of the title.

---

## 1. Research gap and novelty

### What exists
| Line of work | What it gives | What it lacks |
|---|---|---|
| Classical GAN game dynamics (Mescheder 2017; Daskalakis 2018; Gidel 2019; Balduzzi 2018; Schäfer 2019) | Optimisers that provably converge to (local) Nash equilibria in bilinear / smooth games | Only studied on classical networks |
| Quantum GANs (Lloyd & Weedbrook 2018; Dallaire-Demers & Killoran 2018; Zoufal 2019; Huang 2021) | Quantum generators that work on simulators / real hardware | Trained with plain GD/Adam; convergence judged by eye or loss curves |
| Quantum game theory (Eisert-Wilkens-Lewenstein 1999) | Quantum strategies can reach equilibria classical ones cannot | Not connected to GAN training |
| Mixed-strategy GANs (Arora 2017; Oliehoek 2018) | Equilibria may require mixed strategies | Classical ensembles, expensive |

### The gap (state it this way in your report)
1. **No systematic study of Nash-seeking optimisers for hybrid quantum GANs.**
   QGAN training instability is usually blamed on hardware, never on the
   *game dynamics*.
2. **No equilibrium-based evaluation of QGANs.** Papers report losses or images,
   not how far training is from a Nash equilibrium.
3. **Parameter-efficiency angle:** quantum generators have ~10-100 parameters,
   so the expensive second-order corrections (consensus optimisation needs a
   Hessian-vector product) are cheap for them, which is an easy practical win.

### Your contributions (pick 3, be honest about scale)
- **C1.** QNE-GAN: a hybrid GAN with a parameterised quantum circuit (PQC)
  generator trained by extragradient + consensus optimisation.
- **C2.** A Nash-gap monitoring protocol for QGANs (approximate duality gap and
  game-gradient norm, logged during training).
- **C3.** Controlled comparison on two benchmarks: 4 optimisers × {quantum,
  classical} generator × 3 seeds, measuring mode coverage, sample quality and
  equilibrium gap.
- *(Optional stretch)* Shot-noise robustness: does Nash-seeking training
  survive finite-measurement noise better than plain GDA?

> Novelty claim to use: *"To our knowledge, this is the first empirical study of
> Nash-equilibrium-seeking game dynamics for training quantum generators, with
> equilibrium quality measured explicitly."* Do a 30-minute Google Scholar check
> ("quantum GAN extragradient", "quantum GAN consensus optimization",
> "quantum GAN Nash equilibrium") before you finalise this sentence, and soften it if
> you find close prior work.

---

## 2. Reading list (prioritised, around 10 hours total)

**Must read (core of your related-work section)**
1. Goodfellow et al., *Generative Adversarial Nets*, NeurIPS 2014. Read the minimax game and the proof that the equilibrium is p_g = p_data.
2. Dallaire-Demers & Killoran, *Quantum generative adversarial networks*, Phys. Rev. A 98, 012324 (2018).
3. Lloyd & Weedbrook, *Quantum generative adversarial learning*, Phys. Rev. Lett. 121, 040502 (2018).
4. Huang et al., *Experimental quantum generative adversarial networks for image generation*, Phys. Rev. Applied 16, 024051 (2021). This is **our digits generator** (patch QGAN). See also the PennyLane "Quantum GANs" demo.
5. Mescheder, Nowozin & Geiger, *The Numerics of GANs*, NeurIPS 2017. Introduces **consensus optimisation**.
6. Gidel et al., *A Variational Inequality Perspective on Generative Adversarial Networks*, ICLR 2019. Introduces **extragradient / ExtraAdam**.
7. Daskalakis et al., *Training GANs with Optimism*, ICLR 2018. Introduces **optimistic GD**.

**Should read**
8. Zoufal, Lucchi & Woerner, *Quantum GANs for learning and loading random distributions*, npj Quantum Information 5, 103 (2019).
9. Balduzzi et al., *The Mechanics of n-Player Differentiable Games*, ICML 2018 (symplectic gradient adjustment).
10. Heusel et al., *GANs Trained by a Two Time-Scale Update Rule Converge to a Local Nash Equilibrium*, NeurIPS 2017 (TTUR, FID).
11. Mescheder, Geiger & Nowozin, *Which Training Methods for GANs do actually Converge?*, ICML 2018.
12. Grnarova et al., *A Domain Agnostic Measure for Monitoring and Evaluating GANs*, NeurIPS 2019. This is the **duality gap** metric we use.

**Context and nice to cite**
13. Eisert, Wilkens & Lewenstein, *Quantum Games and Quantum Strategies*, PRL 83, 3077 (1999).
14. Arora et al., *Generalization and Equilibrium in GANs*, ICML 2017 (mixed strategies, MIX+GAN).
15. McClean et al., *Barren plateaus in quantum neural network training landscapes*, Nature Communications 9, 4812 (2018).
16. Pérez-Salinas et al., *Data re-uploading for a universal quantum classifier*, Quantum 4, 226 (2020). Our ring generator uses re-uploading.
17. Schäfer & Anandkumar, *Competitive Gradient Descent*, NeurIPS 2019.

> Verify every reference (venue, year, page) on Google Scholar before submitting.
> Use a 3-line note per paper: problem, method, and the limitation that you address.

---

## 3. Datasets (chosen for limited compute)

| Dataset | Why | Size | Source |
|---|---|---|---|
| **8-Gaussian ring (2-D)** | The standard **mode-collapse** benchmark; metrics are exact (modes covered, % high-quality); trains in seconds | synthetic | generated in code |
| **UCI optical digits 8×8** | The dataset used by the patch-QGAN paper (Huang 2021); 64 pixels fits 4×5-qubit sub-generators | 1,797 images | `sklearn.datasets.load_digits` (no download) |
| *(stretch)* MNIST resized to 8×8 or PCA features | Bigger-scale check | 70k | torchvision |

Do **not** try CIFAR/CelebA: 64 pixels is already 4 sub-circuits of 5 qubits;
full-resolution images are beyond what any simulator or NISQ QGAN does today, and
saying so in the presentation is a strength.

---

## 4. How quantum computing and Nash equilibrium fit together

### 4.1 GAN as a game
min_G max_D V(G,D) = E_x[log D(x)] + E_z[log(1 − D(G(z)))]
A **Nash equilibrium** (G*, D*) is a point where neither player can improve by
changing only its own strategy. Training updates follow the *game vector field*
ξ = (∇_θ L_G, ∇_φ L_D). Its Jacobian has a large **antisymmetric (rotational)**
part, so plain gradient descent **circles** the equilibrium instead of
converging (try the bilinear game min_x max_y xy: GDA spirals outward).

### 4.2 Nash-seeking optimisers (what we implement in `qnegan/nash.py`)
| Method | Update | Intuition |
|---|---|---|
| Sim-GDA (baseline) | w ← w − η ξ(w) | Both players step at once and orbit the equilibrium |
| Alt-GDA (baseline) | D first, then G | The standard GAN loop |
| Optimistic (OGDA) | w ← w − η(2ξ_t − ξ_{t−1}) | Uses the previous gradient to predict and cancel the rotation |
| Extragradient | w½ = w − ηξ(w); w ← w − ηξ(w½) | Takes a look-ahead step and uses the gradient there; converges on bilinear games |
| Consensus (+γ) | ξ ← ξ + γ ∇½‖ξ‖² | Pulls toward stationary points (‖ξ‖=0), damping the rotation |
| **QNE (ours)** | Extragradient + consensus on a quantum G | |

### 4.3 Where the quantum part comes in
- **Generator = parameterised quantum circuit (PQC).** Latent noise z is
  encoded as rotation angles, trainable RY layers + CZ entanglers follow, and
  the output is the measured probability distribution or expectation values.
- **Born rule = mixed strategy.** A measured quantum state is a probability
  distribution over outcomes, so a quantum generator natively plays a *mixed
  strategy*. GAN equilibria may only exist in mixed strategies (Arora 2017).
- **Gradients.** On hardware you use the **parameter-shift rule**
  (∂f/∂θ = [f(θ+π/2) − f(θ−π/2)]/2). In our simulator autograd gives the same
  values. The consensus term needs second derivatives, which are cheap because
  the generator has only about 100 parameters.
- **Why game dynamics matter more for QGANs:** a weak, low-parameter generator
  against a strong discriminator is a highly asymmetric game, prone to D
  "winning" and gradients vanishing. Nash-seeking updates and two learning
  rates (TTUR) rebalance it.

---

## 5. Methodology and architecture

```
            latent z ~ U(-π, π)^n                      real data x
                   │                                        │
     ┌─────────────▼──────────────┐                         │
     │  QUANTUM GENERATOR (PQC)   │                         │
     │  RY(z) encode → [RY(θ) +   │                         │
     │  CZ-chain] × L  → measure  │                         │
     │  (probs / <Z>, <ZZ>)       │                         │
     └─────────────┬──────────────┘                         │
                   │ G(z)                                   │
                   └──────────────►  CLASSICAL DISCRIMINATOR ◄┘
                                     MLP → logit D(·)
                                          │
                       losses L_G, L_D ───┤
                                          ▼
              ┌─────────────────────────────────────────┐
              │ NASH-SEEKING GAME OPTIMISER             │
              │  ξ = (∇θ L_G, ∇φ L_D)                    │
              │  + γ ∇½‖ξ‖²   (consensus)                │
              │  extragradient look-ahead / optimism     │
              └─────────────────────────────────────────┘
                                          │
              ┌─────────────────────────────────────────┐
              │ EQUILIBRIUM MONITOR                      │
              │  ‖ξ‖² (stationarity)                     │
              │  duality gap (best-response gap)         │
              │  task metrics: modes, HQ%, MMD           │
              └─────────────────────────────────────────┘
```

**Experiment A (ring):** 4-qubit PQC with data re-uploading, L=4 layers. The
readout ⟨Z_i⟩ and ⟨Z_iZ_{i+1}⟩ is followed by a linear 7→2 head (32 trainable
parameters). The classical baseline is a 4→4→2 MLP (30 parameters), so the
comparison is parameter-matched.

**Experiment B (digits):** patch QGAN with 4 sub-generators × 5 qubits (1
ancilla, post-selected) and depth 6, giving 4×16 = 64 pixels (120 parameters).

**Experimental grid:** method ∈ {altgd, simgd, optimistic, extragrad,
extragrad+consensus} × generator ∈ {quantum, classical} × seeds {0,1,2}.

---

## 6. Tools and frameworks

| Need | Choice | Why |
|---|---|---|
| Deep learning | **PyTorch** | Autograd for second-order consensus terms |
| Quantum simulation | **Built-in PyTorch state-vector simulator** (`qnegan/quantum.py`) | No extra install, exact, differentiable, fast for 4–5 qubits |
| Optional: real QC framework | PennyLane (`pip install pennylane`) | Swap the simulator for `qml.qnode(..., interface="torch")` to show hardware-readiness, or run on IBM Quantum via `pennylane-qiskit` |
| Data and metrics | scikit-learn, NumPy | `load_digits`, MMD |
| Plots | matplotlib | |
| Compute | Laptop CPU is enough; Google Colab as backup | |

---

## 7. Implementation (this repository)

```
qnegan/quantum.py   state-vector simulator, RingQuantumGenerator, PatchQuantumGenerator
qnegan/models.py    discriminators + classical generator baselines
qnegan/data.py      8-Gaussian ring, 8x8 digits
qnegan/nash.py      GameTrainer: simgd / altgd / optimistic / extragrad (+ consensus γ)
qnegan/metrics.py   modes covered, HQ%, MMD, duality gap
train.py            one run (CLI)
run_experiments.py  full grid → results/summary.csv + plots
```

Quick start:
```bash
pip install -r requirements.txt
python train.py --exp ring --gen quantum --method extragrad --gamma 0.1 --steps 2000
python train.py --exp digits --gen quantum --method extragrad --gamma 0.1 --steps 1500
python run_experiments.py --exp ring --seeds 0 1 2
```

---

## 8. Evaluation plan

| Metric | Experiment | Meaning |
|---|---|---|
| Modes covered (/8) | ring | Mode collapse (higher is better) |
| High-quality % | ring | Samples within 3σ of a mode |
| MMD (RBF) | both | Distribution distance (lower is better) |
| ‖ξ‖² game-gradient norm | both | First-order distance to stationarity (should reach 0 at a Nash equilibrium) |
| Duality gap | both | max_D' V(G,D') − min_G' V(G',D) ≥ 0, which is 0 only at a Nash equilibrium |
| Wall-clock / step | both | Cost of the Nash-seeking method |

Report **mean ± std over 3 seeds**. Your key figure is the duality gap over
time, one line per optimiser. Your key table is the final metrics for each
optimiser and generator. Be honest: if consensus costs 2× time, say so.

---

## 9. Two-week schedule

| Days | Task |
|---|---|
| 1–2 | Read papers 1–7, write related-work notes, run `train.py` once per experiment |
| 3–4 | Run the ring grid, inspect plots, tune lr / γ (γ ∈ {0.01, 0.1, 1}) |
| 5–6 | Run the digits grid, plus the shot-noise ablation (`--shots 1000`) |
| 7–8 | Optional: PennyLane port of one circuit and a run on `default.qubit` for credibility |
| 9–10 | Write the report (IEEE 6–8 pages) |
| 11–12 | Build the slides and rehearse |
| 13–14 | Buffer |

---

## 10. Presentation outline (12–14 slides, about 15 minutes)

1. Title and one-sentence pitch
2. Motivation: GANs are games, and training orbits instead of converging (bilinear-game spiral figure)
3. Background: Nash equilibrium and the game vector field
4. Background: quantum GANs (circuit diagram, Born-rule mixed strategy)
5. Research gap (table from Section 1)
6. Proposed QNE-GAN architecture (diagram from Section 5)
7. Nash-seeking optimisers (update-rule table)
8. Experimental setup: datasets, grid, metrics
9. Results: ring sample scatter grid (optimiser × generator)
10. Results: duality gap and ‖ξ‖² curves
11. Results: digits samples and MMD table
12. Ablations: γ sweep and shot noise
13. Limitations: simulator only, small scale, barren plateaus at more qubits
14. Conclusion and future work (real hardware, quantum discriminator, EWL quantum-game strategies)

**Likely viva questions to prepare**
- *Why not just use a bigger classical GAN?* The study is about training dynamics and parameter efficiency, not state-of-the-art image quality.
- *Is there any quantum advantage?* No advantage is claimed. Be explicit that this is a NISQ-scale feasibility study.
- *How do you compute gradients on real hardware?* With the parameter-shift rule. Consensus then needs about 2× more circuit evaluations.
- *Does a Nash equilibrium even exist?* In mixed strategies, yes (Glicksberg/von Neumann). For pure-strategy neural nets, only local equilibria are guaranteed, which is why we measure a gap rather than claim convergence.
