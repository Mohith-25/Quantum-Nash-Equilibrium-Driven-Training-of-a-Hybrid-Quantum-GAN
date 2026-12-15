"""Population-level Nash equilibrium for GANs (PSRO / double oracle).

Instead of trusting a single (G, D) pair, keep populations of generators and
discriminators, build the meta-game payoff matrix
    M[i, j] = V(G_i, D_j)        (G minimises, D maximises)
and solve it *exactly* for its mixed-strategy Nash equilibrium with a linear
program. Each round adds a best response for each player against the other's
equilibrium mixture. The final generator is the equilibrium *mixture* of the
generators -- a genuine mixed strategy, in the spirit of MIX+GAN (Arora et al.
2017) and PSRO (Lanctot et al. 2017).

Exploitability (NashConv) of the current mixture
    = V(sigma_G, BR_D) - V(BR_G, sigma_D)  >= 0, and 0 iff the mixture is a Nash equilibrium.

Payoffs (psro.payoff):
* gan_value (default): M[i, j] = V(G_i, D_j), the GAN value on a fixed validation batch.
* fz0 (tail-sensitive variant): the column player is not a critic but the choice of validation
  period. The validation days are cut into `fz0_blocks` consecutive blocks and
  M[i, j] = FZ0 of G_i's (VaR, ES) forecasts on block j. The generator player minimises, the
  adversary picks the period where the generator's tail forecasts are worst, so the equilibrium
  mixture is the population mixture that is most robust across validation regimes. Best-response
  generators are still trained adversarially against the critic population (sampled uniformly).
  Note that the FZ0 of a mixture's scenarios is not linear in sigma; the LP is over the payoff of
  each component, as in every PSRO meta-game.

Robustness:
* payoffs are evaluated on a fixed HELD-OUT batch (validation split), not on training data;
* best responses use gradient-norm clipping;
* a sanity gate rejects any best-response generator whose output scale on held-out
  conditions is non-finite or off by more than `gate_ratio` x from the data, so one
  diverged network can never enter (and poison) the equilibrium mixture.
"""
import copy

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F
from scipy.optimize import linprog

from qnegan.metrics import _value


def solve_zero_sum(M):
    """Mixed Nash equilibrium of the zero-sum game where the row player minimises M.

    Returns (sigma_rows, tau_cols, game_value).
    """
    M = np.asarray(M, float)
    m, n = M.shape
    # rows: min v  s.t.  M^T sigma <= v,  sum sigma = 1
    c = np.r_[np.zeros(m), 1.0]
    res = linprog(c, A_ub=np.c_[M.T, -np.ones(n)], b_ub=np.zeros(n),
                  A_eq=np.r_[np.ones(m), 0.0][None], b_eq=[1.0],
                  bounds=[(0, None)] * m + [(None, None)], method="highs")
    sigma, value = res.x[:m], res.x[m]
    # cols: max w  s.t.  M tau >= w,  sum tau = 1
    res2 = linprog(np.r_[np.zeros(n), -1.0], A_ub=np.c_[-M, np.ones(m)], b_ub=np.zeros(m),
                   A_eq=np.r_[np.ones(n), 0.0][None], b_eq=[1.0],
                   bounds=[(0, None)] * n + [(None, None)], method="highs")
    tau = res2.x[:n]
    clean = lambda p: np.clip(p, 0, None) / np.clip(p, 0, None).sum()
    return clean(sigma), clean(tau), float(value)


class MixtureGenerator(nn.Module):
    """Samples each scenario from component G_i with probability sigma_i.

    The latent carries the component index in column 0 so the standard
    `G(G.sample_latent(n), c)` interface keeps working.
    """

    def __init__(self, generators, weights):
        super().__init__()
        self.gens = nn.ModuleList(generators)
        self.register_buffer("weights", torch.tensor(weights, dtype=torch.float32))
        self.latent_dim = generators[0].latent_dim

    def sample_latent(self, batch, device=None):
        device = device or self.weights.device
        idx = torch.multinomial(self.weights.to(device), batch, replacement=True).float().unsqueeze(1)
        return torch.cat([idx, self.gens[0].sample_latent(batch, device)], dim=1)

    def forward(self, z, c):
        idx, zz = z[:, 0].long(), z[:, 1:]
        out = None
        for i, g in enumerate(self.gens):
            m = idx == i
            if m.any():
                y = g(zz[m], c[m])
                if out is None:
                    out = y.new_zeros(len(z), y.shape[1])
                out[m] = y
        return out


