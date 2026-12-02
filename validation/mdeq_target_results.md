# Frozen CIFAR-10 time-to-target results

CSV SHA-256: 6865381b51950e0dcc3f10ed1b6058c472bff689395fac6f16b052f84886598d.

All 12,288 rows are complete and unique (256 images, 4 methods, 2 solvers, 2 thresholds, 3 repeats). All numeric entries finite; no budget, component accounting, success-flag, first-hit or batch-success inconsistencies. The evaluation IDs match the supplied configuration and have zero overlap with the preceding 1,000-image confirmation. Timing is deduplicated to 1,536 batch-run rows. First-hit call, total map calls, success and predictions are identical across repeats. The 256 images give identical predictions across all methods, solvers and tolerances (241/256, 94.140625%). No additional accuracy benefit at convergence.

Primary contrast: Anderson05, relative tolerance 1e-2, all batches successful.

| Method | Mean total NFE | Mean batch ms |
| --- | ---: | ---: |
| zero | 22.03125 | 154.477 |
| learned2 | 20.03125 | 139.057 |
| matched_local | 19.62500 | 138.040 |
| feedback_cross | 19.71875 | 140.507 |

Paired bootstrap of 32 batches after averaging each batch's three repetitions; 10,000 resamples, NumPy RNG seed 42, loop sorted by solver and tolerance, controls zero/learned2/matched_local, metrics time/calls. At the primary target cross reduces mean NFE versus zero by 10.496% (95% CI [9.431,11.473]) and mean time by 9.044% ([5.309,12.433]). Versus learned2, NFE reduction 1.560% ([0.792,2.355]); time reduction -1.042% ([-4.888,2.979]). Versus matched_local, NFE reduction -0.478% ([-1.146,0.159]); time reduction -1.787% ([-5.021,1.160]). No time superiority versus learned or capacity-matched control. These are unadjusted descriptive intervals; primary joint superiority is not established.

Other conditions, mean NFE / milliseconds / sample success:
- Anderson05 1e-3: zero 44.34375/310.201/96.875%; learned2 42.68750/289.212/96.875%; matched_local 42.28125/276.758/96.875%; cross 42.53125/294.877/96.875%.
- Broyden 1e-2: zero 34.96875/241.239/99.21875%; learned2 34.43750/235.379/99.21875%; matched_local 34.03125/238.080/99.21875%; cross 33.93750/233.032/99.21875%.
- Broyden 1e-3: zero 50.90625/366.221/96.09375%; learned2 50.34375/358.135/96.484375%; matched_local 50.06250/351.628/96.484375%; cross 50.43750/346.707/96.09375%.

Failures are included at capped cost. No independent validation of a 20% wall-time reduction. The earlier fixed-budget accuracy and residual benefits remain supported; the time-to-target outcome narrows the claim. Do not select or refit methods on these test results.

# ImageNet preflight

The pinned upstream ImageNet model uses four branches with channels 32/64/128/256, two stride-two encoder layers, a 1,000-class head, and weight normalization excluding fusion layers. Its supplied run script specifies fixed_point_iter, 26 iterations, grad 5, weight_norm. Use the same defaults and original model class, not the CIFAR constructor. Load direct or state_dict-wrapped checkpoints strictly, removing a uniform module prefix if present. No unsafe unpickling fallback. Reconstruct the original path using the shared Map adapter and compare logits on synthetic 224x224 input. This is a checkpoint/implementation check, not an ImageNet accuracy experiment.

    python -m experiments.mdeq_imagenet_preflight --device cuda --batch 1

The source is reviewed against pinned upstream; it has not been run with the external checkpoint. The full ImageNet experiment needs labeled images with validated class mapping and a separate fitting cohort. Upstream data uses DALI MXNet records; a torchvision adaptation requires documented preprocessing/mapping and baseline accuracy verification. The CIFAR coefficients cannot be assumed transferable. Do not claim ImageNet results from synthetic data or automatically download the full dataset.
