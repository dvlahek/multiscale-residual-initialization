# Matched-budget pilot

The pilot uses orthogonal tanh systems, three gains, two residual-evaluation budgets, and six initialization policies followed by the same damped fixed-point iteration. Zero initialization allocates the entire budget to the solver. Other methods spend 52 evaluations per sample on initialization with eight probes and three stages. All residual evaluations are counted, including rejected trials. Success is defined by the best evaluated residual norm at or below 1e-4; the full budget is spent even after success. Timings include initialization, probe generation, decompositions, iteration and device synchronization, excluding shared system construction and reporting.

## CPU pilot

Three seeds, dimensions 32 and 128, batch 32, gains 0.8, 1.3 and 1.8, budgets 64 and 128, float32. All 216 configuration-method rows satisfied their evaluation budget. Zero achieved mean success 34.375%, compared with 16.8403% for each of the five initialization policies. The geometric policies lowered the initial residual but did not improve success relative to search controls. No multiscale advantage was observed. This is a negative pilot result, not a general claim about the method.

The CUDA environment passed all 18 existing tests as reported by the operator. Run the pilot on that hardware with:

    python -m experiments.matched_budget --device cuda --dims 32 128 --gains 0.8 1.3 1.8 --budgets 64 128 --seeds 3 --batch 32 --out outputs/matched_budget_cuda.csv

The pilot does not include Anderson, Broyden, original MRBI, true solver restarts or trained DEQs. GPU and CPU probe realizations are not identical, and random search and geometry do not share identical direction sequences. Timing is exploratory rather than a repeated latency study. The next comparison should reduce initialization cost and include stronger downstream solvers without tuning on the held-out evaluation cohort.