@torch.no_grad()
def generator_ok(G, real, ratio=10.0):
    """Sanity gate: per-asset output std on held-out conditions within [1/ratio, ratio] x data std."""
    x, c = real
    torch.manual_seed(4321)
    fake = G(G.sample_latent(len(c), device=c.device), c)
    if not torch.isfinite(fake).all():
        return False, float("inf")
    r = fake.std(0) / x.std(0).clamp_min(1e-8)
    worst = float(torch.maximum(r, 1 / r.clamp_min(1e-12)).max())
    return worst <= ratio, worst


def _clip(params, max_norm):
    if max_norm and max_norm > 0:
        torch.nn.utils.clip_grad_norm_(params, max_norm)


class PSRO:
    def __init__(self, data, eval_size=4096, lr_g=5e-3, lr_d=5e-4, batch=256, seed=0,
                 grad_clip=10.0, gate_ratio=10.0, device=None, payoff_split="val",
                 payoff="gan_value", fz0_fn=None, fz0_blocks=8):
        if payoff not in ("gan_value", "fz0"):
            raise ValueError(f"payoff must be gan_value or fz0, got {payoff!r}")
        if payoff == "fz0" and fz0_fn is None:
            raise ValueError("payoff='fz0' needs fz0_fn(generator, n_blocks) -> (n_blocks,) FZ0 values")
        self.payoff, self.fz0_fn, self.fz0_blocks = payoff, fz0_fn, fz0_blocks
        self._fz0_rows = {}
        self.data, self.batch, self.lr_g, self.lr_d = data, batch, lr_g, lr_d
        self.grad_clip, self.gate_ratio, self.device = grad_clip, gate_ratio, device
        g = torch.Generator().manual_seed(seed)
        # fixed held-out batch -> deterministic, out-of-sample payoffs
        self.eval_real = data.sample(eval_size, split=payoff_split, generator=g, device=device)
        # stress batch for the sanity gate: the 5% most volatile training days (by 5-day vol)
        tr = data.train
        top = torch.argsort(tr.c[:, 0], descending=True)[:max(64, len(tr) // 20)]
        self.stress_real = (tr.x[top].to(device), tr.c[top].to(device))
        self.Gs, self.Ds, self.M = [], [], np.zeros((0, 0))
        self.history, self.rejected = [], 0

    # -- payoff matrix -------------------------------------------------------
    @torch.no_grad()
    def _payoff(self, G, D):
        torch.manual_seed(1234)                               # same latent draws for every entry
        z = G.sample_latent(len(self.eval_real[0]), device=self.eval_real[0].device)
        return _value(G, D, self.eval_real, z).item()

    def _fz0_row(self, G):
        key = id(G)
        if key not in self._fz0_rows:
            self._fz0_rows[key] = np.asarray(self.fz0_fn(G, self.fz0_blocks), float)
        return self._fz0_rows[key]

    def add(self, G=None, D=None):
        if G is not None:
            self.Gs.append(copy.deepcopy(G).eval())
        if D is not None:
            self.Ds.append(copy.deepcopy(D).eval())
        if self.payoff == "fz0":
            self.M = np.array([self._fz0_row(g) for g in self.Gs]) if self.Gs else np.zeros((0, 0))
        else:
            self.M = np.array([[self._payoff(g, d) for d in self.Ds] for g in self.Gs])

    def gate(self, G):
        """Sanity gate on held-out typical days AND on stressed training days."""
        ok1, w1 = generator_ok(G, self.eval_real, self.gate_ratio)
        ok2, w2 = generator_ok(G, self.stress_real, self.gate_ratio)
        return ok1 and ok2, max(w1, w2)

    def solve(self):
        self.sigma, self.tau, self.value = solve_zero_sum(self.M)
        # critics used for best responses: the equilibrium critic mixture, or uniform under fz0
        self.tau_D = self.tau if self.payoff == "gan_value" else np.full(len(self.Ds), 1 / max(len(self.Ds), 1))
        return self.sigma, self.tau

    def mixture(self):
        keep = self.sigma > 1e-4
        gens = [g for g, k in zip(self.Gs, keep, strict=False) if k]
        return MixtureGenerator(gens, (self.sigma[keep] / self.sigma[keep].sum()).tolist())

    # -- best responses --------------------------------------------------------
    def best_response_G(self, steps):
        G = copy.deepcopy(self.Gs[int(np.argmax(self.sigma))]).train()
        opt = torch.optim.Adam(G.parameters(), lr=self.lr_g, betas=(0.5, 0.999))
        tau = torch.tensor(self.tau_D, dtype=torch.float32)
        for _ in range(steps):
            D = self.Ds[int(torch.multinomial(tau, 1))]
            x, c = self.data.sample(self.batch, device=self.device)
            d_fake = D(G(G.sample_latent(self.batch, device=c.device), c), c)
            loss = F.binary_cross_entropy_with_logits(d_fake, torch.ones_like(d_fake))
            opt.zero_grad(); loss.backward(); _clip(G.parameters(), self.grad_clip); opt.step()
        return G.eval()

    def best_response_D(self, steps):
        D = copy.deepcopy(self.Ds[int(np.argmax(self.tau_D))]).train()
        opt = torch.optim.Adam(D.parameters(), lr=self.lr_d, betas=(0.5, 0.999))
        mix = self.mixture()
        for _ in range(steps):
            x, c = self.data.sample(self.batch, device=self.device)
            with torch.no_grad():
                fake = mix(mix.sample_latent(self.batch, device=c.device), c)
            d_real, d_fake = D(x, c), D(fake, c)
            loss = (F.binary_cross_entropy_with_logits(d_real, torch.ones_like(d_real))
                    + F.binary_cross_entropy_with_logits(d_fake, torch.zeros_like(d_fake)))
            opt.zero_grad(); loss.backward(); _clip(D.parameters(), self.grad_clip); opt.step()
        return D.eval()

    def run(self, iterations, br_steps, log=print):
        self.solve()
        for it in range(1, iterations + 1):
            g_br, d_br = self.best_response_G(br_steps), self.best_response_D(br_steps)
            # exploitability of the CURRENT equilibrium, measured with the new best responses
            if self.payoff == "fz0":
                # column player's best response = the worst validation block for the current mixture;
                # row player's best response = the best of the population plus the new candidate
                v_dbr = float(np.max(self.sigma @ self.M))
                v_gbr = float(min(np.min(self.M @ self.tau), self._fz0_row(g_br) @ self.tau))
            else:
                v_dbr = sum(s * self._payoff(g, d_br) for s, g in zip(self.sigma, self.Gs, strict=False))
                v_gbr = sum(t * self._payoff(g_br, d) for t, d in zip(self.tau, self.Ds, strict=False))
            nashconv = max(v_dbr - v_gbr, 0.0)
            ok, worst = self.gate(g_br)
            if not ok:
                self.rejected += 1
                log(f"  PSRO it={it}: best-response G rejected by sanity gate (scale ratio {worst:.3g})")
            self.add(g_br if ok else None, d_br)
            self.solve()
            rec = {"iteration": it, "exploitability": nashconv, "meta_value": self.value,
                   "br_g_accepted": bool(ok), "br_g_scale_ratio": worst,
                   "pop_G": len(self.Gs), "pop_D": len(self.Ds),
                   "support_G": int((self.sigma > 1e-4).sum()), "support_D": int((self.tau > 1e-4).sum())}
            self.history.append(rec)
            log(f"  PSRO it={it}  exploitability={nashconv:.4f}  value={self.value:.4f}  "
                f"support G={rec['support_G']}/{len(self.Gs)} D={rec['support_D']}/{len(self.Ds)}")
        return self.mixture()
