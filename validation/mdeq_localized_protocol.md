# Residual-history results and localized recycling pilot

The submitted history evaluation contains 5,760 unique complete rows, with exact budget/component accounting and 128 IDs matching the recorded cohort. CSV SHA-256 b1d5aed3d4c50296855ed8090d46a349ded3dfc2bf1450df236d732158665dc1.

At budgets 10, 14, 20, 32, 40, global history with learned initialization reduces mean relative residual compared with upstream Anderson with the same learned initializer by 18.35%, 23.10%, 26.23%, 35.00%, 40.99%. Paired improvements occur on 125, 128, 125, 128, 128 of 128 images. Exploratory paired image bootstrap 95% intervals (10,000 resamples, seed 42, see analysis sequence) are [16.16,20.42], [20.43,25.65], [22.40,29.54], [32.31,37.12], [39.40,42.77]. The comparisons do not isolate the effect of geometry from relative ridge, safeguards and returned-state selection. Relative tolerance 1e-3 at budget 32: 114/128 versus 106/128; at budget 40: 123/128 versus 120/128. No absolute-tolerance successes. All predictions correct on the development cohort.

Against the internally matched global history mixer, equal-branch balancing and separate branch coefficients show no consistent mean residual benefit and increase costs. At budget 40, global history zero gives mean residual 0.000458 versus 0.000476 with learned initialization; the paired bootstrap interval for the mean reduction crosses zero. Learned initialization is primarily beneficial at short budgets. Report this negative result rather than attribute the improvement to multiscale mixing. Batch timing is exploratory, with 11.05% and 11.09% reductions against upstream learned Anderson at budgets 14 and 40, and 6.75% overhead at 32.

## Localized recycling

The learned predictor already evaluates the map at zero and the first Picard state. The original implementation discards these evaluated pairs when starting Anderson. Recycle them as initial history without extra map evaluations. Compare recycling alone with the unchanged global history control, and test a locality penalty that discourages old states far from the latest state relative to the latest residual norm. The multiscale variant averages normalized distances over the four branches; the global variant uses the full state. The penalty is a diagonal ridge multiplier, 1 + min(distance,1000), with fixed base ridge 1e-4. This is a new exploratory design, not a proven convergence theorem or novelty claim. A same-safeguard absolute-ridge control helps separate numerical regularization from the proposed changes; it is not identical to upstream Anderson.

The new cohort starts at offset 3200 in the original deterministic training permutation. All earlier evaluation and predictor fitting IDs are explicitly excluded. The predictor and checkpoint are unchanged, and no new fitting is performed. The official and internal global controls are retained. Measure actual map counts, final residual, classification and synchronized batch time. Do not rank methods by test-set performance until the algorithm is fixed.

Run:
    python -m pytest -q
    python -m experiments.mdeq_localized --device cuda --limit 128 --batch 8 --out outputs/mdeq_localized

The script and tests are source-reviewed but have not yet been executed here. The next decision is based on paired comparisons against global history, not solely the upstream baseline.
