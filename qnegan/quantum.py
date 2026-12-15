"""Differentiable state-vector quantum simulator (pure PyTorch) and quantum generators.

Circuits use only RY rotations and CZ gates, so amplitudes stay real and the
simulation is exact and cheap for the 4-5 qubits used here. Autograd gives the
same gradients that the parameter-shift rule would give on hardware.

Wire 0 is the most significant bit of a basis-state index.
"""
import math

import torch
import torch.nn as nn


def zero_state(batch, n_qubits, device=None):
    s = torch.zeros(batch, 2 ** n_qubits, device=device)
    s[:, 0] = 1.0
    return s.view(batch, *([2] * n_qubits))


def apply_ry(state, theta, wire):
    """Apply RY(theta) on `wire`. state: (B, 2, ..., 2); theta: scalar or (B,)."""
    batch, n = state.shape[0], state.dim() - 1
    theta = theta.expand(batch) if theta.dim() == 0 else theta
    shape = (batch,) + (1,) * (n - 1)
    c = torch.cos(theta / 2).view(shape)
    s = torch.sin(theta / 2).view(shape)
    st = state.movedim(wire + 1, -1)
    a0, a1 = st[..., 0], st[..., 1]
    out = torch.stack([c * a0 - s * a1, s * a0 + c * a1], dim=-1)
    return out.movedim(-1, wire + 1)


def ry_layer(state, angles):
    """Apply RY(angles[:, w]) on every wire w at once.

    state: (B, 2^n) flat amplitudes; angles: (B, n). Each wire is handled by viewing the
    state as (B, 2^w, 2, 2^(n-w-1)), which avoids the transposes of a movedim-based
    version (about 10% faster) and is far cheaper than building the 2^n x 2^n unitary.
    """
    B, n = angles.shape
    c, s = torch.cos(angles / 2), torch.sin(angles / 2)
    st = state
    for w in range(n):
        st = st.reshape(B, 2 ** w, 2, 2 ** (n - w - 1))
        a0, a1 = st[:, :, 0, :], st[:, :, 1, :]
        cw, sw = c[:, w].view(B, 1, 1), s[:, w].view(B, 1, 1)
        st = torch.stack([cw * a0 - sw * a1, sw * a0 + cw * a1], dim=2)
    return st.reshape(B, -1)


def ry_product_state(angles, bits):
    """RY(angles) applied to |0...0>, in closed form: a product state.

    amplitude(b) = prod_w (cos(a_w/2) if b_w = 0 else sin(a_w/2)). bits: (2^n, n) from bit_table.
    One fused gather + product instead of a full layer of gates (saves one layer pass)."""
    cs = torch.stack([torch.cos(angles / 2), torch.sin(angles / 2)], dim=-1)        # (B, n, 2)
    idx = bits.long().T.unsqueeze(0).expand(angles.shape[0], -1, -1)                # (B, n, 2^n)
    return torch.gather(cs, 2, idx).prod(dim=1)                                    # (B, 2^n)


def bit_table(n_qubits):
    """(2^n, n) tensor with bit value of every wire for every basis state."""
    idx = torch.arange(2 ** n_qubits)
    return torch.stack([(idx >> (n_qubits - 1 - w)) & 1 for w in range(n_qubits)], dim=1).float()


def cz_chain_signs(n_qubits):
    """Diagonal of CZ(0,1) CZ(1,2) ... CZ(n-2,n-1) as a (1, 2, ..., 2) tensor."""
    bits = bit_table(n_qubits)
    parity = (bits[:, :-1] * bits[:, 1:]).sum(1)
    return (1 - 2 * (parity % 2)).view(1, *([2] * n_qubits))


