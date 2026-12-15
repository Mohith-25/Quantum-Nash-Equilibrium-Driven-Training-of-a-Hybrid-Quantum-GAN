"""Nash-equilibrium-seeking optimisers for the two-player GAN game.

The game vector field is xi = (grad_theta L_G, grad_phi L_D). Methods:
  simgd      simultaneous gradient descent (both players at once)
  altgd      alternating: D steps, then G steps against the new D
  optimistic optimistic GD: use 2*xi_t - xi_{t-1}  (Daskalakis et al. 2018)
  extragrad  extragradient: look-ahead step, update with look-ahead gradient
             (Korpelevich 1976; Gidel et al. 2019, ExtraAdam variant)
Any method can add consensus optimisation (Mescheder et al. 2017):
  xi <- xi + gamma * grad( 0.5 * ||xi||^2 )
which needs one Hessian-vector product (cheap for a quantum generator).
"""
import torch
import torch.nn.functional as F

METHODS = ("simgd", "altgd", "optimistic", "extragrad")

# Optimizer registry (v4). Each name maps to (update rule, consensus weight). "qne" is the project's
# Nash-seeking optimiser: extragradient with consensus. None = take gamma from the config (default 0.1).
OPTIMIZERS = {
    "alt_gda": ("altgd", 0.0),
    "sim_gda": ("simgd", 0.0),
    "optimistic": ("optimistic", 0.0),
    "extragradient": ("extragrad", 0.0),
    "qne": ("extragrad", None),
}
DEFAULT_QNE_GAMMA = 0.1


def resolve_optimizer(name, gamma=None):
    """Registry name (or a v3 rule name) -> (update rule, consensus gamma).

    Registry names fix gamma (0 for the plain methods); v3 rule names keep the configured gamma,
    so `extragrad` with gamma=0.1 is the same optimiser as `qne`."""
    if name in OPTIMIZERS:
        rule, g = OPTIMIZERS[name]
        if g is None:
            g = gamma if gamma else DEFAULT_QNE_GAMMA
        return rule, float(g)
    if name in METHODS:
        return name, float(gamma or 0.0)
    raise ValueError(f"unknown optimizer {name!r}; choose from {sorted(OPTIMIZERS)} (or {METHODS})")


def optimizer_label(name, gamma=None):
    """Canonical registry name for any (method, gamma) pair, e.g. ('extragrad', 0.1) -> 'qne'."""
    rule, g = resolve_optimizer(name, gamma)
    if rule == "extragrad" and g > 0:
        return "qne"
    return {v[0]: k for k, v in OPTIMIZERS.items() if v[1] == 0.0}[rule]


def discriminate(G, D, real, z):
    """Return (D(real), D(G(z))). `real` is a tensor, or an (x, c) tuple for conditional GANs."""
    if isinstance(real, (tuple, list)):
        x, c = real
        return D(x, c), D(G(z, c), c)
    return D(real), D(G(z))


def gan_losses(G, D, real, z):
    """Non-saturating GAN losses (logits)."""
    d_real, d_fake = discriminate(G, D, real, z)
    loss_d = (F.binary_cross_entropy_with_logits(d_real, torch.ones_like(d_real))
              + F.binary_cross_entropy_with_logits(d_fake, torch.zeros_like(d_fake)))
    loss_g = F.binary_cross_entropy_with_logits(d_fake, torch.ones_like(d_fake))
    return loss_g, loss_d


