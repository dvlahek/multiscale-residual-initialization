# Budgeted online MRBI refinement: development results

Evaluation CSV SHA-256 b73410f0da908afd534426f2393f1ecb90b8be47323413fd8f9b6b3c7f7d461b; config SHA-256 85d5c04ec6a261cc48ebc79ff2858dad4b226fc374fa494e3ddfca0885c4008a. Verified 4,224 rows, 128 per method-budget cell, no missing or nonfinite values, no duplicates, zero total or component budget errors, correct success/accuracy flags. Evaluation IDs match configuration, disjoint from recorded fit IDs; targets consistent. No independent rehash of frozen checkpoint or coefficients in this upload. Development-only 128 backbone-training images; all classification predictions correct across all cells, so no classification advantage can be inferred.

Mean relative residual (rounded):

| Method | 14 | 20 | 40 |
| --- | ---: | ---: | ---: |
| zero | .032768 | .005546 | .000415 |
| learned2 | .018691 | .003512 | .000397 |
| matched_local | .016369 | .003177 | .000394 |
| rfi | .016503 | .003179 | .000395 |
| rfi_restart | .023665 | .004198 | .000406 |
| rfi_single_small | .039867 | .006647 | .000432 |
| rfi_single_large | .039332 | .006567 | .000432 |
| rfi_multi | .075202 | .011630 | .000467 |
| rfi_trials | .079539 | .012040 | .000467 |
| rfi_gated_multi | .023665 | .004198 | .000406 |
| rfi_gated_trials | .023665 | .004198 | .000406 |

Gate q=||F(z_RFI)||/||F(zhat)||: mean .615519, SD .033401, minimum .556234, median .605002, maximum .743615. Zero of 128 activate at any budget, threshold .8. Gated methods identical in residual to restart control. Thus the primary gated policy does not test the actual geometry intervention on difficult inputs; it fails the development gate. The overhead/restart policy increases mean residual by 43.4044%,32.0517%,2.5689% at budgets 14,20,40 vs uninterrupted RFI. Forced multiscale increases mean residual by 355.6998%,265.8733%,18.1304%, with zero paired wins against uninterrupted RFI at all budgets. Single-scale forced also inferior (at 20 small +109.1232%, large +106.5886%). Forced multi slightly improves on trial-only at 14 and 20 but not enough to pay for probes relative to uninterrupted solver. Distinguish probe cost and restart/verification overhead from inherent geometric-model quality; no general conclusion against all possible online geometric methods.

At 20 calls relative tolerance 1e-3: RFI and matched local 8/128, learned2 4, gated/restart 2, all forced variants and zero 0. At 40 all methods 120/128 except forced multi and trial-only 119. At 20 RFI mean latency 182.232 ms, gated multi 182.596 ms, forced multi 183.306 ms; single-pass timing, batch one. All budgets identical including checks, no timing superiority established. P95 residual at 20: RFI .009241, matched local .008998, gated multi .011545, forced multi .022590.

Decision: prespecified development success criterion not met. No threshold tuning or independent confirmation of this online policy; retain negative evidence. Separate already defined frozen A-MRBI stress/geometry/low-data protocols (commit 1ebb408) address a different hypothesis: whether offline geometry regularization preserves clean-data performance while improving robustness or calibration efficiency. Await actual data from those runs before deciding the main manuscript contribution. No raw CSV committed. 
