# Stronger HyperDEQ adaptation: development results and frozen test protocol

Development run: 256 CIFAR-10 training images distinct from the 256 initializer fitting images, permutation seed 41591, positions 7296:7552. These are not held-out backbone test images. CSV SHA-256 48dd65f75344ae45d79b39bb5091d9edfdaf3661080023c534879f6a523555ff; training CSV b3385ff8dae5d998fe85a63139115ba9480cbf1a06cd8959f703e814f0a76586; strong model 3402dbb2b4ea9a6bb1c028577d3c009bc4eae2e37b7fe2b266094dce71122e5c. Verified 9,216 rows, 256 per cell, no missing/nonfinite values or duplicate sample-method-budget keys, correct budget accounting and accuracy/success flags. Fitting and development IDs disjoint. Saved 18 tensors, 180,002 parameters, all finite, matching configured SHA. Training 4,000 complete finite steps, 253/256 valid references, 20,992 reference plus 320,000 training sample-map calls, total 340,992; 1,163.675 s. Mean initializer loss first/last 500 steps .923099/.898267, convergence .138006/.121582. Total loss 1.638329/1.506176; loss weights differ from pilot, so total loss is not directly comparable.

| Method | 8 | 10 | 14 | 20 |
| --- | ---: | ---: | ---: | ---: |
| zero | .261089 | .122863 | .031521 | .005304 |
| learned2 | .125109 | .064218 | .018029 | .003374 |
| conv_pilot | .152200 | .074835 | .020275 | .003672 |
| hyper_pilot | .145254 | .084636 | .031773 | .013136 |
| conv_initializer | .149027 | .073077 | .019835 | .003608 |
| hyperdeq_adapted | .148467 | .084574 | .028547 | .009776 |
| feedback_hyper | .188169 | .106293 | .033268 | .011847 |
| matched_local | .109744 | .056421 | .015848 | .003049 |
| feedback_cross | .110089 | .056662 | .015812 | .003037 |

Strong controller vs pilot relative residual reductions -2.212%, .073%, 10.152%, 25.581% across budgets 8,10,14,20. Cross vs strong: 25.849%,33.003%,44.611%,68.935%. Paired bootstrap 10,000 resamples per budget, seed42, common indices for all contrasts in a budget, 95% CIs [23.491,28.200], [29.690,36.244], [39.539,49.488], [60.935,74.722]; paired wins 239,241,247,253 of 256. At 10 cross vs conv 22.462% [21.122,23.801], learned2 11.766% [10.940,12.584], matched local -0.428% [-0.855,0.012]. All methods achieve 100% classification accuracy except zero at budget8 (98.4375%); development accuracy is saturated and cannot establish generalization. At 10 calls cross batch latency 56.979 ms vs strong 53.816 ms; no speed advantage established. No cross-specific advantage and no successful combination with the learned controller. The longer training improves later convergence but remains an adapted implementation, not reproduction of published HyperDEQ.

Freeze both controllers, including the pilot, and all existing initializer weights. No more fitting. Next 1,000 previously unexposed official CIFAR-10 test images, permutation seed 97153 positions 1512:2512. Nine methods and budgets 8,10,14,20, exact map budgets including independent final check. Primary endpoint mean relative residual at 10 calls, feedback_cross versus stronger hyperdeq_adapted and conv_initializer (Holm-adjusted paired tests, paired bootstrap CIs). Also report pilot comparisons to avoid cherry-picking. Accuracy and single-pass timing are secondary. No claim of superiority to original published HyperDEQ. No further tuning on this test cohort. Script reuses existing evaluation loop and verified weights, but has not been run on the external checkpoint in this environment.

    python -m experiments.mdeq_hyper_confirm --device cuda --batch 8

Expected 36,000 rows. Send config.json and eval.csv. Raw files and weights not committed here.
