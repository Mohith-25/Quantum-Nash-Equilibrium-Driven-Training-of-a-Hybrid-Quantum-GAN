"""Evaluation: mode coverage, sample quality, MMD and the Nash duality gap."""
import copy

import torch
import torch.nn.functional as F


def mmd_rbf(x, y, sigmas=(0.1, 0.5, 1.0, 2.0)):
    """Unbiased-ish multi-scale RBF MMD^2 (lower = closer distributions)."""
    xy = torch.cat([x, y])
    d2 = torch.cdist(xy, xy) ** 2
    k = sum(torch.exp(-d2 / (2 * s ** 2)) for s in sigmas)
    n = len(x)
    kxx, kyy, kxy = k[:n, :n], k[n:, n:], k[:n, n:]
    return (kxx.mean() + kyy.mean() - 2 * kxy.mean()).item()


def ring_metrics(samples, ring, hq_sigmas=3.0, min_frac=0.02):
    d = torch.cdist(samples, ring.modes)
    dist, nearest = d.min(1)
    hq = dist < hq_sigmas * ring.std
    counts = torch.bincount(nearest[hq], minlength=len(ring.modes)).float()
    covered = int((counts >= min_frac * len(samples)).sum())
    p = counts / counts.sum().clamp_min(1)
    kl = (p[p > 0] * torch.log(p[p > 0] * len(ring.modes))).sum().item() if hq.any() else float("nan")
    return {"modes_covered": covered, "hq_frac": hq.float().mean().item(), "mode_kl": kl}


def _value(G, D, real, z):
    """Minimax value V(G, D) = E log D(x) + E log(1 - D(G(z)))."""
    from qnegan.nash import discriminate
    d_real, d_fake = discriminate(G, D, real, z)
    return -(F.binary_cross_entropy_with_logits(d_real, torch.ones_like(d_real))
             + F.binary_cross_entropy_with_logits(d_fake, torch.zeros_like(d_fake)))


class _Frozen(torch.nn.Module):
    """Wraps pre-computed fake samples so D can be trained against a fixed G."""

    def __init__(self, fake):
        super().__init__()
        self.fake = fake

    def forward(self, z, c=None):
        return self.fake


def _n(real):
    return len(real[0]) if isinstance(real, (tuple, list)) else len(real)


def _dev(real):
    return (real[0] if isinstance(real, (tuple, list)) else real).device


def duality_gap(G, D, data, k=50, lr_g=1e-2, lr_d=1e-3, batch=256, eval_batch=2048):
    """Approximate duality gap (Grnarova et al., 2019).

    DG = max_D' V(G, D') - min_G' V(G', D) >= 0, and DG = 0 only at a Nash
    equilibrium. The inner max/min are approximated with k Adam steps on copies.
    """
    Dw, Gw = copy.deepcopy(D), copy.deepcopy(G)
    opt_d = torch.optim.Adam(Dw.parameters(), lr=lr_d, betas=(0.5, 0.999))
    opt_g = torch.optim.Adam(Gw.parameters(), lr=lr_g, betas=(0.5, 0.999))
    for _ in range(k):
        real = data.sample(batch)
        z = G.sample_latent(_n(real), device=_dev(real))
        with torch.no_grad():
            fake = G(z, real[1]) if isinstance(real, (tuple, list)) else G(z)
        loss = -_value(_Frozen(fake), Dw, real, None)
        opt_d.zero_grad(); loss.backward(); opt_d.step()

        loss = _value(Gw, D, real, Gw.sample_latent(_n(real), device=_dev(real)))
        opt_g.zero_grad(); loss.backward(); opt_g.step()

    real = data.sample(eval_batch)
    with torch.no_grad():
        z = G.sample_latent(_n(real), device=_dev(real))
        worst_for_g = _value(G, Dw, real, z).item()
        worst_for_d = _value(Gw, D, real, z).item()
    return max(worst_for_g - worst_for_d, 0.0)
