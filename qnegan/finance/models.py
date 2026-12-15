"""Conditional generators / discriminator for market-scenario generation.

HybridQuantumGenerator: a parameterised quantum circuit acts as a learned
*latent prior*. Latent angles z and the market condition c are re-uploaded each
layer; the measured <Z_i>, <Z_i Z_i+1> features (plus c) go through a classical
MLP head that outputs the scaled return vector. This is how hybrid QGANs scale
past toy dimensions (quantum prior + classical decoder).

ClassicalGenerator: the *identical* head fed with Gaussian noise of the same
dimension -- the ablation that isolates the contribution of the quantum circuit.

SurrogateGenerator (experiment E1): a classical stand-in for the circuit with the same
latent geometry -- uniform angles on [-pi, pi], read out through bounded periodic
features [cos a, sin a] -- but no entangling circuit. Comparing it with the quantum
generator separates "quantum" from "bounded, periodic latent".

cond_route (experiment E2): "circuit" (the v4 default) adds a learned projection of the
condition to the rotation angles, so a far-out-of-range stress condition wraps around in
angle space; "head" feeds the condition to the classical head only; "bounded" keeps it in the
angles but squashes each offset to (pi/2) * tanh(u / (pi/2)): identical to "circuit" near zero, and
the offsets span less than a full period, so no two conditions can alias to the same angle.
"""
import math

import torch
import torch.nn as nn

from qnegan.quantum import bit_table, cz_chain_signs, ry_layer, ry_product_state


def head_mlp(in_dim, hidden, out_dim):
    return nn.Sequential(nn.Linear(in_dim, hidden), nn.LeakyReLU(0.2),
                         nn.Linear(hidden, hidden), nn.LeakyReLU(0.2),
                         nn.Linear(hidden, out_dim))


COND_ROUTES = ("circuit", "head", "bounded")
COND_BOUND = math.pi / 2


def _cond_offsets(module, c):
    """Rotation offsets from the condition (None for the head route)."""
    proj = getattr(module, "cond_proj", None)
    if proj is None:
        return None
    u = proj(c)
    if getattr(module, "cond_route", "circuit") == "bounded":
        u = COND_BOUND * torch.tanh(u / COND_BOUND)
    return u


def _cond_projection(cond_dim, n_angles, route):
    """Condition -> rotation offsets, or None when the condition only reaches the head."""
    if route not in COND_ROUTES:
        raise ValueError(f"cond_route must be one of {COND_ROUTES}, got {route!r}")
    if route == "head":
        return None
    proj = nn.Linear(cond_dim, n_angles)
    nn.init.normal_(proj.weight, std=0.1)
    nn.init.zeros_(proj.bias)
    return proj


class HybridQuantumGenerator(nn.Module):
    def __init__(self, out_dim, cond_dim, n_qubits=6, n_layers=4, head_hidden=64,
                 shots=0, noise_p=0.0, cond_route="circuit"):
        super().__init__()
        self.n_qubits, self.n_layers, self.shots, self.noise_p = n_qubits, n_layers, shots, noise_p
        self.latent_dim = n_qubits
        self.cond_route = cond_route
        self.theta = nn.Parameter(torch.rand(n_layers, n_qubits) * 2 * math.pi)
        self.cond_proj = _cond_projection(cond_dim, n_layers * n_qubits, cond_route)
        z = 1 - 2 * bit_table(n_qubits)
        self.register_buffer("obs", torch.cat([z, z[:, :-1] * z[:, 1:]], dim=1))
        self.register_buffer("cz", cz_chain_signs(n_qubits).flatten(1))
        self.register_buffer("bits", bit_table(n_qubits), persistent=False)
        self.feat_dim = self.obs.shape[1]
        self.head = head_mlp(self.feat_dim + cond_dim, head_hidden, out_dim)

    def sample_latent(self, batch, device=None):
        return (torch.rand(batch, self.latent_dim, device=device) * 2 - 1) * math.pi

    def quantum_features(self, z, c):
        offsets = _cond_offsets(self, c)
        if offsets is None:     # cond_route = "head": no condition in the circuit
            offsets = z.new_zeros(z.shape[0], self.n_layers, self.n_qubits)
        else:
            offsets = offsets.view(-1, self.n_layers, self.n_qubits)
        # first layer acts on |0...0>: closed-form product state, then the remaining layers gate by gate
        bits = getattr(self, "bits", None)          # absent on models pickled before v3.0
        if bits is None:
            bits = bit_table(self.n_qubits).to(z.device)
        state = ry_product_state(z + self.theta[0] + offsets[:, 0], bits) * self.cz
        for layer in range(1, self.n_layers):
            state = ry_layer(state, z + self.theta[layer] + offsets[:, layer]) * self.cz
        feats = (state ** 2) @ self.obs
        if self.noise_p > 0:   # global depolarising channel shrinks Pauli expectations
            feats = feats * (1 - self.noise_p) ** self.n_layers
        if self.shots > 0:     # finite-shot estimate of each expectation value
            std = ((1 - feats.detach() ** 2).clamp_min(0) / self.shots).sqrt()
            feats = feats + std * torch.randn_like(feats)
        return feats

    def forward(self, z, c):
        return self.head(torch.cat([self.quantum_features(z, c), c], dim=1))