class RingQuantumGenerator(nn.Module):
    """PQC generator for continuous 2-D data.

    Data re-uploading: each layer re-encodes the latent angles z, applies
    trainable RY(theta), then a CZ chain. Readout is <Z_i> and <Z_i Z_{i+1}>,
    mapped to 2-D by a linear head. Optional Gaussian shot noise mimics a
    finite number of measurements.
    """

    def __init__(self, n_qubits=4, n_layers=4, out_dim=2, shots=0):
        super().__init__()
        self.n_qubits, self.n_layers, self.shots = n_qubits, n_layers, shots
        self.latent_dim = n_qubits
        self.theta = nn.Parameter(torch.rand(n_layers, n_qubits) * 2 * math.pi)
        z = 1 - 2 * bit_table(n_qubits)                      # (2^n, n) eigenvalues of Z_i
        zz = z[:, :-1] * z[:, 1:]                            # neighbouring ZZ
        self.register_buffer("obs", torch.cat([z, zz], dim=1))
        self.register_buffer("cz", cz_chain_signs(n_qubits).flatten(1))
        self.head = nn.Linear(self.obs.shape[1], out_dim)

    def sample_latent(self, batch, device=None):
        return (torch.rand(batch, self.latent_dim, device=device) * 2 - 1) * math.pi

    def features(self, z):
        state = zero_state(z.shape[0], self.n_qubits, z.device).flatten(1)
        for layer in range(self.n_layers):
            # RY(z) then RY(theta) on the same wire == RY(z + theta): re-upload + train in one gate
            state = ry_layer(state, z + self.theta[layer]) * self.cz
        probs = state ** 2
        feats = probs @ self.obs
        if self.shots and self.shots > 0:
            std = ((1 - feats.detach() ** 2).clamp_min(0) / self.shots).sqrt()
            feats = feats + std * torch.randn_like(feats)
        return feats

    def forward(self, z):
        return self.head(self.features(z))


class PatchQuantumGenerator(nn.Module):
    """Patch quantum GAN generator (Huang et al., 2021).

    n_gen sub-circuits of n_qubits each; the first n_ancilla wires are
    post-selected on |0>, leaving 2^(n_qubits-n_ancilla) probabilities that
    become one image patch (normalised to [0, 1] by dividing by the max).
    """

    def __init__(self, n_qubits=5, n_ancilla=1, depth=6, n_gen=4, shots=0):
        super().__init__()
        self.n_qubits, self.n_ancilla, self.depth, self.n_gen = n_qubits, n_ancilla, depth, n_gen
        self.shots = shots
        self.latent_dim = n_qubits
        self.theta = nn.Parameter(torch.rand(n_gen, depth, n_qubits))
        self.register_buffer("cz", cz_chain_signs(n_qubits).flatten(1))
        self.out_dim = n_gen * 2 ** (n_qubits - n_ancilla)

    def sample_latent(self, batch, device=None):
        return torch.rand(batch, self.latent_dim, device=device) * math.pi / 2

    def forward(self, z):
        # All sub-generators are simulated together as a batch of size B * n_gen.
        B, G, n = z.shape[0], self.n_gen, self.n_qubits
        keep = 2 ** (n - self.n_ancilla)
        zz = z.unsqueeze(1).expand(B, G, n).reshape(B * G, n)
        state = ry_layer(zero_state(B * G, n, z.device).flatten(1), zz)    # encode noise
        for layer in range(self.depth):
            angles = self.theta[:, layer].unsqueeze(0).expand(B, G, n).reshape(B * G, n)
            state = ry_layer(state, angles) * self.cz
        probs = state ** 2
        if self.shots and self.shots > 0:
            std = (probs.detach() * (1 - probs.detach()) / self.shots).sqrt()
            probs = (probs + std * torch.randn_like(probs)).clamp_min(0)
        p = probs[:, :keep]                                    # post-select ancilla (wire 0) = |0>
        p = p / p.sum(1, keepdim=True).clamp_min(1e-12)
        p = p / p.max(1, keepdim=True).values.clamp_min(1e-12)
        return p.view(B, G * keep)
