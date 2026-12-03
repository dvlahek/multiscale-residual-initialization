# MRBI-RF residual observation augmentation: development results

## Integrity
Direct audit of uploaded artifacts: config SHA-256 b29a0b7ba22b48bfe100edccd82fdd73c356ccd6c38f562a56831b72e4deebb6; eval_8.csv 2a8345d01ddc6e8974c04b63aab0c4ff5d4682e53e779441cab13c3acac94024; eval_32.csv 7a496907ff96ade49b973f564f33f88640b3bfe77f7d6e3374f594cdd7be18f5; eval_256.csv 2f20b2a75a02e514c251ce9d9ffdcaad309cae6ba454668a5c87a9ab394e66cb; fit.csv 89a6c64542d304bfdde1d9c20d579fd222568240ec7bfa725095099c8e84bf55; mrbi_rf.pt f4d29c78bfa8055376ff89504a4ecead7985f8dd7c4eafc190865b00d29718ef (matches config). Total 21,504 rows, 128 per each of 168 size/method/condition cells, no missing values, nonfinite numerical values, duplicate keys, inconsistent budget sums, incorrect accuracy flags or incorrect tolerance flags. All total budgets 10. Fit and evaluation IDs match deterministic train permutation positions 128:384 and 12544:12672; disjoint. Loaded weights with weights_only=True: all three calibration sizes, learned1 and learned2 predictors, 12 correction banks of 99,040 stored entries per size, all finite, zero intercepts. Frozen upstream and original artifact hashes are recorded in config; those original files were not reuploaded or independently rehashed.

## Results
Mean relative residual across the three degraded conditions (equal weight), at 10 total NFE:

| Method | 8 | 32 | 256 |
| --- | ---: | ---: | ---: |
| zero | .195715022 | .195715022 | .195715022 |
| learned2 | .130295111 | .127559454 | .127538316 |
| rfi | .121415102 | .115452407 | .115485984 |
| matched_local | .116526333 | .111045185 | .109852033 |
| isotropic_small | .119570902 | .115763200 | .116250210 |
| isotropic_middle | .119494939 | .117112210 | .117668530 |
| isotropic_large | .121834232 | .121108729 | .121865535 |
| isotropic_rms | .119982079 | .118272456 | .118868817 |
| isotropic_multi | .120242848 | .118184191 | .118852201 |
| aligned_small | .121067930 | .116587687 | .117081881 |
| aligned_middle | .123229548 | .120702763 | .121655087 |
| aligned_large | .133224868 | .133396596 | .134503400 |
| aligned_rms | .126043055 | .124691150 | .125699362 |
| aligned_multi | .126203211 | .123860486 | .124765624 |

Primary aligned_multi at 8 calibration images worsens degraded mean versus RFI by 3.943586%; wins 24/128 paired images. Clean mean improves by .769674%, but primary superiority fails. Exploratory isotropic_multi at 8 improves RFI by .965492% (94/128 wins), clean by 2.855687%, but worsens RMS single by .217340% and is worse than middle and small single. Isotropic middle improves RFI by 1.581486% (100/128 wins), clean by 2.909677%, but matched_local improves degraded RFI by 4.026491% and remains best. Isotropic multi worsens degraded RFI by 2.366156% and 2.914827% at 32 and 256, respectively. Aligned multi worsens by 7.282723% and 8.035295%. Isotropic multi vs RMS reductions at 32 and 256 are only .074629% and .013979%, with both inferior to nominal RFI. No practically material multiscale-specific advantage. No statistical confirmation from this development cohort; the single prefix per size is not a repeated calibration study.

At 8 calibration images, accuracy (clean/noise/contrast/blur): RFI 100/61.71875/92.96875/75.78125%; isotropic multi 100/64.0625/92.96875/75%; isotropic middle 100/64.0625/91.40625/75%; aligned multi 100/63.28125/91.40625/75.78125%; matched local 100/62.5/91.40625/76.5625%. Mixed exploratory downstream outcomes. Clean cohort belongs to backbone training data.

All fits executed with 8/8,32/32,253/256 valid references. Shared fit map-sample calls 1072,4288,34304, including respectively 384,1536,12288 actual shared probe calls. Shared fit times 5.717230,11.071835,80.177713 seconds. Per augmented policy uses six extra residual observations per valid image; actual shared sweep cost is 48 calls per batch image. Nominal RFI calibration is cheaper; no deployment timing claim from shared fit.

## Interpretation and decision
Actual residual observation augmentation has a small exploratory benefit at very low calibration size for some isotropic policies. It does not establish a need for multiple perturbation scales, and aligned perturbations are substantially worse. In the affine case the symmetric augmentation objective is equivalent in expectation to inverse-action regularization controlled by the direction covariance and second moment of amplitude; comparable multi/RMS performance is therefore not unexpected. Nonlinear effects, finite sampling and structured operator capacity may explain deviations, but causal diagnosis is not established by this study. Augmentation may regularize a low-data fit while biasing an already adequate nominal correction; this is a hypothesis, not a measured mechanism. Do not select a new candidate on this development result and present it as prespecified success. Preserve all earlier positive and negative results. Do not start more parameter searches before reviewing independent scientific recommendations and the manuscript constraints. MRBI-RF shares RFI's two-call online update, but differs in calibration observations; it is not the historical MRBI optimizer. No raw CSVs or weights committed.
