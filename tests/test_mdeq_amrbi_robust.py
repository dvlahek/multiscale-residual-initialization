import torch
from experiments.mdeq_amrbi_robust import corrupt, normalize


def test_corruptions():
    x=torch.rand(2,3,32,32)
    for c in ("clean","noise","contrast","blur"):
        y=corrupt(x,c,42)
        assert y.shape==x.shape and torch.isfinite(y).all()
        assert y.min()>=0 and y.max()<=1
        torch.testing.assert_close(y,corrupt(x,c,42))
    torch.testing.assert_close(corrupt(x,"clean",42),x)
    torch.testing.assert_close(corrupt(torch.ones_like(x),"blur",42),torch.ones_like(x))
    assert normalize(x).shape==x.shape
