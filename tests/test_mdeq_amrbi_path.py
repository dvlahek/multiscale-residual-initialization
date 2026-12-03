import torch
from experiments.mdeq_amrbi_path import path_secant


def test_endpoint_exact_and_approximate_root():
    w=torch.tensor([[.2,.1],[.3,.4]],dtype=torch.float64)
    b=torch.tensor([1.,2.],dtype=w.dtype)
    f=lambda x:x@w.T+b
    root=torch.linalg.solve(torch.eye(2,dtype=w.dtype)-w,b)
    z=torch.tensor([[.1,.2]],dtype=w.dtype)
    r=f(z)-z
    for a in (.25,.5,1.):
        torch.testing.assert_close(path_secant(f,z,r,root-z,a),r)
    approx=root+.01
    torch.testing.assert_close(path_secant(f,z,r,approx-z,1.),r+approx-f(approx))


def test_nonlinear_path_bound():
    # F(z)=z^2-1, root=1, J Lipschitz constant 2.
    f=lambda x:x-x.square()+1
    z=torch.tensor([[.4]],dtype=torch.float64)
    d=1-z
    r=f(z)-z
    for a in (.25,.5,1.):
        y=path_secant(f,z,r,d,a)
        torch.testing.assert_close((r-y).abs(),(1-a)*d.square())
