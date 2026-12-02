# Dense DEQ training pilot

The classifier uses a two-layer trainable encoder, a dense tanh equilibrium map and a ten-class linear head. The recurrent weight has spectral norm at most the prescribed gain (strictly below one); this defines a contractive reference problem, not a difficult unconstrained MDEQ. Training uses the best-residual forward state from Anderson acceleration and implicit differentiation at that approximate equilibrium. The backward pass solves the dense transposed equilibrium Jacobian system, which is practical only for modest latent widths. Training aborts if the prescribed forward tolerance is not attained.

## Evaluation

Freeze the checkpoint. Compare zero, damped Picard warm-up, local probe search, projected residual gradient, single-scale projected geometry and multiscale projected geometry. All methods use the same Anderson continuation and total residual-evaluation budget per image. With two directions and two stages, nonzero policies use eleven evaluations including the residual at zero; all evaluated probes and trials are eligible for the best-residual state. Geometry uses projected central differences, not the original Gaussian Hadamard detector. The success threshold is RMS residual, unlike the absolute norm in earlier synthetic pilots.

The default command trains on the official 60,000 MNIST training images for five epochs and evaluates a fixed, label-independent 1,000-image subset of the official test split. This is exploratory; reserve independent validation data for any tuning before final full-test reporting. Output files include training statistics, checkpoint and paired per-image inference outcomes. Batch times include the solver and classifier head but exclude shared encoder, weight computation and random direction generation, so they are not complete end-to-end inference timings. The batch time is repeated in each sample row; aggregate unique batch-method-budget records for timing. First hit is an evaluation-index statistic, not wall-clock latency, and evaluation spends the entire budget. No performance claim is established.

## Verification

Two local CPU tests passed, including FP64 implicit-gradient agreement against 100 unrolled iterations, a training update, and exact budget accounting. The CUDA counterpart was skipped on the test host. The full MNIST run has not yet been executed.

    python -m pytest -q
    python -m experiments.mnist_deq --device cuda --seed 0 --epochs 5 --dim 64 --gain 0.95 --eval-limit 1000

Keep the output directory and checkpoint for subsequent comparisons. Use a separate output directory for other architecture configurations. The `--eval-only` flag reloads the same checkpoint and skips training.
