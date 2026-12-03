# ImageNet held-out residual-feedback results

CSV SHA-256 66b02ba5a51a43ab33c986101523a240b89ec0d620e33b7e7fa3e28c58869a43. All 36,000 rows complete, finite, unique, with 1,000 observations in every method/solver/budget cell. Sample IDs agree with configuration; baseline, calibration and evaluation sets are mutually disjoint. All total NFE equal the specified budget and the sum of initializer, solver and final-check calls. Top-1 flags and relative success flags agree with the recorded labels/predictions and residuals. Every batch cell has two images; timing is deduplicated to 500 batches per cell. The uploaded predictor and feedback files match their configured SHA-256 hashes, all tensors are finite. Feedback local, cross and matched local have zero intercepts. Cross and matched local each store 99,040 coefficients, with identical tensor shapes. Predictor, feedback and matched-control fits each retain 255/256 references (99.609375% coverage), exceeding the fixed 80% gate. Fit costs 31,744 + 32,000 + 31,744 = 95,488 sample-map evaluations and 568.903 seconds including control fitting. Data are a held-out subset of official validation, with separate validation calibration images; not full official benchmark or official test results.

## Prespecified primary endpoint
Anderson05, total NFE 10, mean relative residual. Paired image bootstrap, 10,000 resamples, NumPy seed 42, iterate sorted solver/budget cells and controls in order zero, learned2, matched_local, feedback_local, static_cross. Reduction is 100*(1-mean(candidate)/mean(control)).

| Comparator | Reduction (%) | 95% CI | Paired wins | Wilcoxon p |
| --- | ---: | --- | ---: | ---: |
| zero | 35.64849 | [35.04123,36.26162] | 996 | 3.469e-165 |
| learned2 | 7.60313 | [7.32799,7.86902] | 961 | 4.574e-160 |
| matched_local | 0.05339 | [-0.01259,0.11921] | 487 | 0.84076 |

Only the learned2 primary contrast passes Holm correction. Joint superiority fails. Cross-scale context provides no demonstrated incremental benefit over equal-capacity local spatial context. The same negative finding was observed on CIFAR-10. Do not select or refit based on these evaluation outcomes.

## Fixed-budget results
Method order: zero, learned2, static_cross, feedback_local, matched_local, feedback_cross.

| Solver | NFE | Mean relative residuals | Top-1 (%) |
| --- | ---: | --- | --- |
| Anderson05 | 10 | .169104,.117776,.116928,.109931,.108879,.108821 | 53.7,66.9,67.0,67.8,68.1,67.9 |
| Anderson05 | 20 | .046946,.028927,.028594,.026145,.026046,.026007 | 73.6,74.7,74.9,75.3,75.1,75.3 |
| Anderson05 | 27 | .019287,.012281,.012068,.010868,.010828,.010811 | 75.3,75.4,75.3,75.6,75.4,75.3 |
| fixed_point | 10 | .209273,.200542,.199823,.187668,.186956,.187492 | 70.7,72.1,72.1,72.5,72.4,72.2 |
| fixed_point | 20 | .083954,.081816,.081684,.078241,.077881,.077869 | 75.6,75.7,75.7,75.7,75.7,75.7 |
| fixed_point | 27 | .056046,.056087,.055923,.053710,.053704,.053636 | 76.0,75.7,75.6,76.0,76.0,75.6 |

Cross vs learned2 relative residual reductions: Anderson 7.603,10.092,11.966%; fixed point 6.507,4.824,4.369%. Cross vs zero: Anderson 35.648,44.601,43.945%; fixed point 10.408,7.247,4.299%. No cell reaches relative tolerance 1e-3. Cross top-1 at Anderson10 is 67.9% versus zero 53.7% (159 gains, 17 losses, exact McNemar p=4.408e-30) and learned2 66.9% (17 gains,7 losses,p=.06391). The original fixed-point baseline at 10 gives 70.7%, cross with the same solver 72.2% (33 gains,18 losses,p=.04887, unadjusted exploratory). Do not attribute the weaker short-budget Anderson baseline to the original ImageNet inference procedure.

Mean synchronized batch latency (ms) at Anderson10: zero 78.990, learned2 75.762, matched_local 80.318, cross 78.008; at Anderson20: 153.561,151.142,157.731,158.998; at Anderson27: 210.159,206.865,206.751,209.437. No consistent equal-budget speedup. Cross Anderson20 has the same aggregate accuracy as zero Anderson27 (75.3%) but higher residual (.026007 vs .019287); the single-pass latency is 158.998 vs 210.159 ms. This is a post hoc accuracy-cost comparison, not equivalence, a verified time-to-target result, or a claim of superiority over the original fixed-point baseline.

## Decision
The frozen two-call residual-feedback architecture generalizes to a larger MDEQ checkpoint with newly fitted coefficients. This is dataset/model-scale generalization, not zero-shot transfer or a different model family. The cross-scale-specific claim fails. Prioritize a comparison to published learned DEQ solvers and a clear mathematical and experimental separation of historical MRBI from residual feedback, not further tuning on held-out data. Raw files and weights are not added in this documentation commit.