class ClassicalGenerator(nn.Module):
    def __init__(self, out_dim, cond_dim, latent_dim=11, head_hidden=64):
        super().__init__()
        self.latent_dim = latent_dim
        self.head = head_mlp(latent_dim + cond_dim, head_hidden, out_dim)

    def sample_latent(self, batch, device=None):
        return torch.randn(batch, self.latent_dim, device=device)

    def forward(self, z, c):
        return self.head(torch.cat([z, c], dim=1))


class SurrogateGenerator(nn.Module):
    """Classical surrogate of the circuit (E1): bounded, periodic latent without entanglement.

    Angles a = z + theta (+ condition offsets when cond_route = "circuit"), z uniform on
    [-pi, pi]; features [cos a, sin a] (2n values in [-1, 1], close to the circuit's 2n - 1);
    then the same head as every other generator."""

    def __init__(self, out_dim, cond_dim, n_angles=6, head_hidden=64, cond_route="circuit"):
        super().__init__()
        self.latent_dim, self.cond_route = n_angles, cond_route
        self.theta = nn.Parameter(torch.rand(n_angles) * 2 * math.pi)
        self.cond_proj = _cond_projection(cond_dim, n_angles, cond_route)
        self.feat_dim = 2 * n_angles
        self.head = head_mlp(self.feat_dim + cond_dim, head_hidden, out_dim)

    def sample_latent(self, batch, device=None):
        return (torch.rand(batch, self.latent_dim, device=device) * 2 - 1) * math.pi

    def features(self, z, c):
        a = z + self.theta
        offsets = _cond_offsets(self, c)
        if offsets is not None:
            a = a + offsets
        return torch.cat([torch.cos(a), torch.sin(a)], dim=1)

    def forward(self, z, c):
        return self.head(torch.cat([self.features(z, c), c], dim=1))


class ConditionalDiscriminator(nn.Module):
    """MLP critic on [r, c]. Spectral normalisation (Miyato et al. 2018) bounds its
    Lipschitz constant, which keeps the game well-conditioned for the generator."""

    def __init__(self, in_dim, cond_dim, hidden=(128, 128), spectral_norm=True):
        super().__init__()
        sn = nn.utils.parametrizations.spectral_norm if spectral_norm else (lambda m: m)
        layers, d = [], in_dim + cond_dim
        for h in hidden:
            layers += [sn(nn.Linear(d, h)), nn.LeakyReLU(0.2)]
            d = h
        layers.append(sn(nn.Linear(d, 1)))
        self.net = nn.Sequential(*layers)

    def forward(self, x, c):
        return self.net(torch.cat([x, c], dim=1)).squeeze(-1)


def count_params(module):
    return sum(p.numel() for p in module.parameters() if p.requires_grad)


def quantum_param_count(out_dim, cond_dim, n_qubits, n_layers, head_hidden):
    return count_params(HybridQuantumGenerator(out_dim, cond_dim, n_qubits, n_layers, head_hidden))


def matched_head_width(out_dim, cond_dim, latent_dim, target):
    """Head width h whose classical generator has the parameter count closest to `target`."""
    n = lambda h: (latent_dim + cond_dim) * h + h + h * h + h + h * out_dim + out_dim
    return min(range(4, 1025), key=lambda h: abs(n(h) - target))


