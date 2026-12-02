"""Fixed-budget pilot on batched nonlinear tanh equilibrium systems."""

import argparse
import csv
import itertools
import time
from pathlib import Path

import torch

from mrbi.torch_geometry import initialize

METHODS = ("zero", "random_search", "residual_search", "residual_gradient",
           "geometry_single", "geometry_multi")
SCALES = (0.20, 0.10, 0.05)


class CountedResidual:
    def __init__(self, a, b):
        self.a, self.b = a, b
        self.evaluations = 0
        self.calls = 0

    def __call__(self, z):
        self.evaluations += z.shape[1]
        self.calls += 1
        return z - torch.tanh(z @ self.a.T + self.b[:, None])


def sync(device):
    if device.type == "cuda":
        torch.cuda.synchronize(device)


def choose(state, norm, candidates, values):
    norms = values.norm(dim=-1)
    best, index = norms.min(dim=1)
    candidate = candidates[torch.arange(len(state), device=state.device), index]
    accept = best < norm
    return torch.where(accept[:, None], candidate, state), torch.minimum(best, norm)


@torch.no_grad()
def run(method, a, b, k, budget, seed, tol):
    f = CountedResidual(a, b)
    z = torch.zeros_like(b)
    device = z.device
    sync(device)
    start = time.perf_counter()
    if method.startswith("geometry"):
        rng = torch.Generator(device=device).manual_seed(seed)
        probes = torch.randn(len(SCALES), *z.shape[:1], k, z.shape[1], generator=rng,
                             device=device, dtype=z.dtype)
        scales = SCALES if method == "geometry_multi" else (SCALES[-1],) * len(SCALES)
        out = initialize(f, z, scales, probes, damping=0.01, max_step=1.0)
        z, initial = out.state, out.residual_norm
    elif method != "zero":
        rng = torch.Generator(device=device).manual_seed(seed)
        initial = f(z[:, None])[:, 0].norm(dim=-1)
        for scale in SCALES:
            u = torch.randn(len(z), k, z.shape[1], generator=rng, device=device, dtype=z.dtype)
            extra = torch.randn(len(z), 1, z.shape[1], generator=rng, device=device, dtype=z.dtype)
            center = torch.zeros_like(z) if method == "random_search" else z
            candidates = center[:, None] + scale * torch.cat((u, -u), dim=1)
            values = f(candidates)
            if method == "residual_gradient":
                losses = 0.5 * values.square().sum(dim=-1)
                grad = ((losses[:, :k] - losses[:, k:])[:, :, None] * u).mean(dim=1) / (2 * scale)
                direction = grad / grad.norm(dim=-1, keepdim=True).clamp_min(torch.finfo(z.dtype).tiny)
                trial = (z - scale * z.shape[1] ** 0.5 * direction)[:, None]
            else:
                trial = center[:, None] + scale * extra
            trial_values = f(trial)
            z, initial = choose(z, initial, torch.cat((candidates, trial), dim=1),
                                torch.cat((values, trial_values), dim=1))
    else:
        initial = None
    sync(device)
    init_seconds = time.perf_counter() - start
    init_evals = f.evaluations
    expected = 0 if method == "zero" else 1 + len(SCALES) * (2 * k + 1)
    assert init_evals == expected and budget > init_evals
    best = initial
    for _ in range(budget - init_evals):
        residual = f(z[:, None])[:, 0]
        norm = residual.norm(dim=-1)
        if initial is None:
            initial = norm
        best = norm if best is None else torch.minimum(best, norm)
        z = z - 0.7 * residual
    sync(device)
    total_seconds = time.perf_counter() - start
    assert f.evaluations == budget
    return dict(init_evals=init_evals, total_evals=f.evaluations, batch_calls=f.calls,
                init_seconds=init_seconds, total_seconds=total_seconds,
                init_residual=initial.mean().item(), best_residual=best.mean().item(),
                success=(best <= tol).double().mean().item())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--device", default="cpu", choices=("cpu", "cuda"))
    parser.add_argument("--dtype", default="float32", choices=("float32", "float64"))
    parser.add_argument("--dims", nargs="+", type=int, default=[32, 128, 256])
    parser.add_argument("--gains", nargs="+", type=float, default=[0.8, 1.3, 1.8])
    parser.add_argument("--budgets", nargs="+", type=int, default=[64, 128])
    parser.add_argument("--seeds", type=int, default=3)
    parser.add_argument("--batch", type=int, default=32)
    parser.add_argument("--probes", type=int, default=8)
    parser.add_argument("--tol", type=float, default=1e-4)
    parser.add_argument("--out", type=Path, default=Path("outputs/matched_budget.csv"))
    args = parser.parse_args()
    if min(*args.dims, args.seeds, args.batch, args.probes) < 1 or min(args.budgets) <= 1 + len(SCALES)*(2*args.probes+1):
        parser.error("Positive dimensions and a budget larger than initialization cost required")
    torch.set_num_threads(1)
    torch.set_float32_matmul_precision("highest")
    device, dtype = torch.device(args.device), getattr(torch, args.dtype)
    if device.type == "cuda" and not torch.cuda.is_available():
        parser.error("CUDA unavailable")
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="") as handle:
        writer = None
        for seed, d, gain, budget in itertools.product(range(args.seeds), args.dims, args.gains, args.budgets):
            rng = torch.Generator().manual_seed(seed + 1009*d)
            a = torch.linalg.qr(torch.randn(d, d, generator=rng, dtype=torch.float64)).Q.to(device=device, dtype=dtype) * gain
            b = (0.25 * torch.randn(args.batch, d, generator=rng, dtype=torch.float64)).to(device=device, dtype=dtype)
            order = METHODS[seed % len(METHODS):] + METHODS[:seed % len(METHODS)]
            if writer is None:
                for method in order:
                    run(method, a, b, args.probes, budget, seed + 8000, args.tol)
            for method in order:
                stats = run(method, a, b, args.probes, budget, seed + 8000, args.tol)
                row = dict(seed=seed, dim=d, gain=gain, budget=budget, batch=args.batch,
                           probes=args.probes, tol=args.tol, dtype=args.dtype, device=args.device,
                           torch_version=torch.__version__, method=method, **stats)
                if writer is None:
                    writer = csv.DictWriter(handle, fieldnames=row.keys())
                    writer.writeheader()
                writer.writerow(row)
            handle.flush()
            print(f"seed={seed} dim={d} gain={gain} budget={budget}", flush=True)
    print(args.out)


if __name__ == "__main__":
    main()
