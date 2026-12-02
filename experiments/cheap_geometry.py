"""Low-cost initialization under a common Anderson evaluation budget."""

import argparse
import csv
import itertools
import time
from pathlib import Path

import torch

METHODS = ("zero", "search", "gradient", "subspace", "guided_subspace")


def sync(device):
    if device.type == "cuda":
        torch.cuda.synchronize(device)


def small_solve(a, b):
    x, info = torch.linalg.solve_ex(a, b)
    good = (info == 0) & torch.isfinite(x).all(dim=(-2, -1))
    return torch.where(good[:, None, None], x, torch.zeros_like(x))


def anderson(xs, rs):
    x, r = torch.stack(xs, 1), torch.stack(rs, 1)
    gram = r @ r.mT
    eye = torch.eye(gram.shape[-1], device=x.device, dtype=x.dtype)
    w = small_solve(gram + 1e-4 * eye, torch.ones_like(gram[..., :1]))
    denom = w.sum(1, keepdim=True)
    proposal = (w / denom.clamp_min(1e-12) * (x - 0.7*r)).sum(1)
    good = (denom.flatten() > 1e-12) & torch.isfinite(proposal).all(-1) & (proposal.norm(dim=-1) <= 10*x.shape[-1]**0.5)
    return torch.where(good[:, None], proposal, xs[-1] - 0.7*rs[-1])


@torch.no_grad()
def run(method, a, b, k, budget, seed, tol):
    count, calls = 0, 0
    best = torch.full((len(b),), torch.inf, device=b.device, dtype=b.dtype)

    def f(points):
        nonlocal count, calls, best
        count += points.shape[1]
        calls += 1
        values = points - torch.tanh(points @ a.T + b[:, None])
        best = torch.minimum(best, values.norm(dim=-1).amin(dim=1))
        return values

    sync(b.device)
    start = time.perf_counter()
    z = torch.zeros_like(b)
    r = f(z[:, None])[:, 0]
    if method != "zero":
        rng = torch.Generator().manual_seed(seed)
        u = torch.randn(len(b), b.shape[-1], k, generator=rng, dtype=b.dtype).to(b.device)
        if method == "guided_subspace":
            u[..., 0] = torch.where(r.norm(dim=-1, keepdim=True) > 0, -r, u[..., 0])
        q = torch.linalg.qr(u, mode="reduced").Q
        h = 0.1 * b.shape[-1]**0.5
        candidates = z[:, None] + h * torch.cat((q.mT, -q.mT), 1)
        values = f(candidates)
        plus, minus = values.split(k, dim=1)
        if method == "search":
            idx = values.norm(dim=-1).argmin(1)
            step = candidates[torch.arange(len(z), device=z.device), idx] - z
        elif method == "gradient":
            g = (plus.square().sum(-1) - minus.square().sum(-1)) / (4*h)
            step = -(q @ g.unsqueeze(-1)).squeeze(-1)
            step = h * step / step.norm(dim=-1, keepdim=True).clamp_min(1e-12)
        else:
            g = (plus - minus).mT / (2*h)
            eye = torch.eye(k, device=b.device, dtype=b.dtype)
            w = small_solve(g.mT @ g + 0.01*eye, -g.mT @ r.unsqueeze(-1))
            step = (q @ w).squeeze(-1)
        if method != "search":
            step = step * (1.0 / step.norm(dim=-1, keepdim=True).clamp_min(1e-12)).clamp(max=1)
        trial = z + step
        rt = f(trial[:, None])[:, 0]
        accept = rt.norm(dim=-1) < r.norm(dim=-1)
        z, r = torch.where(accept[:, None], trial, z), torch.where(accept[:, None], rt, r)
    initial = r.norm(dim=-1)
    init_evals = count
    assert init_evals == (1 if method == "zero" else 2*k+2)
    xs, rs = [z], [r]
    while count < budget:
        z = anderson(xs, rs)
        r = f(z[:, None])[:, 0]
        xs, rs = (xs + [z])[-5:], (rs + [r])[-5:]
    sync(b.device)
    elapsed = time.perf_counter() - start
    assert count == budget
    return dict(init_evals=init_evals, total_evals=count, batch_calls=calls, seconds=elapsed,
                initial_residual=initial.mean().item(), best_residual=best.mean().item(),
                success=(best <= tol).double().mean().item())


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--device", default="cpu", choices=("cpu", "cuda"))
    p.add_argument("--dims", nargs="+", type=int, default=[32, 128])
    p.add_argument("--gains", nargs="+", type=float, default=[0.8, 1.3, 1.8])
    p.add_argument("--budgets", nargs="+", type=int, default=[64, 128])
    p.add_argument("--probes", nargs="+", type=int, default=[2, 4])
    p.add_argument("--seeds", type=int, default=3)
    p.add_argument("--seed-start", type=int, default=100)
    p.add_argument("--batch", type=int, default=32)
    p.add_argument("--tol", type=float, default=1e-4)
    p.add_argument("--out", type=Path, default=Path("outputs/cheap_geometry.csv"))
    args = p.parse_args()
    if min(*args.dims, *args.probes, args.batch, args.seeds) < 1 or max(args.probes) > min(args.dims) or min(args.budgets) <= 2*max(args.probes)+2 or args.tol <= 0:
        p.error("Invalid dimension, budget, probe count or tolerance")
    torch.set_num_threads(1)
    torch.set_float32_matmul_precision("highest")
    device = torch.device(args.device)
    if device.type == "cuda" and not torch.cuda.is_available():
        p.error("CUDA unavailable")
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="") as handle:
        writer = None
        for seed, d, gain, budget, k in itertools.product(range(args.seed_start, args.seed_start+args.seeds), args.dims, args.gains, args.budgets, args.probes):
            rng = torch.Generator().manual_seed(seed + 1009*d)
            a = torch.linalg.qr(torch.randn(d, d, generator=rng, dtype=torch.float64)).Q.to(device=device, dtype=torch.float32)*gain
            b = (0.25*torch.randn(args.batch, d, generator=rng, dtype=torch.float64)).to(device=device, dtype=torch.float32)
            order = METHODS[seed % len(METHODS):] + METHODS[:seed % len(METHODS)]
            if writer is None:
                for method in order:
                    run(method, a, b, k, budget, seed+8000, args.tol)
            for method in order:
                stats = run(method, a, b, k, budget, seed+8000, args.tol)
                row = dict(seed=seed, dim=d, gain=gain, budget=budget, probes=k, batch=args.batch,
                           tol=args.tol, device=args.device, torch_version=torch.__version__, method=method, **stats)
                if writer is None:
                    writer = csv.DictWriter(handle, fieldnames=row.keys())
                    writer.writeheader()
                writer.writerow(row)
            handle.flush()
            print(f"seed={seed} dim={d} gain={gain} budget={budget} probes={k}", flush=True)
    print(args.out)


if __name__ == "__main__":
    main()
