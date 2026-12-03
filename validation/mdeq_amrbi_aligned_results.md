# Error-aligned A-MRBI: development decision

Config SHA-256 5fad6681c5201b11abfe525553825f8f09018386e81778d11bb8c895e56c2e00; CSV ae29cb3b51b1f40511ff0214fbd311e1eb267e4841f5397074e557b9ce22449c; weights a578b40d624e3345eff4351b862ffbaa70eb59d3c379711cd19bee7a1ad0460a. 22,272 rows complete and finite, 256 per cell, eight per batch, no duplicate sample/method/budget keys or map-accounting/accuracy/success errors. Deterministic fitting and development IDs match seed 41591 positions 128:384 and 9344:9600; disjoint. 25 coefficient banks, 99,040 stored coefficients each, finite and zero intercept, matching configured hash. Refit and frozen RFI residuals identical. Every geometry bank has six times feedback row count. 253/256 valid references, reference/feedback/geometry calls 20,992/512/18,432 =39,936, shared time 65.134 s, excludes original predictor fit.

| Method | 8 | 10 | 20 |
| --- | ---: | ---: | ---: |
| zero | .259383145 | .122763776 | .005326996 |
| learned2 | .125356864 | .064211898 | .003379604 |
| matched_local | .110102989 | .056609893 | .003104706 |
| RFI | .110390252 | .056766769 | .003102528 |
| aligned small .01 | .110401959 | .056768866 | .003101612 |
| aligned multi .01 | .110417944 | .056776777 | .003103328 |
| isotropic multi .01 | .110659368 | .056883561 | .003109793 |

No positive primary geometry contrast at 10 NFE. Best aligned single-scale +.003694% vs RFI (131/256 wins); aligned multi +.017631% (101 wins); isotropic multi +.205741% (56 wins). At 20 best aligned single scale marginally improves mean residual (~.03%), not material and secondary. Accuracy saturated on backbone training images (all methods 100% except zero 8/10 and learned2 8). At 20 tolerance 1e-3 RFI 20/256, aligned multi .01 20, matched local 21. No independent confirmation warranted for this offline regularizer. Keep both negative pilots.

# Online MRBI-inspired refinement protocol

One distinct follow-up to preserve instance-specific residual geometry: reuse frozen RFI initial state, then evaluate actual residual and form two directions from r and its learned correction orthogonalized to r, each norm ||r|| (zero if degenerate). One-sided secants of F=z-f(z) at relative scales .5 and 1, sharing the evaluated base F(z); average the slopes per direction, solve a 2D damped least-squares model F(z)+Y*w≈0, limit step to 2||r||. This is a reduced-space MRBI-inspired refinement, NOT the original Gaussian Hadamard detector or original L-BFGS-B procedure. No claim of full Jacobian conditioning, global convergence, or novelty from this experiment alone. Retain the best actually evaluated preflight/probe state and compare to independently checked downstream state by absolute residual; final check counted. Gate on ||r(RFI)||/||r(zhat)|| >= .8 before refinement. Individual gating with batch size 1; gate threshold chosen a priori for development, not validated. Single-scale gets two probes and extra ordinary solver calls, multi four probes, trial-only uses identical probes without least-squares extrapolation. Uninterrupted RFI is the strongest essential control; restart control shares preflight and selection overhead. Gated trial-only uses same gate and probes. All costs included in fixed budgets 14/20/40; no extra offline fit. Modified policies reserve two checks beyond the solver: initial preflight and downstream candidate comparison, plus universal final metric check. Baselines get the full available ordinary solver budget. All 11 methods, 128 new train-development images, seed41591 positions 10368:10496, 4224 rows. Primary gated multi vs RFI, matched local, both forced single-scale policies and gated trial-only at 20 NFE. Development gate: at least 1% relative mean residual reduction against every primary control before independent validation, and report activation rate. If the gated variant never activates, this is a failed test of the proposed gate, not evidence that geometry works. Forced multiscale is diagnostic; do not silently substitute it for the primary candidate. No retraining. No test tuning. If no useful gain, stop forcing multiscale and revise the manuscript claims accordingly. The code and tests have not been executed against the external checkpoint.

    python -m pytest tests/test_mdeq_mrbi_online.py -q
    python -m experiments.mdeq_mrbi_online --device cuda

Return config.json and eval.csv.
