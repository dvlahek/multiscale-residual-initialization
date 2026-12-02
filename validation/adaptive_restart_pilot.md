# Conditional intervention pilot

## Low-cost CUDA replication

The supplied 360-row CUDA result set has no missing values, duplicate configuration-method keys, or budget discrepancies. Mean success: zero 19.0104%, search 17.7951%, gradient 17.8385%, subspace 17.7951%, guided subspace 17.8385%. Mean initial residual was 2.005857 for zero and 1.468317 for guided subspace. Mean batch times were 93.826 ms and 90.852 ms respectively. These exploratory GPU times do not establish an acceleration. The CPU and GPU environments differ in hardware and PyTorch version.

CSV SHA-256: 338f6ba3fc61009292750f4dafaabe6ddfa31502a4e423ec517d87192ad902bb.

## Adaptive checkpoint experiment

At evaluation 24, flag unresolved samples whose best residual has decreased by no more than 20% over the previous eight evaluations. Continue unflagged samples unchanged. On the flagged cohort compare continuation, history reset at the same state, candidate search around zero (residual-guided directions), local probe search and projected geometric correction. The three search/correction policies use the same five extra evaluations and then reset history. The geometric policy selects the best among the local probes and correction. All policies count the common prefix and spend the same total per-sample evaluation budget. Relative Anderson regularization replaces the fixed absolute ridge in the prior pilot; between-pilot success differences cannot be attributed to adaptive activation.

CPU, seeds 200–202, dimensions 32 and 128, gains 0.8, 1.3, 1.8, budgets 64 and 128, batch 32, two directions. All 180 configuration-method rows completed with matched budgets. Each method evaluated 1,152 sample-configuration instances; 472 were flagged (overlapping budget cohorts are not independent). Success counts: continuation 442, history reset 444, restart 442, local search 442, geometry 441. Flagged successes: 11, 13, 11, 11 and 10 respectively. Geometry accepted 456 candidate changes but did not increase convergence. This does not support a superiority claim.

CPU result CSV SHA-256: 89e5258a06b5bf1ea9f1484481112f6c2ef733ed37a567d5861ff72e5e7d4df4.

The experiment is exploratory, single-scale, and based on synthetic orthogonal tanh systems. It neither assesses trained DEQs nor establishes a benefit from multiscale localization. Candidate acceptance does not imply convergence. The checkpoint threshold was fixed for the pilot, not calibrated. Report all results, and prioritize trained DEQ evaluation and historical MRBI comparison before further tuning.

    python -m experiments.adaptive_restart --device cuda --out outputs/adaptive_restart_cuda.csv
