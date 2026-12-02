import torch
from experiments.mdeq_history import weights, mix, history_solver


def test_weights_and_scale():
    torch.manual_seed(2)
    a=torch.randn(3,5,8,dtype=torch.float64)
    g=a@a.mT
    w=weights(g)
    torch.testing.assert_close(w.sum(-1),torch.ones(3,dtype=w.dtype))
    torch.testing.assert_close(w,weights(g*7))


def test_history_counts_and_returned_state():
    class Fake:
        sizes=[3,5]
        calls=0
        def __call__(self,z):
            self.calls+=1
            return .4*z+1
    for policy in ("history","balanced","branch"):
        f=Fake()
        z=history_solver(f,torch.zeros(2,8),10,policy)
        assert f.calls==10
        assert torch.isfinite(z).all()
        assert (z-(.4*z+1)).norm(dim=1).max()<.01


def test_branch_agrees_for_equal_proportional_histories():
    torch.manual_seed(4)
    xs=[torch.randn(2,4) for _ in range(3)]
    fs=[x+torch.randn_like(x) for x in xs]
    xs=[torch.cat((x,2*x),dim=-1) for x in xs]
    fs=[torch.cat((x,2*x),dim=-1) for x in fs]
    torch.testing.assert_close(mix(xs,fs,[4,4],"balanced"),mix(xs,fs,[4,4],"branch"))
