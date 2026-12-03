import torch
from experiments.mdeq_mrbi_online import directions,candidate_step,refine


def test_directions_and_linear_inverse():
    r=torch.tensor([[1.,2.]],dtype=torch.float64)
    u=directions(r,torch.tensor([[2.,-1.]],dtype=r.dtype))
    torch.testing.assert_close(u@u.mT,5*torch.eye(2,dtype=r.dtype)[None])
    a=torch.tensor([[.8,.1],[.2,.7]],dtype=r.dtype)
    step=candidate_step(r,u,u@a.T)
    expected=torch.linalg.solve(a,r.T).T
    # Trust radius is inactive for this system; tiny ridge error remains.
    torch.testing.assert_close(step,expected,rtol=1e-3,atol=1e-3)


def test_refine_counts_and_best_evaluated_state():
    class Fake:
        calls=0
        def __call__(self,z):
            self.calls+=1
            return z*torch.tensor([[.2,.4]],dtype=z.dtype)+1
    z=torch.zeros(1,2,dtype=torch.float64)
    for scales in ((.5,),(1.,),(.5,1.)):
        f=Fake()
        y=f(z)
        proposal,best,n=refine(f,z,y,torch.tensor([[1.,2.]],dtype=z.dtype),scales)
        assert f.calls==1+2*len(scales)
        assert torch.isfinite(proposal).all()
        assert float(n)<=float((y-z).norm())
        torch.testing.assert_close(n,(best-f(best)).norm(dim=1))


def test_degenerate_direction_finite():
    r=torch.zeros(1,4)
    u=directions(r,r)
    assert torch.isfinite(candidate_step(r,u,u)).all()
