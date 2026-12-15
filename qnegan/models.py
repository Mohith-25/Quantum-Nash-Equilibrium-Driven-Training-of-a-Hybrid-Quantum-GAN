"""Classical discriminators and classical generator baselines."""
import torch
import torch.nn as nn


def mlp(sizes, act=lambda: nn.LeakyReLU(0.2), out_act=None):
    layers = []
    for i in range(len(sizes) - 1):
        layers.append(nn.Linear(sizes[i], sizes[i + 1]))
        if i < len(sizes) - 2:
            layers.append(act())
    if out_act is not None:
        layers.append(out_act)
    return nn.Sequential(*layers)


class Discriminator(nn.Module):
    """MLP returning a logit (no sigmoid)."""

    def __init__(self, in_dim, hidden=(64, 64)):
        super().__init__()
        self.net = mlp([in_dim, *hidden, 1])

    def forward(self, x):
        return self.net(x).squeeze(-1)


class ClassicalGenerator(nn.Module):
    """Small MLP generator used as a parameter-matched classical baseline."""

    def __init__(self, latent_dim, out_dim, hidden=(8,), sigmoid=False):
        super().__init__()
        self.latent_dim = latent_dim
        self.net = mlp([latent_dim, *hidden, out_dim], act=nn.Tanh,
                       out_act=nn.Sigmoid() if sigmoid else None)

    def sample_latent(self, batch, device=None):
        return torch.randn(batch, self.latent_dim, device=device)

    def forward(self, z):
        return self.net(z)


def n_params(module):
    return sum(p.numel() for p in module.parameters() if p.requires_grad)
