# A-MRBI isotropic secant development results

Evaluation CSV SHA-256 e80d4987fc119743fa370e8999f0567d93fefa3507db5572ab7f6d884b7aa158; config 7729345a94e8a3a5eb89b1ec1b42c05981b04ccfc25b2322971af7283071d420; weights 360eb02d5119b2012ab971971c0bab5eb64cf7e3b1f652f9ed0315993fa770c3. Verified all 13,056 rows, 17 methods x 3 budgets x 256 development inputs, no missing/nonfinite values, duplicates, budget/component errors or invalid accuracy/success flags. Evaluation IDs match deterministic train permutation positions 8320:8576 and do not overlap fitting IDs. All 13 fitted correction banks have 99,040 stored coefficients each (including fixed zero intercept), finite values and exactly zero intercept. Saved weight hash matches config. Refit RFI coefficient difference from frozen RFI reported as exactly zero; all recorded relative residuals equal pairwise across refit and frozen RFI.

253/256 valid reference targets, 20,992 reference map-sample calls, 512 feedback calls, 9,216 actual shared geometry calls, total 30,720 and 33.549 s shared fitting time. These costs do not include previous fitting of the frozen one-call predictor. All geometry banks have exactly six times the feedback row count per branch and identical target energy across scale policies.

Mean relative residual (rounded):

| Method | 8 | 10 | 20 |
| --- | ---: | ---: | ---: |
| zero | .254392 | .119569 | .005020 |
| learned2 | .121641 | .062374 | .003189 |
| matched_local | .107220 | .054694 | .002880 |
| feedback_cross / rfi_refit | .107625 | .054869 | .002890 |
| small gamma .01 | .107892 | .054995 | .002894 |
| middle gamma .01 | .107897 | .054996 | .002894 |
| large gamma .01 | .107902 | .054997 | .002894 |
| multi gamma .01 | .107897 | .054996 | .002894 |
| multi gamma .1 | .108935 | .055460 | .002907 |
| multi gamma 1 | .111386 | .056620 | .002951 |

At primary 10 calls multiscale gamma .01 increases mean relative residual by .232215% versus RFI (50/256 paired wins); gamma .1 increases by 1.078077% (30 wins), gamma 1 by 3.192365% (20 wins). Best single scale is small gamma .01, +.230337% versus RFI. None of the twelve geometry variants improves the mean relative residual over RFI at any of the three tested budgets. Matched local is best overall at all three budgets. At 20 calls RFI 19/256 success at relative tolerance 1e-3, multiscale .01 18/256, matched local 18/256, learned2 10/256, zero 0/256. All classification accuracies 100% except zero at eight calls (98.046875%). These development images are from the backbone training set. No test claim. No established time advantage from noisy single-pass timing; online map budgets equal.

## Hypothesis and one targeted follow-up

A structured shared correction trained on isotropic inverse actions may be solving the wrong approximation problem: arbitrary spatially white directions need not resemble observed equilibrium errors. This is a hypothesis, not a diagnosis established by these results. The fixed cross-resolution operator cannot represent an arbitrary full inverse. Retain the same operator, objective, gamma grid, reference states, fitting cohort, solver and online budget. Change the probe distribution and measure a norm-matched control. For calibration correction delta=z_ref-z_hat, construct aligned directions from independent Gaussian coefficients on branchwise error vectors; concatenate and normalize to ||delta||. The isotropic control uses Gaussian coordinates normalized to the same per-sample norm. These normalized directions are not unconditioned standard Gaussians. Both families use relative scales .25,.5,1 and six directions per candidate, with two directions per scale for multi. This changes absolute scales from the original pilot; the within-new-experiment norm-matched isotropic control separates direction from amplitude. Actual shared probe cost is 72 map calls per image if all batches have valid targets; each candidate uses 12 probe calls. Record actual costs, not only candidate-specific counts. Reference-error information is available offline only, never on an evaluation input. Distinct perturbation scales and MDEQ resolutions must not be conflated.

New train-development block 9344:9600, seed 41591; 29 methods, 3 budgets, 22,272 rows. Predefine primary 10-call comparison: best aligned multiscale must beat RFI and strongest single-scale and matched local controls by a practically material margin before an independent test is warranted (suggest 1% relative improvement, not a statistical guarantee). Report all 24 geometry variants. No further tuning on this block. If the geometry hypothesis fails again, do not claim empirical multiscale superiority or preserve the name through a cosmetic reinterpretation. The revision can instead retain corrected historical MRBI/hybrid as explicitly limited methods and present RFI separately, with an honest assessment of whether novelty suffices. No original backbone or HyperDEQ retraining.

    python -m pytest tests/test_mdeq_amrbi.py tests/test_mdeq_amrbi_aligned.py -q
    python -m experiments.mdeq_amrbi_aligned --device cuda --batch 8

Code has not been run on the external checkpoint. No raw CSVs or weights committed.
