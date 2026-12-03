import numpy as np
from experiments.weight_initialization import weight_matrix,fit,learned_run


def test_ensembles():
    g=np.random.default_rng(12).normal(size=(12,12))
    q=weight_matrix(g,"orthogonal",.7)
    np.testing.assert_allclose(q.T@q,.49*np.eye(12),atol=1e-12)
    w=weight_matrix(g,"goe",.7)
    np.testing.assert_allclose(w,w.T)
    np.testing.assert_allclose(weight_matrix(g,"gaussian",.7),g*.7/np.sqrt(12))


def test_feedback_and_count():
    rng=np.random.default_rng(8)
    w=weight_matrix(rng.normal(size=(4,4)),"orthogonal",.3)
    b=rng.normal(size=(32,4))*.2
    coef,info=fit(w,b,0)
    assert info["fit_valid"]==32
    assert info["feature_F"]==96
    for m in ("learned2","feedback"):
        z,s=learned_run(m,w,b[0],coef)
        assert s["success"]==1
        assert s["init_residual_calls"]==2
        assert s["total_residual_calls"]>2
        assert np.linalg.norm(z-np.tanh(w@z+b[0]))<=1e-8
