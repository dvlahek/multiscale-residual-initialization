import torch
from experiments.mdeq_amrbi_aligned import probe_direction


def test_matched_norm_and_zero_error():
    delta=torch.tensor([[1.,2.,3.,4.],[-2.,4.,5.,1.],[0.,0.,0.,0.]],dtype=torch.float64)
    g=torch.Generator().manual_seed(7)
    for family in ("isotropic","aligned"):
        u=probe_direction(delta,[2,2],g,family)
        torch.testing.assert_close(u.norm(dim=1),delta.norm(dim=1))
        assert torch.isfinite(u).all()
        assert torch.count_nonzero(u[-1])==0


def test_aligned_directions_preserve_branch_error_pattern():
    delta=torch.tensor([[1.,2.,3.,4.,5.],[-2.,4.,1.,3.,2.]],dtype=torch.float64)
    u=probe_direction(delta,[2,3],torch.Generator().manual_seed(12),"aligned")
    ratio=u/delta
    torch.testing.assert_close(ratio[:,:2],ratio[:,:1].expand(-1,2))
    torch.testing.assert_close(ratio[:,2:],ratio[:,2:3].expand(-1,3))
