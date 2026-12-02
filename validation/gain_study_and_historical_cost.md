# Recurrent-gain study and historical cost protocol

## Gain study

The supplied five checkpoints are finite and correspond to the prescribed schedule. The last effective recurrent matrix has spectral norm 1.25 and spectral radius 1.087638. Training achieved 97.8% accuracy and 100% forward convergence. All 30,000 evaluation rows are unique, complete and within budget.

On 256 validation examples, all diagnostic solves converged. Mean local map Jacobian norm was 0.881940 (maximum 1.058565; five values above one), mean spectral radius 0.485070 (maximum 0.751886), and mean smallest singular value of the residual Jacobian 0.384569 (minimum 0.167635). The global norm bound no longer certifies contraction, but the examined equilibria are locally spectrally stable and their residual Jacobians are nonsingular.

At budgets 12, 16, 24, 32, 64, zero success was 80.8%, 99.8%, 100%, 100%, 100%; multiscale geometry success was 0%, 0%, 98.8%, 100%, 100%. All methods achieved 96.4% validation accuracy at budget 32. Mean first-hit indices at budget 32: zero 11.399, Picard 14.442, search and gradient 20.932, single-scale 20.925, multiscale 20.776. Multiscale beat single-scale on 149 images, tied on 851, and lost to zero on all 1,000. Mean batch times at budget 32 were 60.837 ms for zero and 87.120 ms for multiscale; these exclude shared encoding and probe generation and are exploratory.

Input SHA-256:
- config.json: 560cb72eb0afabfdd9e19dcefb6ed483b781211bb207db9f5ee6f1e23a1e7b00
- train.csv: 30b059d819036c7aebd04446f06346148bdb0b14b6a181cd261c9d9484946814
- diagnostics.csv: f151258103ab09ddbdc651d5e22b9d57516b023dd47275c8f428d21fe646e4e7
- eval_validation.csv: 20d43b8e55bfa3f1a14a8a807bfd278dc6981015a02e5dfa463c0bd04f7671c3
- model_epoch5.pt: d1a84ffc6e209a40bd796bf9400b3ecc47897782bcea27c6828522c7047fb773

## Historical MRBI cost audit

Use the original DEQ-accuracy script's MRBI configuration, including one Gaussian probe, two starts, two continuation scales and refinement. With one probe, the antithetic option does not create a pair. Compare zero, historical and corrected base, corrected residual-only objective and the two hybrid wrappers on the frozen gain-study checkpoint. Count every residual callback, including initialization, finite-difference objective evaluations, solver attempts and final residual checks. Count analytic Jacobian callbacks separately; their cost and the wrapper's SVD checks are included in solver-region wall time, not represented by residual count. The hybrid init count is marked -1 because operations are interleaved. The CPU SciPy comparison is unrestricted, not matched-budget; it uses the archived success criterion, not the earlier RMS threshold. Encoding and classification are excluded from solver-region timing. No claim of end-to-end speed is made.

A smoke test with the supplied checkpoint and one artificial input successfully exercised all six methods. The historical base used thousands of residual evaluations despite single-digit final solver nfev; both hybrid policies bypassed MRBI. The full validation run is pending.

    python -m experiments.historical_cost --limit 64 --out outputs/historical_cost.csv

Do not tune the method further on the same development cohort solely to obtain positive results. The pretrained MDEQ comparison, historical provenance, and strictly matched time budgets remain open.
