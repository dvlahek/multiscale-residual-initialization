"""Conditional geometric intervention at a fixed Anderson checkpoint."""
import argparse
import csv
import itertools
import time
from pathlib import Path

import torch

METHODS = ('continue', 'reset', 'random_restart', 'probe_search', 'geometry')


def sync(device):
    if device.type == 'cuda':
        torch.cuda.synchronize(device)


class Counter:
    def __init__(self, a, b, tol):
        self.a, self.b, self.tol = a, b, tol
        self.count = 0
        self.best = torch.full((len(b),), torch.inf, device=b.device, dtype=b.dtype)
        self.hit = torch.zeros(len(b), device=b.device, dtype=torch.int64)

    def evaluate(self, points):
        r = points - torch.tanh(points @ self.a.T + self.b[:, None])
        self.count += points.shape[1]
        self.best = torch.minimum(self.best, r.norm(dim=-1).amin(dim=1))
        self.hit = torch.where((self.hit == 0) & (self.best <= self.tol), self.count, self.hit)
        return r

    def subset(self, mask):
        other = Counter(self.a, self.b[mask], self.tol)
        other.count, other.best, other.hit = self.count, self.best[mask], self.hit[mask]
        return other


def solve(a, b):
    x, info = torch.linalg.solve_ex(a, b)
    good = (info == 0) & torch.isfinite(x).all(dim=(-2, -1))
    return torch.where(good[:, None, None], x, torch.zeros_like(x))


def advance(f, xs, rs, target):
    while f.count < target:
        x, r = torch.stack(xs, 1), torch.stack(rs, 1)
        gram = r @ r.mT
        ridge = 1e-4 * gram.diagonal(dim1=-2, dim2=-1).mean(-1).clamp_min(1e-20)
        eye = torch.eye(gram.shape[-1], device=x.device, dtype=x.dtype)
        w = solve(gram + ridge[:, None, None] * eye, torch.ones_like(gram[..., :1]))
        denom = w.sum(1, keepdim=True)
        proposal = (w / denom.clamp_min(1e-20) * (x - 0.7*r)).sum(1)
        good = (denom.flatten() > 0) & torch.isfinite(proposal).all(-1) & (proposal.norm(dim=-1) <= 10*x.shape[-1]**0.5)
        z = torch.where(good[:, None], proposal, xs[-1] - 0.7*rs[-1])
        rz = f.evaluate(z[:, None])[:, 0]
        xs, rs = (xs + [z])[-5:], (rs + [rz])[-5:]
    return xs, rs


