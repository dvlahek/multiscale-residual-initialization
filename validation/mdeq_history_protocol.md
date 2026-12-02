# Learned MDEQ pilot and residual-history study

The supplied learned pilot contains 3,840 complete unique rows with exact budget accounting. The fitting and development cohorts are disjoint. All predictor tensors are finite and have the expected shapes. Valid reference coverage is 253/256; fitting used 21,504 sample-map calls and 23.94 seconds. The learned2 predictor has 174,560 coefficients.

At budgets 10, 14 and 20, learned2 Broyden reduces mean relative residual versus zero Broyden by 14.84%, 14.03% and 14.43% respectively. Learned2 Anderson reduces mean relative residual versus zero Anderson by 28.93%, 16.69% and 12.01%; paired wins are 128/128, 115/128 and 103/128. No method reaches relative tolerance 1e-3 at these budgets. All methods except learned2_picard3 at budget 10 classify all 128 development images correctly. This is training-distribution evaluation, not independent test accuracy.

The additional geometric correction beats the equal-cost local search control on 127, 97 and 111 images at the three budgets, but loses to the uncorrected learned2 predictor on 125, 128 and 128 images. The additional map-call cost is not justified. Batch timings are exploratory. CSV SHA-256: ed3b46bfca79c855b25cf2c98fe4cf3b56df70b2884d6629a3ae15c192149a2e.

## Residual-history pilot

Reuse the existing fitted predictors without refitting. Use a new disjoint development cohort from the fixed training permutation starting at offset 2176. Compare official Broyden and Anderson, an internally matched global history mixer, equal-branch normalized Gram mixing, and a blend of shared and per-branch coefficients. The last three policies use identical memory, ridge, step bound, best evaluated-state selection and map-call accounting. The multiscale policy uses no additional map probes. Its branch blend is fixed at 0.5, not fitted on the evaluation cohort. Both zero and learned initialization are included for each internal mixer.

These are variants of Anderson-type mixing rather than a demonstrated novel initializer. Any advantage over official Anderson must also be assessed against the internal matched global mixer, since numerical safeguards and best-state selection differ from the upstream code. All methods have a common maximum map-call budget, including the final residual check. Budgets 32 and 40 investigate actual tolerance attainment. No test-set tuning, no changes to upstream weights, and no new fitting. The script and unit tests have not been executed against the external checkpoint here.

    python -m pytest -q
    python -m experiments.mdeq_history --device cuda --limit 128 --batch 8 --out outputs/mdeq_history
