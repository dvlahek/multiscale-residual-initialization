# Low-cost geometry pilot

## Previous CUDA pilot

All 216 rows supplied from the RTX 5070 Ti Laptop GPU met their evaluation budgets. Zero initialization attained mean success 34.375%, versus 16.8403% for each initialization policy. Mean total time per batch was 32.00 ms for zero, 96.50 ms for single-scale Gaussian geometry and 90.59 ms for multiscale Gaussian geometry. These are exploratory timings, not repeated latency measurements. No advantage was demonstrated.

## Reduced-cost comparison

Use a damped Anderson iteration with memory five and identical evaluation budgets. One initialization stage uses orthonormal directions with centered differences, not Gaussian smoothing. Random-subspace, residual search and projected-gradient policies share the same sampled directions. The guided policy replaces the first random direction by the negative residual before QR. The correction solves a regularized projected least-squares problem using a small linear system instead of SVD. All evaluated states count toward the budget and success metric. Zero uses one initial residual evaluation; other methods use 2k+2, including one trial evaluation (the search trial is deliberately reevaluated for identical counts).

With CPU, seeds 100–102, dimensions 32 and 128, gains 0.8, 1.3 and 1.8, budgets 64 and 128, k=2 and 4, and batch 32, all 360 rows passed the evaluation-count check. Mean success: zero 19.0104%, search 17.7951%, gradient 17.8385%, subspace 17.7951%, guided subspace 17.8385%. The guided initializer reduced mean initial residual from 2.005857 to 1.468317 but did not improve aggregate success. No superiority or multiscale contribution is demonstrated.

This exploratory pilot uses fixed ridge parameters, one scale, an absolute residual tolerance, and an in-house Anderson implementation. It does not evaluate trained DEQs, historical MRBI, Broyden, adaptive activation, or repeated wall-time budgets. These remain open. The next stage should assess whether conditional activation on genuinely stalled solves improves utility over solver-only continuation and matched restart controls.

Run:

    python -m experiments.cheap_geometry --device cuda --out outputs/cheap_geometry_cuda.csv
