# Trained MNIST DEQ pilot

## Contractive reference

The supplied checkpoint is a 64-dimensional model trained for five epochs with seed zero. All seven parameter tensors are finite. The effective recurrent matrix has spectral norm 0.95 and spectral radius 0.870484 (FP64 checkpoint inspection). Final training accuracy is 97.8217%, loss 0.0705034, and all training equilibria met the prescribed tolerance. The 1,000-image exploratory test subset yields 97.9% accuracy with all methods at budgets 32 and 64.

All 18,000 evaluation rows are complete, unique by seed/batch/sample/method/budget and respect the total evaluation budget. Success at budget 16 is 100% for zero and Picard warm-up and 0% for the four probe-based policies. All six policies attain 100% at budgets 32 and 64. At budget 32 mean first-hit indices are zero 9.909, Picard 13.397, search 19.533, gradient 19.531, single-scale 19.529 and multiscale 19.394. Multiscale beats single-scale on 135 images and ties on 865, but is slower in evaluation count than zero on all 1,000. The classification difference at budget 16 is one additional correct image for each probe-based policy versus zero; this does not establish a task benefit. No superiority claim is supported.

Mean batch times at budget 32 (unique batch-method-budget rows, eight batches): zero 68.128 ms, Picard 58.338 ms, multiscale 90.771 ms. Timings are exploratory and exclude shared encoder, weight computation and direction generation.

Source SHA-256:
- train_seed0.csv: 66bc5ead937268d5d6ebaf8237de2d3e456be75b5745c9b255c517cb81f01cb1
- eval_seed0.csv: bb141e7a18e7e00f66d028c9dd1a6caf5d07094c7abc3029c064d163ce483df3
- model_seed0.pt: 1f324f4649e86915939489d51f81203ad995425b38ee3db9ad9a0496bceabaae

## Less restrictive gain study

Train a fresh model on a fixed 55,000/5,000 development split of the official training set, with the gain cap prescribed by epoch: 0.95, 1.10, 1.25, 1.25, 1.25. Do not select settings on the official test set. The cap above one removes the global contraction certificate but does not establish that the trained system is locally difficult or noncontractive. Diagnose the local Jacobian norm, spectral radius and smallest singular value of the residual Jacobian on the first 256 validation examples at the best-residual states, with convergence flags. Do not interpret diagnostics at unconverged states as equilibrium diagnostics.

Forward training must reach the tolerance, otherwise preserve the previous completed epoch and report the failure. The original implicit backward remains unchanged; its conditioning outside the contractive regime is not guaranteed. Compare the same six methods on 1,000 validation images at total budgets 12, 16, 24, 32 and 64. This is a development pilot, not an independent final test. The official test subset previously used is not a fresh holdout for future tuning.

CPU smoke test passed on eight artificial inputs, including the three gain stages, a disjoint split check, local Jacobian diagnostics and a 96-row inference export. Full training and CUDA execution remain unverified. No performance claim is made for the gain study.

    python -m experiments.mnist_gain_study --device cuda --out outputs/mnist_gain_study

The original MRBI v1/v1.1 and pretrained MDEQ comparisons remain outstanding.
