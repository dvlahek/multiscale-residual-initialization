# MDEQ training from random initialization

The pretrained fine-tuning experiment established feasibility but all validation images were already correctly classified. This experiment starts from random parameters and reserves a disjoint validation set before any optimizer step. It does not use a pretrained checkpoint.

The pinned large CIFAR-10 MDEQ architecture, normalization and phantom-gradient implementation are retained. For each seed, all methods share one zero-initialized warm-up trajectory (two epochs by default) and its optimizer state. Encoder and classifier batch normalization statistics are updated during warm-up; the implicit stage is in evaluation mode. During subsequent calibration and training the running statistics are fixed and all trainable parameters are updated. The same five phantom steps, damping 0.7, AdamW learning rate 3e-4, weight decay 1e-4, and gradient clipping at 1 are used. This is a controlled end-to-end parameter-training experiment, not a replication of the upstream full training schedule.

Development split: 4,096 optimizer inputs, 64 unlabeled calibration inputs, and 512 validation inputs, all from the official training partition, disjoint and fixed by seed 70439. No official test images are accessed. No augmentation. The warm-up uses 40 map evaluations per input, followed by five tracked evaluations and one check. The continuation uses up to 32 map evaluations with the same relative residual target 0.01, or a separately specified fixed budget. Count initializer and independent checks, all calibration map evaluations, the five tracked evaluations and the post-phantom check. Backward propagation and optimizer time are included in training seconds; NFE is not a FLOP measure.

Compare zero, Learned2, Static-cross, RFI-local* and RFI-cross, with the same refit schedule (initial and every two continuation epochs by default). For each method fit its own coefficients using the evolving operator; the warm-up network and AdamW state are restored identically. Validation reports both deployed fixed-budget inference and a common zero-initialized 80-evaluation readout (not assumed exactly converged). The common readout is the primary downstream endpoint; record its residual. Accuracy, training and calibration work, target attainment and failures are all retained. Charge warm-up once per algorithm in cumulative totals. Timed totals exclude validation and checkpoint writes. A failed calibration or training step is a failed arm, not an excluded unfavorable result.

First smoke:
    python -m experiments.mdeq_warmup_training --out outputs/mdeq_warmup_smoke --train-limit 16 --fit-limit 8 --val-limit 8 --warmup-epochs 1 --epochs 1 --batch 2

If feasible, run the development experiment:
    python -m experiments.mdeq_warmup_training --out outputs/mdeq_warmup_s1 --seed 1

Development objectives: comparable common-readout validation accuracy with lower cost, or higher accuracy at a comparable cumulative resource level. No confirmatory significance claims from this single development seed. If a valid calibration is not possible with the fixed reference criterion, investigate on development data and record that failure. No training generalization or acceleration claim before a separate larger, multi-seed protocol with held-out evaluation and all costs. The original paper and public release are not changed.