@torch.no_grad()
def run(method, a, b, directions, budget, checkpoint, tol):
    sync(b.device)
    start = time.perf_counter()
    f = Counter(a, b, tol)
    z = torch.zeros_like(b)
    xs, rs = [z], [f.evaluate(z[:, None])[:, 0]]
    xs, rs = advance(f, xs, rs, checkpoint - 8)
    before = f.best.clone()
    xs, rs = advance(f, xs, rs, checkpoint)
    stalled = (f.hit == 0) & (f.best >= 0.8 * before)
    trigger = int(stalled.sum())
    best, hit = f.best.clone(), f.hit.clone()
    accepted = 0
    for mask, policy in ((~stalled, 'continue'), (stalled, method)):
        if not bool(mask.any()):
            continue
        g = f.subset(mask)
        xx, rr = [x[mask] for x in xs], [r[mask] for r in rs]
        z, r = xx[-1], rr[-1]
        if policy == 'reset':
            xx, rr = [z], [r]
        elif policy in ('random_restart', 'probe_search', 'geometry'):
            u = directions[mask].clone()
            u[..., 0] = torch.where(r.norm(dim=-1, keepdim=True) > 0, -r, u[..., 0])
            q = torch.linalg.qr(u, mode='reduced').Q
            k = q.shape[-1]
            h = 0.1 * z.shape[-1]**0.5
            offsets = h * torch.cat((q.mT, -q.mT), 1)
            candidates = offsets if policy == 'random_restart' else z[:, None] + offsets
            values = g.evaluate(candidates)
            plus, minus = values.split(k, dim=1)
            if policy == 'geometry':
                d = (plus - minus).mT / (2*h)
                eye = torch.eye(k, device=z.device, dtype=z.dtype)
                w = solve(d.mT @ d + 0.01*eye, -d.mT @ r.unsqueeze(-1))
                step = (q @ w).squeeze(-1)
                step = step * (1.0 / step.norm(dim=-1, keepdim=True).clamp_min(1e-20)).clamp(max=1)
                trial = z + step
                rt = g.evaluate(trial[:, None])[:, 0]
                candidates = torch.cat((candidates, trial[:, None]), 1)
                values = torch.cat((values, rt[:, None]), 1)
            else:
                # Match the geometric trial cost with one additional candidate.
                trial = candidates[:, :1] + 0.5*h*q.mT[:, -1:]
                rt = g.evaluate(trial)
                candidates = torch.cat((candidates, trial), 1)
                values = torch.cat((values, rt), 1)
            norms = values.norm(dim=-1)
            ix = norms.argmin(1)
            rows = torch.arange(len(z), device=z.device)
            accept = norms[rows, ix] < r.norm(dim=-1)
            accepted += int(accept.sum())
            z = torch.where(accept[:, None], candidates[rows, ix], z)
            r = torch.where(accept[:, None], values[rows, ix], r)
            xx, rr = [z], [r]
        advance(g, xx, rr, budget)
        assert g.count == budget
        best[mask], hit[mask] = g.best, g.hit
    sync(b.device)
    return dict(triggered=trigger, accepted=accepted, total_evals=budget*len(b),
                success=(hit > 0).double().mean().item(), best_residual=best.mean().item(),
                stalled_success=int(((hit > 0) & stalled).sum()),
                evals_to_hit_or_budget=torch.where(hit > 0, hit, budget).double().mean().item(),
                seconds=time.perf_counter()-start)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--device', choices=('cpu', 'cuda'), default='cpu')
    p.add_argument('--dims', nargs='+', type=int, default=[32, 128])
    p.add_argument('--gains', nargs='+', type=float, default=[0.8, 1.3, 1.8])
    p.add_argument('--budgets', nargs='+', type=int, default=[64, 128])
    p.add_argument('--seeds', type=int, default=3)
    p.add_argument('--seed-start', type=int, default=200)
    p.add_argument('--batch', type=int, default=32)
    p.add_argument('--probes', type=int, default=2)
    p.add_argument('--checkpoint', type=int, default=24)
    p.add_argument('--tol', type=float, default=1e-4)
    p.add_argument('--out', type=Path, default=Path('outputs/adaptive_restart.csv'))
    args = p.parse_args()
    if min(*args.dims, args.seeds, args.batch, args.probes) < 1 or args.probes > min(args.dims) or args.checkpoint < 9 or min(args.budgets) <= args.checkpoint+2*args.probes+1 or args.tol <= 0:
        p.error('Invalid configuration')
    torch.set_num_threads(1)
    torch.set_float32_matmul_precision('highest')
    device = torch.device(args.device)
    if device.type == 'cuda' and not torch.cuda.is_available():
        p.error('CUDA unavailable')
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open('w', newline='') as handle:
        writer = None
        for seed, d, gain, budget in itertools.product(range(args.seed_start, args.seed_start+args.seeds), args.dims, args.gains, args.budgets):
            rng = torch.Generator().manual_seed(seed+1009*d)
            a = torch.linalg.qr(torch.randn(d,d,generator=rng,dtype=torch.float64)).Q.to(device=device,dtype=torch.float32)*gain
            b = (0.25*torch.randn(args.batch,d,generator=rng,dtype=torch.float64)).to(device=device,dtype=torch.float32)
            directions = torch.randn(args.batch,d,args.probes,generator=rng).to(device)
            order = METHODS[seed % len(METHODS):]+METHODS[:seed % len(METHODS)]
            if writer is None:
                for method in order:
                    run(method,a,b,directions,budget,args.checkpoint,args.tol)
            for method in order:
                stats = run(method,a,b,directions,budget,args.checkpoint,args.tol)
                row = dict(seed=seed,dim=d,gain=gain,budget=budget,batch=args.batch,probes=args.probes,checkpoint=args.checkpoint,tol=args.tol,device=args.device,torch_version=torch.__version__,method=method,**stats)
                if writer is None:
                    writer = csv.DictWriter(handle,fieldnames=row.keys())
                    writer.writeheader()
                writer.writerow(row)
            handle.flush()
            print(f'seed={seed} dim={d} gain={gain} budget={budget}',flush=True)
    print(args.out)


if __name__ == '__main__':
    main()
