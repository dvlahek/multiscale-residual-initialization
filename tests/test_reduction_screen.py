import torch
from experiments.reduction_screen import paired_screen,direction,beta_fit,RMS,SCALES

def test_affine_exact_with_reference_defect():
    torch.manual_seed(1)
    z=torch.randn(5,4,dtype=torch.float64)
    u=torch.randn_like(z)
    d=torch.randn_like(z)
    j=torch.randn(4,4,dtype=z.dtype)
    c=torch.randn_like(j)
    r=torch.randn_like(z)
    for row in paired_screen(lambda p:r-(p-z)@j.T,z,r,d,u,lambda v:v@c.T):
        torch.testing.assert_close(row["signed_gap"],torch.zeros(5,dtype=z.dtype),atol=1e-12,rtol=0)

def test_cubic_invisible_to_even():
    z=torch.zeros(1,1,dtype=torch.float64)
    u=torch.ones_like(z)
    rows=paired_screen(lambda p:p+p**3,z,z,z,u,lambda v:v)
    assert rows[-1]["even"].item()==0
    assert rows[-1]["odd"].item()>.1
    assert rows[-1]["signed_gap"].item()>0

def test_gaussian_and_scalar():
    d=torch.ones(5,4,dtype=torch.float64)
    g=torch.Generator().manual_seed(1)
    u=direction(d,g,"gaussian")
    assert not torch.allclose(u.norm(dim=1),d.norm(dim=1))
    assert beta_fit(d,2*d)==2
    assert abs(RMS**2-sum(x*x for x in SCALES)/3)<1e-12
