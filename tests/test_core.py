"""pytest wrappers around the v1 simulator checks and the game optimisers."""
import torch

from qnegan.models import Discriminator
from qnegan.nash import METHODS, GameTrainer
from qnegan.quantum import RingQuantumGenerator
from tests.test_quantum import main as simulator_checks


def test_simulator():
    simulator_checks()


def test_every_optimiser_steps_and_changes_params():
    for method in METHODS:
        for gamma in (0.0, 0.1):
            torch.manual_seed(0)
            G, D = RingQuantumGenerator(n_qubits=3, n_layers=2), Discriminator(2, (16,))
            before = G.theta.detach().clone()
            tr = GameTrainer(G, D, method, 1e-2, 1e-3, gamma)
            st = tr.step(torch.randn(32, 2), G.sample_latent(32))
            assert set(st) == {"loss_g", "loss_d", "grad_norm2"}
            assert not torch.allclose(before, G.theta), (method, gamma)
