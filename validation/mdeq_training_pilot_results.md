# MDEQ fine-tuning pilot results

Date: 2026-12-05. Input mdeq.zip SHA256 d2a1c98cc405aa0d09bc5332e4e433697af413471077c87280435c4c140db1d8; ZIP CRC passed. Both runs completed=true and all_methods_succeeded=true. Each contains 1,280 unique batch rows, 6,400 unique validation rows and 10 epoch rows. Direct pandas checks confirmed disjoint calibration/training/validation IDs (64/1024/256), identical partitions, initial checkpoint SHA and method order across runs; finite metrics; prediction/correct consistency; 0/2 initialization calls; total forward calls = numerical solve + 5 phantom + 1 check; cap 18; aggregate epoch costs, success rates and validation metrics agree with batch/individual records. Actual model weights not supplied, no independent GPU replay or unit-test log.

Both runs use the pretrained CIFAR-10 large checkpoint, seed 1, two epochs, batch eight, LR 1e-5, eval-mode BN statistics, all trainable parameters enabled. All methods achieved 100% training and validation classification accuracy, including before fine-tuning; training mean loss about 0.00046 then 0.000038. These official training-set subsets may already have been seen by the pretrained backbone. Therefore the experiment tests fine-tuning feasibility and residual behavior, not independent downstream generalization or training from scratch.

## Fixed budget 18

| Method | Cumulative sample-map calls incl calibration | Train+fit seconds | Epoch-2 deployed mean relative residual |
|---|---:|---:|---:|
| zero | 49152 | 83.187765 | 0.009204 (rounded) |
| learned2 | 59904 | 95.974958 | 0.005653 |
| static_cross | 59904 | 80.591827 | 0.005545 |
| matched_local | 59904 | 91.280299 | 0.005103 |
| feedback_cross | 59904 | 96.653494 | 0.005131 |

Cross relative residual reductions computed from exact CSV means: 44.2534% vs zero, 9.2256% vs learned2, 7.4711% vs static-cross; 0.5438% worse than matched local. Paired lower residual on 256/256, 234/256, 224/256 and 114/256 respectively. Post-phantom mean training residual cross 0.004330 vs zero 0.007460, learned2 0.004675, matched local 0.004360, static cross 0.004669. All learned methods have 63/64 valid calibration references per epoch and charge 5376 sample-map calls per fit. Cross incurs 21.875% more cumulative sample-map calls than zero.

## Target 0.01, cap 18

| Method | Cumulative sample-map calls incl calibration | Train+fit seconds | Mean numerical solve NFE per batch | Batches stopping below cap (of 256) |
|---|---:|---:|---:|---:|
| zero | 49152 | 58.073039 | 18.000000 | 0 |
| learned2 | 59280 | 75.660574 | 17.695312 | 68 |
| static_cross | 59208 | 93.230224 | 17.660156 | 74 |
| matched_local | 58976 | 70.810104 | 17.546875 | 91 |
| feedback_cross | 58944 | 53.903910 | 17.531250 | 93 |

Cross relative residual reduction at common deployed fixed-18 validation after epoch 2: 44.3078% vs zero, 9.2495% vs learned2, 7.5072% vs static; 0.5598% worse than matched local. Cross cumulative sample-map calls 19.921875% higher than zero, 0.5668% lower than learned2. Recorded train+fit time 7.1791% lower than zero, 28.7556% lower than learned2; descriptive only. Both runs have identical method order and one seed, and durations vary greatly, so no established wall-time superiority. Timed totals exclude validation and checkpoint writes. Below-cap stopping is observable but cannot derive exact target success at the cap from these logs: solve_success is defined at 1e-3, not 1e-2. Common zero40 validation accuracy 100% for every method, relative residual about 0.000403–0.000405. No improved learned representation demonstrated.

## Decision

Feasibility and residual gains retained during fine-tuning, no established accuracy or cumulative resource benefit. Do not treat the two runs as independent confirmations. Current calibration cost 5376 sample-map calls/epoch and observed 0.46875 solve calls saved per input versus zero in target mode imply a rough break-even of 11,469 inputs per refit if savings remain constant; this is an extrapolation, not an observed result. Next prioritize genuinely trained MDEQ from random initialization or shared warm-up excluding held-out validation images, multiple paired seeds, proper held-out downstream evaluation, calibration frequency and explicitly logged target attainment; separate IGNN forward RFI experiment on ogbn-arxiv. No manuscript changes or public repo changes, no new run performed here.
