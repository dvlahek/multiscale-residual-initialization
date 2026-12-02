import pytest

torch = pytest.importorskip("torch")
from mrbi.torch_geometry import gaussian_geometry, ridge_correction, initialize


@pytest.fixture(params=["cpu", pytest.param("cuda", marks=pytest.mark.skipif(not torch.cuda.is_available(), reason="CUDA unavailable"))])
def device(request):
    return request.param


@pytest.mark.parametrize("d,k", [(9, 3), (3, 9), (5, 5)])
def test_factorization(device, d, k):
    rng = torch.Generator().manual_seed(7)
    def rand(*shape):
        return torch.randn(*shape, generator=rng, dtype=torch.float64).to(device)
    a, p, z, u = rand(2, d, d), rand(2, d), rand(2, d), rand(2, k, d)
    def f(x):
        return x @ a.mT + p[:, None]
    g = gaussian_geometry(f, z, 0.2, u)
    dense = a @ u.mT @ u / k
    torch.testing.assert_close(g.dense(), dense, atol=1e-11, rtol=1e-11)
    torch.testing.assert_close(g.diagonal, dense.diagonal(dim1=-2, dim2=-1), atol=1e-11, rtol=1e-11)
    mean = f(z[:, None])[:, 0]
    mu = 0.03
    ref = torch.linalg.solve(dense.mT @ dense + mu * torch.eye(d, dtype=z.dtype, device=device), -(dense.mT @ mean.unsqueeze(-1))).squeeze(-1)
    step, defect = ridge_correction(g, mu)
    torch.testing.assert_close(step, ref, atol=1e-9, rtol=1e-9)
    torch.testing.assert_close(defect, mean + (dense @ ref.unsqueeze(-1)).squeeze(-1), atol=1e-9, rtol=1e-9)


def test_safeguard_and_counts(device):
    dtype = torch.float64
    z = torch.zeros(2, 2, dtype=dtype, device=device)
    a = torch.stack((torch.eye(2), torch.ones(2, 2))).to(device=device, dtype=dtype)
    p = torch.tensor([[1., -1.], [1., -1.]], device=device, dtype=dtype)
    probes = (2**0.5 * torch.eye(2, dtype=dtype, device=device)).expand(2, 2, 2, 2)
    calls = []
    def f(x):
        calls.append(x.shape[1])
        return x @ a.mT + p[:, None]
    out = initialize(f, z, (0.2, 0.05), probes, 1e-4, 10.)
    assert out.evaluations == sum(calls) == 11
    assert out.batch_calls == len(calls) == 5
    assert out.residual_norm[0] < 1e-6
    torch.testing.assert_close(out.residual_norm[1], p[1].norm())
    assert not out.accepted[1].any()


def test_nonlinear_safeguard(device):
    z = torch.tensor([[0.7, -0.5], [0.2, 0.1]], device=device)
    probes = torch.randn(3, 2, 8, 2, generator=torch.Generator().manual_seed(2)).to(device)
    def f(x):
        return x - torch.tanh(1.8 * x + 0.1)
    out = initialize(f, z, (0.3, 0.1, 0.03), probes, 0.01, 0.5)
    assert torch.all(out.residual_norm <= f(z).norm(dim=-1))
    assert out.evaluations == 52
