"""Device and thread selection shared by training, evaluation and serving."""
import os

import torch


def resolve_device(name="auto"):
    """'auto' -> cuda, then mps, then cpu. Any explicit torch device string is passed through."""
    if name in (None, "", "auto"):
        if torch.cuda.is_available():
            return torch.device("cuda")
        if getattr(torch.backends, "mps", None) is not None and torch.backends.mps.is_available():
            return torch.device("mps")
        return torch.device("cpu")
    return torch.device(name)


def configure_threads(n=0):
    """n > 0 pins torch intra-op threads (useful when several runs share a machine)."""
    n = int(n or os.environ.get("QNE_THREADS", 0) or 0)
    if n > 0:
        torch.set_num_threads(n)
    return torch.get_num_threads()


def describe(device):
    if device.type == "cuda":
        return f"cuda ({torch.cuda.get_device_name(device)})"
    return device.type
