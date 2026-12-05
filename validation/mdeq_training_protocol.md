# Training with residual-feedback initialization

This is a new development experiment, separate from the frozen inference comparisons. The aim is to determine whether initialization remains useful as the implicit operator changes during optimization. All methods, including the static and local controls, are retained regardless of the results.

## First experiment: pretrained MDEQ fine-tuning

Use the CIFAR-10 large checkpoint and pinned TorchDEQ revision from the previous study. Start every method at exactly the same weights. Update all encoder, implicit-layer and classifier parameters with AdamW (learning rate 1e-5, weight decay 1e-4, gradient clipping at 1). Keep normalization running statistics fixed and use eval mode, with gradients enabled. This is end-to-end parameter fine-tuning, not training from scratch or a reproduction of the published MDEQ training recipe. Use five damped phantom-gradient steps (tau 0.7) after the numerical solve, for every method.

Methods: zero, Learned2, Static-cross, RFI-local* and RFI-cross. The latter three have matched fitted coefficient counts for the appropriate branches; zero has no fitting cost. All use the guarded Anderson05 solver. Fit the learned methods separately for their own evolving model using the same unlabeled calibration examples. Refit at the beginning of each epoch. Count all calibration calls and elapsed time, including failed references. Reuse reference states in the two-stage fit; this is a cost-accounted implementation of the same nominal objective. No gradient passes through the initializer or solver trajectory.

The pilot uses 1,024 optimizer-training images, 64 calibration images and 256 validation images from disjoint subsets of the official training set, fixed permutation seed 60271. Two epochs, batch size 8, seed 1. No test-set images or data augmentation. Each forward solve has 18 evaluations including initialization and the independent final residual check. The five tracked calls and one post-gradient-state check add six further evaluations. Report total sample-map calls and training time, including fitting, plus validation accuracy and residuals using both the deployed initializer at 18 and a common zero-initialized 40-evaluation solver. Do not select the best epoch by the test set. The latter common readout helps distinguish improved training parameters from improved inference initialization.

Run from repository root:

    python -m experiments.mdeq_training --out outputs/mdeq_training_pilot --seed 1 --epochs 2 --train-limit 1024 --fit-limit 64 --val-limit 256 --batch 8 --solve-budget 18

A separate target-limited pilot (not a replacement for the fixed-budget comparison) uses the same arguments with --target 0.01 and a new output directory. In target mode retain failed solves and actual capped calls. No claim of training speedup without including fitting and comparing accuracy and success. Report all failures.

Inspect config.json, epochs.csv, steps.csv, validation.csv and failures.csv if present. The pilot is only for feasibility and measuring drift/overhead; no significance or test-generalization claim. Next freeze a larger confirmatory experiment with multiple paired seeds and a separate evaluation partition before accessing its outcomes. The goal is comparable held-out accuracy at lower total training work/time, or better accuracy at a matched total computational budget. If the fine-tuning pilot does not establish feasibility, investigate failure causes on development data rather than tuning on the test set. A separate common-warmup/from-scratch MDEQ experiment is needed to address training from initialization; the pilot does not close that question.

The script has been source-reviewed but has not been run on the pretrained checkpoint. Keep the existing inference results and public release unchanged.
