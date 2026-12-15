"""Sanity checks for the simulator: run with `python -m tests.test_quantum`."""
import math

import torch

from qnegan.quantum import PatchQuantumGenerator, RingQuantumGenerator, apply_ry, cz_chain_signs, ry_layer, zero_state


def reference_patch(G, z):
    """Gate-by-gate reference implementation of the patch generator."""
    keep, out = 2 ** (G.n_qubits - G.n_ancilla), []
    cz = cz_chain_signs(G.n_qubits)
    for g in range(G.n_gen):
        s = zero_state(z.shape[0], G.n_qubits)
        for w in range(G.n_qubits):
            s = apply_ry(s, z[:, w], w)
        for layer in range(G.depth):
            for w in range(G.n_qubits):
                s = apply_ry(s, G.theta[g, layer, w], w)
            s = s * cz
        p = (s.flatten(1) ** 2)[:, :keep]
        p = p / p.sum(1, keepdim=True)
        out.append(p / p.max(1, keepdim=True).values)
    return torch.cat(out, 1)


def main():
    torch.manual_seed(0)
    s = apply_ry(zero_state(1, 1), torch.tensor(math.pi / 3), 0).flatten()
    assert torch.allclose(s, torch.tensor([math.cos(math.pi / 6), math.sin(math.pi / 6)]))

    a = torch.rand(8, 3)
    ref = zero_state(8, 3)
    for w in range(3):
        ref = apply_ry(ref, a[:, w], w)
    assert torch.allclose(ry_layer(zero_state(8, 3).flatten(1), a), ref.flatten(1), atol=1e-6)

    G = PatchQuantumGenerator()
    z = G.sample_latent(6)
    assert torch.allclose(G(z), reference_patch(G, z), atol=1e-5)

    R = RingQuantumGenerator()
    f = R.features(R.sample_latent(5))
    assert f.abs().max() <= 1 + 1e-5, "expectation values must lie in [-1, 1]"
    print("all simulator checks passed")


if __name__ == "__main__":
    main()
