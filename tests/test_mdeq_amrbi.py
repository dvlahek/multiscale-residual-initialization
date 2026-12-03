import torch
from experiments.mdeq_amrbi import Moments, fit_operator, secant


def test_secant_sign_and_exact_linear_map():
    torch.manual_seed(1)
    w=torch.tensor([[.2,.3],[-.1,.4]],dtype=torch.float64)
    z=torch.randn(3,2,dtype=torch.float64)
    u=torch.randn_like(z)
    f=lambda x:x@w.T+1
    torch.testing.assert_close(secant(f,z,u,.1),u@(torch.eye(2,dtype=w.dtype)-w).T)


def test_geometry_fit_and_zero_intercept():
    torch.manual_seed(2)
    a=torch.tensor([[.7,.1],[.2,.9]],dtype=torch.float64)
    u=torch.randn(16,2,2,2,dtype=torch.float64)
    y=torch.einsum("ij,bjhw->bihw",a,u)
    b=Moments()
    b.add([y],u)
    c=fit_operator(b,b,1,ridge=1e-10)
    torch.testing.assert_close(c[:-1].double(),torch.linalg.inv(a).T,atol=1e-6,rtol=1e-6)
    assert torch.count_nonzero(c[-1])==0
    c0=fit_operator(b,None,0)
    c1=fit_operator(b,b,0)
    torch.testing.assert_close(c0,c1)


def test_moment_merge():
    torch.manual_seed(3)
    x=torch.randn(4,3,2,2)
    y=torch.randn(4,2,2,2)
    a,b=Moments(),Moments()
    a.add([x],y)
    b.merge(Moments.compute([x[:2]],y[:2]))
    b.merge(Moments.compute([x[2:]],y[2:]))
    torch.testing.assert_close(a.gram,b.gram)
    torch.testing.assert_close(a.cross,b.cross)
    assert a.rows==b.rows
