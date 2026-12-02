# Frozen feedback candidate and confirmatory protocol

Development CSV SHA-256 ec0761e1aa8adea65990d6b54c9942955f2d09d0a09d0629a5d6d53f809c5681. All 7,040 unique rows are finite, complete and use exactly the requested budgets. Accounting is exact. The 128 evaluation IDs are disjoint from fit IDs and earlier learned/history/localized/transport cohorts. Feedback tensors are finite and have the expected shapes. Both feedback corrections have exactly zero intercept. Valid references: 253/256; additional fit cost 21,760 sample-map calls, 21.09 s, beyond 21,504 previous fitting calls.

At budgets 8,10,14,20,40, frozen feedback_cross reduces mean relative residual versus learned2 by 11.81%,11.27%,11.55%,8.71%,0.68%. Paired wins 122,121,124,111,76 of 128. Image bootstrap 95% intervals (10,000 resamples, seed 42) [10.67,12.93], [10.09,12.45], [10.31,12.83], [7.24,10.28], [-0.12,1.44]. Against feedback_local reductions 2.94%,2.47%,2.33%,1.65%,-0.11%; intervals [2.52,3.37], [1.95,2.99], [1.77,2.88], [1.00,2.33], [-0.49,0.28]. Against zero reductions 58.04%,54.32%,50.09%,43.75%,5.99%. Cross beats static_cross by 9.25%,9.06%,9.38%,6.78%,0.22%. All comparisons use the same fixed-damping solver. At budget 20 relative success: cross/local 9/128, learned2 5/128, zero 0/128; at budget 40 all four 125/128. No absolute successes. All cross predictions correct on the training-image development cohort. Single-pass batch timing at budget 10: cross 54.29 ms, learned2 53.05 ms, local 53.73 ms. No consistent runtime advantage at the same budget.

The frozen candidate is the existing feedback_cross, not a refit or a hyperparameter search. Its cross-stage correction stores 99,040 coefficients including fixed zero intercepts versus 87,520 for local. The new matched_local control has precisely the same coefficient shapes as cross and uses 24 grouped spatial context features derived only from its own branch (3,5,7 local averaging kernels). Both use the same first-stage predictor, two map calls, no correction intercept, ridge 0.01 and reference fitting cohort. The frozen original static_cross is an additional strong control. The control is fitted only on the original training IDs. No candidate coefficients are changed. All three original artifacts are pinned by SHA-256, including feedback.pt. A mismatch fails rather than silently refitting.

## Evaluation plan

Before independent assessment, a smoke run on fresh development images checks execution. No further tuning of the frozen candidate is authorized by this protocol. The independent evaluation uses a fixed random ordering of official test images (seed 97153, default suggested 1000). The previously reproduced official aggregate accuracy is known; no per-image test results have been used in candidate fitting or tuning. Primary endpoint: paired mean relative residual at budget 10, versus learned2 and matched_local. Secondary: budgets 8,14,20,40; relative tolerance 1e-3, accuracy, actual call accounting and synchronized batch timing. Treat the two primary contrasts jointly, e.g. Holm correction and paired bootstrap intervals. A smaller residual is not a guaranteed wall-clock speedup or a proven general convergence result. Test-set failure is a negative result, not a tuning target. Report the capacity-matched control even if it wins.

Run smoke:
    python -m pytest -q
    python -m experiments.mdeq_confirm --device cuda --split dev --limit 16 --batch 8 --out outputs/mdeq_confirm_smoke

Run held-out test once the smoke passes:
    python -m experiments.mdeq_confirm --device cuda --split test --limit 1000 --batch 8 --out outputs/mdeq_confirm_test

The script enforces fixed hashes and exact map budgets. Timing is single-pass and descriptive; a repeated time-to-target study and external learned-solver comparisons remain necessary. The source and new tests have not been executed against the external checkpoint in this environment.
