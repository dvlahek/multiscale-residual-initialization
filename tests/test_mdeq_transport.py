import torch
from experiments.mdeq_transport import transport_directions,transport_beta,branch_directions,controlled_solver
from experiments.mdeq_localized import localized_solver


def test_transport_exact_span():
    torch.manual_seed(7)
    dx=torch.eye(4,dtype=torch.float64)[None]
    jac=torch.randn(1,4,4,dtype=dx.dtype)
    q=torch.randn(1,4,2,dtype=dx.dtype)
    d=transport_directions(dx,jac@dx,q,ridge=1e-12)
    torch.testing.assert_close(d,jac@q,rtol=1e-9,atol=1e-9)
    r=torch.randn(1,4,dtype=dx.dtype)
    beta=transport_beta(dx,jac@dx,q,r)
    assert torch.isfinite(beta).all()
    assert ((beta>=.25)&(beta<=1.75)).all()


def test_branch_partition():
    r=torch.randn(2,8)
    q=branch_directions(r,[3,5])
    torch.testing.assert_close(q.sum(-1),r)
    assert not (q[:,:3,1]!=0).any()
    assert not (q[:,3:,0]!=0).any()


def test_controlled_budget_and_absolute_parity():
    class Fake:
        sizes=[3,5]
        def __init__(self):
            self.calls=0
        def __call__(self,z):
            self.calls+=1
            return .4*z+1
    z=torch.zeros(2,8)
    f,g=Fake(),Fake()
    state,_=controlled_solver(f,z,10,"absolute_guard")
    torch.testing.assert_close(state,localized_solver(g,z,10,"absolute"))
    assert f.calls==g.calls==10
    for policy in ("absolute_unbounded","fixed05","fixed15","transport_global","transport_branch"):
        f=Fake()
        state,stats=controlled_solver(f,z,10,policy)
        assert f.calls==10
        assert torch.isfinite(state).all()
        assert (state-(.4*state+1)).norm(dim=1).max()<.05
