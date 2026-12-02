# Frozen MDEQ development benchmark

The supplied official evaluator log reports CIFAR-10 top-1 accuracy 95.020%, loss 0.1954 and mean reported batch time 0.366 s on 2 December 2026. The earlier interrupted log contains only checkpoint loading. The official baseline is reproduced, but the timing is not a controlled latency benchmark.

The new benchmark pins the same upstream revision and strictly loads the large CIFAR checkpoint. It reconstructs the official forward pass using the original encoder, input injection, normalization reset, Broyden solver and decoder. The first batch must match official logits before comparisons start. It never changes checkpoint weights. Four branches define the structured directions; the actual branch shapes and latent size are recorded.

The default development cohort contains 128 deterministic images from the official training split (already seen during pretrained model training, not independent test data). The official CIFAR test set is not used to select methods. Each deployable policy has a common *maximum* map-call budget, including initialization, solver's initial call, updates, and one independent residual check. Early stops may consume less. The solver is the upstream Broyden implementation with line search disabled, absolute tolerance 1e-3. Report both absolute and relative residual success. Count real equilibrium map invocations instead of iteration labels. The nominal 18-iteration baseline maps to a maximum of 20 calls including the added final check.

Policies:
- zero, three and six Picard warm-up calls;
- one residual-guided secant correction (three map calls);
- branch-local search and projected geometry (six calls each for four branches);
- spatially smoothed branch geometry (six calls);
- diagnostic oracle50 and oracle90 (not deployable, excluded from fair rankings).

The geometric policies use one-sided directional differences with step 0.25 and a regularized projected least-squares solve. They are new pilot variants, not the original Gaussian detector. Search and branch geometry share the four branch probes, then evaluate one extra candidate. The spectral candidate replaces each branch residual with a coarse pooled/interpolated version. The code clips projected coefficients and chooses the smallest observed residual among zero, probes and trial. These fixed choices are exploratory, not optimized.

The oracle reference is a longer Broyden solve, not a proven exact equilibrium. Reference validity is recorded using relative residual <= 1e-3; oracle analyses must exclude invalid references and report their coverage. Oracle cost is explicitly reported separately and excluded from deployable budgets, so those results are only headroom diagnostics. Timings for deployable policies include encoder, normalization reset, initializer, solver, final check, decoder and GPU synchronization. They exclude data transfer and reference computation. Batch times are repeated in per-image rows; deduplicate before timing summaries. Single-pass measurements are exploratory and must be repeated for formal latency claims.

Run from the MRBI repository root:
    
    python -m experiments.mdeq_headroom --device cuda --limit 128 --batch 8 --out outputs/mdeq_headroom

The upstream API and source were inspected. The new script has not been executed against the external checkpoint in this environment; the first-batch parity check and budget assertions are mandatory. No superiority or novelty claim has been established.
