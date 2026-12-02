# Transport decision and residual-feedback initialization

Transport CSV SHA-256: 3b0e97e021456900796136b1233cc470251c4b8717a070d30c77317201affe22. All 4,992 rows are complete, unique and match exact map budgets and component accounting; evaluation IDs match the supplied configuration. On 128 development images at budgets 10,20,40 the upstream learned Anderson mean relative residuals are 0.080254,0.005767,0.000734. Returning the best evaluated state on the same trajectory gives 0.066587,0.004406,0.000470. This accounts for 99.81%,100.16%,97.71% of the mean residual gap to history_learned respectively. This is a return-state implementation effect, not an MRBI contribution. Absolute unbounded, absolute guarded and relative guarded controls are nearly identical.

Fixed damping 0.5 gives 0.063098,0.003249,0.000404, improving over history_learned by 5.20%,26.31%,13.02%, with paired wins 99,108,91 of 128. At budget 40 relative success is 124/128; no absolute successes. All classification predictions are correct on this development cohort. Global and branch transport are inferior to fixed damping 0.5 at all tested budgets in mean residual; branch transport is more expensive. No multiscale transport superiority is supported. Fixed damping is established, not novel.

## Two-call residual-feedback experiment

Freeze the best short-budget solver (history mixer with damping 0.5, same guard and returned-state selection). Compare zero, two Picard calls, one- and two-call learned predictors and a static cross-scale predictor. Instead of spending the second call at the first Picard state, evaluate at the one-call learned equilibrium estimate. Fit a correction to the reference error using the measured residual. A no-intercept linear map ensures the correction vanishes at zero residual. The cross-scale correction concatenates fixed grouped channel means of residuals from the other branches, resized to the target grid. Compare against local-only correction, half/full Picard correction, and static cross-scale features. The static predictor has a different feature count and is not an exactly parameter-matched neural baseline. Unit damping and corrected upstream Anderson are additional controls.

All newly fitted coefficients use exactly the original predictor fitting IDs (default 256 images), with longer reference solves and explicit validity filtering. The same first-stage predictor is reused, not retrained. The fit cost and previous fit cost are recorded separately. Evaluation uses disjoint training images beginning at permutation offset 5248, excluding all previous cohorts. This is development only. No official test images are used for tuning. All methods count actual map calls and the final check. The new candidates have no established novelty or superiority. A learned residual correction is related to learned solvers; a later literature and learned-baseline comparison is required if it succeeds.

Run:
    python -m pytest -q
    python -m experiments.mdeq_feedback --device cuda --limit 128 --batch 8 --out outputs/mdeq_feedback

The source and unit tests are added but have not been executed against the external checkpoint here. Decide on a fixed candidate only after comparison to the strong damped controls, not on the original upstream output-selection gap.