def build_generator(m, out_dim, cond_dim):
    """Generator factory. quantum: n_qubits in {6, 8, ...}; surrogate: n_qubits uniform angles;
    classical: latent size `latent_dim`
    (default 2 * n_qubits - 1, the width of the quantum feature vector). With match_params the
    classical head width is chosen so the parameter count matches the quantum generator with the
    same n_qubits / n_layers / head_hidden."""
    route = m.get("cond_route", "circuit")
    if m["generator"] == "quantum":
        return HybridQuantumGenerator(out_dim, cond_dim, m["n_qubits"], m["n_layers"],
                                      m["head_hidden"], m.get("shots", 0), m.get("noise_p", 0.0), route)
    if m["generator"] == "surrogate":
        return SurrogateGenerator(out_dim, cond_dim, m["n_qubits"], m["head_hidden"], route)
    latent = m.get("latent_dim") or 2 * m["n_qubits"] - 1
    hidden = m["head_hidden"]
    if m.get("match_params"):
        target = quantum_param_count(out_dim, cond_dim, m["n_qubits"], m["n_layers"], m["head_hidden"])
        hidden = matched_head_width(out_dim, cond_dim, latent, target)
    return ClassicalGenerator(out_dim, cond_dim, latent_dim=latent, head_hidden=hidden)


def build_models(cfg, data):
    m = cfg["model"]
    G = build_generator(m, data.dim, data.cond_dim)
    D = ConditionalDiscriminator(data.dim, data.cond_dim, tuple(m["disc_hidden"]),
                                 spectral_norm=m.get("spectral_norm", True))
    return G, D


def standardize_scenarios(x, eps=1e-8):
    """(T, n, d) scaled innovations -> zero mean, unit sd per condition row and asset (over the n draws).

    GARCH-filtered innovations have conditional mean ~0 and sd ~1 by construction; the generator then only
    contributes the shape and dependence of the draws, and the vol filter alone sets location and scale."""
    mu = x.mean(1, keepdim=True)
    sd = x.std(1, keepdim=True)
    return (x - mu) / sd.clamp_min(eps)


def _member_counts(weights, n, min_count=2):
    """Largest-remainder split of n draws over mixture members; members that would get fewer than
    min_count draws (too few to standardise) are dropped and their share goes to the others."""
    w = torch.as_tensor(weights, dtype=torch.float64).clamp_min(0)
    keep = w > 0
    while True:
        p = torch.where(keep, w, torch.zeros_like(w))
        raw = p / p.sum() * n
        counts = raw.floor().long()
        rest = n - int(counts.sum())
        if rest:
            counts[torch.argsort(raw - counts, descending=True)[:rest]] += 1
        if not (keep & (counts < min_count)).any() or int(keep.sum()) == 1:
            return counts * keep
        keep[torch.where(keep, w, torch.full_like(w, float("inf"))).argmin()] = False   # drop the lightest


@torch.no_grad()
def generate(G, c, n_per_cond, chunk=None, standardize=False):
    """Draw n_per_cond scenarios for every condition row. c: (T, k) -> (T, n, d) on the CPU.

    Runs on whatever device G lives on; chunks keep memory bounded (larger on GPU).
    standardize: see standardize_scenarios (risk.standardize in the config). For a PSRO mixture
    (a module with .gens and .weights) each member is standardised on its own before mixing, with
    stratified member counts, so one member with a far-off scale cannot dominate the pooled moments."""
    if standardize and hasattr(G, "gens"):
        counts = _member_counts(G.weights.cpu(), n_per_cond)
        parts = [generate(g, c, int(k), chunk, standardize=True) for g, k in zip(G.gens, counts, strict=False) if k > 0]
        x = torch.cat(parts, dim=1)
        perm = torch.argsort(torch.rand(x.shape[0], x.shape[1]), dim=1)   # members in random order per day
        return torch.gather(x, 1, perm.unsqueeze(-1).expand_as(x))
    dev = next(G.parameters()).device
    chunk = chunk or (1_000_000 if dev.type == "cuda" else 200_000)
    T = c.shape[0]
    cc = c.to(dev).repeat_interleave(n_per_cond, dim=0)
    out = []
    for i in range(0, len(cc), chunk):
        part = cc[i:i + chunk]
        out.append(G(G.sample_latent(len(part), device=dev), part).cpu())
    x = torch.cat(out).view(T, n_per_cond, -1)
    return standardize_scenarios(x) if standardize else x
