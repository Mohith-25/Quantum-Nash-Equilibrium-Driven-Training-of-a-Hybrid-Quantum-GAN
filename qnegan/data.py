"""Datasets: 8-Gaussian ring (mode-collapse benchmark) and 8x8 UCI digits."""
import math

import torch


class RingData:
    def __init__(self, n_modes=8, radius=1.0, std=0.05):
        angles = torch.arange(n_modes) * 2 * math.pi / n_modes
        self.modes = torch.stack([radius * torch.cos(angles), radius * torch.sin(angles)], 1)
        self.std = std
        self.dim = 2

    def sample(self, batch, generator=None):
        idx = torch.randint(len(self.modes), (batch,), generator=generator)
        return self.modes[idx] + self.std * torch.randn(batch, 2, generator=generator)


class DigitsData:
    """sklearn's 8x8 digits scaled to [0, 1]; `digit=None` keeps all classes."""

    def __init__(self, digit=0):
        from sklearn.datasets import load_digits
        d = load_digits()
        x = torch.tensor(d.data, dtype=torch.float32) / 16.0
        if digit is not None:
            x = x[torch.tensor(d.target) == digit]
        self.x = x
        self.dim = 64

    def sample(self, batch, generator=None):
        idx = torch.randint(len(self.x), (batch,), generator=generator)
        return self.x[idx]
