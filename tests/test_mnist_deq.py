import pytest
import torch
from experiments.mnist_deq import Equilibrium, Model, solve, train_epoch, benchmark, METHODS


def test_implicit_gradient():
    torch.manual_seed(4)
    w = (torch.randn(4,4,dtype=torch.float64)*0.1).requires_grad_()
    b = torch.randn(3,4,dtype=torch.float64,requires_grad=True)
    grad = torch.randn_like(b)
    z = torch.zeros_like(b)
    for _ in range(100):
        z = torch.tanh(z @ w.T+b)
    reference = torch.autograd.grad((grad*z).sum(),(w,b))
    out = Equilibrium.apply(z.detach(),w,b)
    actual = torch.autograd.grad((grad*out).sum(),(w,b))
    for a,c in zip(actual,reference):
        torch.testing.assert_close(a,c,atol=1e-10,rtol=1e-10)


@pytest.mark.parametrize("device", ["cpu", pytest.param("cuda", marks=pytest.mark.skipif(not torch.cuda.is_available(), reason="CUDA unavailable"))])
def test_training_and_budget(tmp_path, device):
    torch.manual_seed(1)
    model = Model(8,.85).to(device)
    x,y = torch.randn(8,1,28,28).to(device),(torch.arange(8)%10).to(device)
    before = model.encoder[1].weight.detach().clone()
    opt = torch.optim.Adam(model.parameters(),lr=1e-3)
    stats = train_epoch(model,[(x,y)],opt,torch.device(device),100,1e-5)
    assert stats['success']==1
    assert not torch.equal(before,model.encoder[1].weight)
    b,w = model.encoder(x),model.weight_matrix()
    directions = torch.randn(2,8,8,2).to(device)
    for method in METHODS:
        out,n = solve(w,b,16,1e-4,method,directions)
        assert out.count == 16
        assert n == (1 if method=='zero' else 11)
        torch.testing.assert_close((out.state-torch.tanh(out.state@w.T+b)).norm(dim=-1)/8**.5,out.best)
    path=tmp_path/'eval.csv'
    benchmark(model,[(x,y)],torch.device(device),[16],1e-4,2,0,path)
    assert len(path.read_text().splitlines())==1+8*len(METHODS)
