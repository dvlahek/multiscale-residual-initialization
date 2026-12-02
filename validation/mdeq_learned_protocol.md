# MDEQ headroom results and learned initializer pilot

The submitted headroom CSV (SHA-256 93abc3d620b8cd1933862e1ea20e25f47533475cebf5ec1bfbb8925544c35b0f) contains 3,456 complete unique rows, with exact budget and component accounting. The official forward logits matched exactly on the first batch. All deployable alternatives had larger relative residual than zero Broyden on all 128 images at each of the three budgets.

Mean relative residual at budget 20: zero 0.02265, Picard3 0.03325, secant 0.03836, branch search 0.07342, branch geometry 0.08203, spectral geometry 0.09368. No deployable policy achieved either residual success threshold on this cohort. At budget 20 all methods classified all 128 training images correctly; this is not test accuracy. Of 128 longer Broyden references, 125 met the relative 1e-3 criterion. On those 125, oracle90 at budget 10 attained mean relative residual 0.01758 versus 0.02096 for zero at budget 20. This demonstrates diagnostic headroom, not a practical speedup. Oracle computation is not available at inference.

## Next pilot

Use a frozen pretrained checkpoint and learn inexpensive shared channelwise affine predictors of the reference equilibrium from one or two Picard map outputs. Per-branch ridge regression is fitted on valid reference states only, using spatial positions as regression rows, not as independent evaluation samples. Compare to a learned scalar affine combination per branch, two Picard calls, and zero Broyden. Assess the incremental value of a one-direction local geometric correction against matched five-call Picard and residual-search controls. Also compare upstream Anderson with and without the learned two-call initializer. No test-set images are used for fitting or method selection.

The deterministic training-image permutation reserves the first 128 images for the previous pilot, indices 128:1152 for fitting (default first 256), and indices 1152 onward for development evaluation (default 128). These sets are disjoint but were already available to the original MDEQ training; independent final test data will be required. Fit cost, valid reference coverage, coefficients and sample IDs are saved. Report amortization cost separately. All inference methods include the encoder, initial map calls, solver, returned-state residual check, decoder and GPU synchronization in their budgets/timing; no actual reference state is available in evaluation.

The learned affine predictor is a baseline/candidate, not a novelty claim. The single-direction correction is not a demonstrated multiscale contribution. Its benefit must be compared directly with learned-only and equal-cost controls. Inference times are exploratory, not repeated latency results. The new code has not been run with the external checkpoint here.

Run:
    python -m pytest -q
    python -m experiments.mdeq_learned --device cuda --fit-limit 256 --eval-limit 128 --batch 8 --out outputs/mdeq_learned
