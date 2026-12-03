# Reviewer-directed validation — completed results

Date: 2026-12-03. Protocol reviewer_closure_protocol.md; implementation 81262e7. Direct Python/pandas inspection of uploaded novadva.zip, SHA256 ea33407b4184e36491fc0abb9fdf2d0e98794254a757547087ba61db7b737150. Both configs completed=true. No raw CSV committed. Original frozen artifacts were not supplied again: hashes are recorded in config, not independently rehashed this turn.

## Frozen scalar confirmation
CSV SHA256 d2df05a9c4bbb39247d4471f28eca0faa00157bb827a86acbe4144620842ed67. 36,864 rows, 512 per method/condition/budget, no missing or nonfinite numerical values, duplicate keys, budget/component errors, wrong success/accuracy flags or inconsistent sample labels/batch membership. Each batch cell has eight samples with consistent timing. Eval IDs exactly torch.randperm(10000, seed97153)[5536:6048], fit IDs exactly torch.randperm(50000,seed41591)[128:384], distinct dataset splits (one coincident numerical index is not leakage). No refit; beta=.554561533825047; original hashes match protocol metadata.

Primary clean10 paired bootstrap 10,000 resamples, NumPy seed42, sorted sample IDs, common resampling indices. Reduction=100*(1-mean(candidate)/mean(beta)). Both primary contrasts pass:
- feedback_cross: 12.7829455%, CI[12.35893294,13.19414846], 509/512 wins, Wilcoxon two-sided p=2.0934837044e-85 (Holm adjusted 4.1869674088e-85).
- matched_local: 13.0423976%, CI[12.58605693,13.48925919], 505/512 wins, p=5.9703633128e-85 (Holm adjusted same).
Clean10 mean relative residuals: zero .121894, picard1 .074455, beta .064408, learned2 .063367, cross .056175, local .056008 (rounded). Both structured corrections justify additional operator capacity numerically. No cross-resolution-specific superiority.
Clean8 top1 zero89.453125%, picard93.1640625%, learned2 93.359375%, beta93.5546875%, cross93.9453125%, local93.5546875%. Cross vs zero +4.4921875pp, 26 gains/3 losses, exact McNemar p1.5236437321e-5; local vs zero 24/3 p4.9233436584e-5. Secondary, unadjusted. Cross vs beta 2/0 p=.5, vs learned2 3/0 p=.25. At clean10 cross94.7265625%, beta/learned2 94.921875%, zero93.9453125%; no accuracy superiority established. Clean20 all methods identical predictions, accuracy94.7265625%; relative1e-3 successes zero0, picard11, beta18, learned2 12, cross29, local28.
Pooled mean relative residual over all four conditions:
|NFE|zero|picard1|beta|learned2|cross|local|
|---:|---:|---:|---:|---:|---:|---:|
|8|.332612|.260167|.207164|.197130|.179325|.171940|
|10|.179189|.150497|.119134|.112868|.103014|.098597|
|20|.018181|.015986|.014119|.013763|.013145|.012892|
At10 contrast cross .142827 vs beta .170493, local .140029; blur cross .162107 vs beta .184228, local .147186; noise cross .050947 vs beta .057407, local .051163. Synthetic corruptions, not CIFAR-C. Mean clean10 batch latency (64 batches, deduplicated) beta64.656ms, cross63.825, local66.379, learned2 62.646, zero63.870, picard63.509. Single-pass secondary timing; no new runtime superiority claim.

## Original MRBI vs matched total evaluation multistart
CSV SHA256 34afa4cfa6f41530307da3fecf2ba49f4d04ffd0095345deb7bdaffee47d0239. 3840 rows, unique seed/family/scale/sample/paired_method/arm, three arms per paired cell, 160 rows each family/method/arm. Eval IDs match config, disjoint fit/eval. No nonfinite residual/time, F or J cap violations, success mismatches, historical flag discrepancies or F/J pairing mismatches. Missing cap_J and historical_success outside applicable arms intentional. Original and corrected MRBI configurations are compact historical audit, not exact full submitted grid. Same already used weight-grid inputs, development audit.
Success counts /160:
|regime|historical policy|historical|F-capped multistart|F+J-capped multistart|
|---|---|---:|---:|---:|
|Gaussian1.6|v1_base|86|160|103|
|Gaussian1.6|v1_hybrid|106|160|153|
|Gaussian1.6|v1_1_base|82|160|101|
|Gaussian1.6|v1_1_hybrid|106|160|151|
|GOE1.0|v1_base|34|159|35|
|GOE1.0|v1_hybrid|47|159|103|
|GOE1.0|v1_1_base|31|160|35|
|GOE1.0|v1_1_hybrid|47|160|100|

Primary corrected hybrid:
- Gaussian: historical66.25%, F-only100%, F+J94.375%. Historical rescues/hurts vs F-only0/54, F+J0/45. Seed success differences vs F-only [-.5,-.5,-.3125,0,-.375]. Mean F historical1740.2375 / F-only47.19375 / F+J44.66875; mean J10.46875 /6.78125 /6.40625; SVD1.6 /0 /0; attempts1.6 /1.43125 /1.38125; historical objective calls839.79375. Mean time54.786 / .620 / .584 ms. Historical used extra optimization despite fewer or similar solves.
- GOE: historical29.375%, F-only100%, F+J62.5%. Rescues/hurts vs F-only0/113, F+J2/55. Seed success differences vs F-only [-.65625,-.75,-.59375,-.875,-.65625]. Mean F2360.56875 /166.01875 /76.45625; mean J15.70625 /27.75 /12.6875; SVD1.84375 /0 /0; attempts1.84375 /3.45 /1.875; historical objective calls1135.28125. Mean time70.623 /1.703 /.855 ms.
Original hybrid Gaussian mean F1212.41875, J10.70625, time39.331ms; F-only47.19375/6.78125/.599ms; F+J45.1375/6.46875/.576ms. GOE original hybrid1634.69375/16.5/50.675ms; F-only163.2/27.38125/1.829ms; F+J78.68125/13.05625/.918ms. Original base and corrected base also lose aggregate success in both regimes to both multistart controls. F-only can use more J (notably GOE); F+J strictly respects both resource counts, no SVD. Realized costs differ because restart stops on success. Wall-clock times descriptive, not matched wall-clock or FLOPs. SVD and J counts plus total wall time provide concrete accounting, not isolated operation times. Historical success flag equals common verified residual success for all historical rows.
No evidence original MRBI is competitive in these two representative difficult settings under the compact audit configuration; no blanket claim across all solvers or original grid. The new residual-feedback method is a materially different calibrated extension; do not transfer these results or its benefits to historical MRBI.

## Decision and reviewer closure
Scalar control passes both prespecified endpoints; no more scalar tuning. R2.3 direct representative matched-total-cost comparison now done, unfavorable to historical MRBI; acknowledge explicitly. Existing MRBI scientific question retained, not an unsupported claim of old optimizer superiority. Main remaining work: exact reviewer-to-manuscript closure matrix, corrected theory, precise method continuity, literature verification, decide minimum training-in-loop experiment to address R1, page limit/regular paper, response. No new experiment initiated, no manuscript edited, no editorial contact. Claude consultation requested in prior turn remains pending.