class GameTrainer:
    def __init__(self, G, D, method="simgd", lr_g=1e-2, lr_d=1e-3, gamma=0.0,
                 betas=(0.5, 0.999), grad_clip=0.0):
        method, gamma = resolve_optimizer(method, gamma)
        self.G, self.D, self.method, self.gamma = G, D, method, gamma
        self.grad_clip = grad_clip
        self.pG = [p for p in G.parameters() if p.requires_grad]
        self.pD = [p for p in D.parameters() if p.requires_grad]
        self.optG = torch.optim.Adam(self.pG, lr=lr_g, betas=betas)
        self.optD = torch.optim.Adam(self.pD, lr=lr_d, betas=betas)
        self._prev = None  # previous gradients for optimistic GD

    # ---- game vector field --------------------------------------------------
    def game_field(self, real, z):
        loss_g, loss_d = gan_losses(self.G, self.D, real, z)
        cg = self.gamma > 0
        gG = torch.autograd.grad(loss_g, self.pG, create_graph=cg, retain_graph=True)
        gD = torch.autograd.grad(loss_d, self.pD, create_graph=cg, retain_graph=cg)
        sq = sum((g ** 2).sum() for g in gG + gD)
        if cg:
            reg = torch.autograd.grad(0.5 * sq, self.pG + self.pD)
            gG = [g.detach() + self.gamma * r for g, r in zip(gG, reg[:len(gG)], strict=False)]
            gD = [g.detach() + self.gamma * r for g, r in zip(gD, reg[len(gG):], strict=False)]
        else:
            gG, gD = [g.detach() for g in gG], [g.detach() for g in gD]
        stats = {"loss_g": loss_g.item(), "loss_d": loss_d.item(), "grad_norm2": sq.item()}
        return gG, gD, stats

    def _apply(self, opt, params, grads):
        if self.grad_clip and self.grad_clip > 0:            # clip each player's field separately
            norm = torch.sqrt(sum((g ** 2).sum() for g in grads))
            scale = torch.clamp(self.grad_clip / (norm + 1e-12), max=1.0)
            grads = [g * scale for g in grads]
        for p, g in zip(params, grads, strict=False):
            p.grad = g.clone()
        opt.step()
        opt.zero_grad(set_to_none=True)

    # ---- cheap save / restore of parameters and Adam state (extragradient) ---
    @staticmethod
    def _snapshot(opt, params):
        state = {id(p): {k: (v.clone() if torch.is_tensor(v) else v) for k, v in opt.state[p].items()}
                 for p in params if p in opt.state}
        return [p.detach().clone() for p in params], state

    @staticmethod
    def _restore(opt, params, snap):
        values, state = snap
        with torch.no_grad():
            for p, v in zip(params, values, strict=False):
                p.copy_(v)
        for p in params:
            saved = state.get(id(p))
            if saved is None:
                opt.state.pop(p, None)
                continue
            cur = opt.state[p]
            for k, v in saved.items():
                if torch.is_tensor(v) and k in cur and torch.is_tensor(cur[k]):
                    cur[k].copy_(v)
                else:
                    cur[k] = v

    # ---- one training step --------------------------------------------------
    def step(self, real, z):
        if self.method == "simgd":
            gG, gD, st = self.game_field(real, z)
            self._apply(self.optD, self.pD, gD)
            self._apply(self.optG, self.pG, gG)

        elif self.method == "altgd":
            _, gD, st = self.game_field(real, z)
            self._apply(self.optD, self.pD, gD)
            gG, _, _ = self.game_field(real, z)
            self._apply(self.optG, self.pG, gG)

        elif self.method == "optimistic":
            gG, gD, st = self.game_field(real, z)
            if self._prev is None:
                self._prev = (gG, gD)
            pG, pD = self._prev
            self._apply(self.optD, self.pD, [2 * g - h for g, h in zip(gD, pD, strict=False)])
            self._apply(self.optG, self.pG, [2 * g - h for g, h in zip(gG, pG, strict=False)])
            self._prev = (gG, gD)

        elif self.method == "extragrad":
            snapG, snapD = self._snapshot(self.optG, self.pG), self._snapshot(self.optD, self.pD)
            gG, gD, st = self.game_field(real, z)          # gradient at w
            self._apply(self.optD, self.pD, gD)              # extrapolate to w_1/2
            self._apply(self.optG, self.pG, gG)
            gG2, gD2, _ = self.game_field(real, z)          # gradient at w_1/2
            self._restore(self.optG, self.pG, snapG)         # go back to w (params + Adam moments)
            self._restore(self.optD, self.pD, snapD)
            self._apply(self.optD, self.pD, gD2)             # real update with look-ahead grads
            self._apply(self.optG, self.pG, gG2)
        return st
