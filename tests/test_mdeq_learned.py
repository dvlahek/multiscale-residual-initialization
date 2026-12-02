import torch
from experiments.mdeq_learned import Ridge, predict, initialize, METHODS


def test_channelwise_ridge():
    rng=torch.Generator().manual_seed(8)
    a=torch.randn(5,3,4,4,generator=rng)
    b=torch.randn(5,3,4,4,generator=rng)
    y=2*a-.5*b+.1
    for scalar in (False,True):
        fit=Ridge(scalar)
        fit.add([a[:2],b[:2]],y[:2])
        fit.add([a[2:],b[2:]],y[2:])
        coef=fit.finish(torch.device("cpu"),1e-8)
        torch.testing.assert_close(predict([a,b],coef,scalar),y,atol=2e-6,rtol=2e-6)


def test_initializer_counts():
    class Fake:
        def __init__(self):
            self.zero=torch.zeros(2,12)
            self.calls=0
        def __call__(self,z):
            self.calls+=1
            return .4*z+1
        def pack(self,parts):
            return torch.cat([x.flatten(1) for x in parts],1)
        def unpack(self,z):
            return [z[:,:8].reshape(2,2,2,2),z[:,8:].reshape(2,1,2,2)]
    f=Fake()
    x=f(f.zero)
    y=f(x)
    coef={}
    for name in ("scalar2","learned1","learned2"):
        coef[name]=[]
        for a,b in zip(f.unpack(x),f.unpack(y)):
            r=Ridge(name=="scalar2")
            r.add([a] if name=="learned1" else [a,b],torch.full_like(a,1/.6))
            coef[name].append(r.finish(torch.device("cpu"),.01))
    counts=(0,2,2,1,2,5,5,5,0,2)
    for name,n in zip(METHODS,counts):
        f=Fake()
        z=initialize(f,name,coef)
        assert f.calls==n and z.shape==f.zero.shape and torch.isfinite(z).all()
