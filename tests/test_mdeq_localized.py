import torch
from experiments.mdeq_localized import localized_weights, localized_solver
from experiments.mdeq_history import history_solver


def test_locality_weights():
    torch.manual_seed(31)
    x=torch.randn(3,5,8,dtype=torch.float64)
    y=x+torch.randn_like(x)
    for policy in ("absolute","local","multiscale"):
        w=localized_weights(x,y,[3,5],policy)
        assert torch.isfinite(w).all()
        torch.testing.assert_close(w.sum(-1),torch.ones(3,dtype=w.dtype))
        if policy!="absolute":
            torch.testing.assert_close(w,localized_weights(7*x,7*y,[3,5],policy))


def test_history_parity_and_recycling_calls():
    class Fake:
        sizes=[3,5]
        def __init__(self):
            self.calls=0
        def __call__(self,z):
            self.calls+=1
            return .4*z+1
    z=torch.zeros(2,8)
    f,g=Fake(),Fake()
    a=history_solver(f,z,10,"history")
    b=localized_solver(g,z,10,"history")
    torch.testing.assert_close(a,b,rtol=0,atol=0)
    assert f.calls==g.calls==10
    for policy in ("history","local","multiscale"):
        f=Fake()
        x1=f(z)
        x2=f(x1)
        state=localized_solver(f,x2,8,policy,[z,x1],[x1,x2])
        assert f.calls==10 and torch.isfinite(state).all()
        assert (state-(.4*state+1)).norm(dim=1).max()<.01
