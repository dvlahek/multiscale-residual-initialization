# Single-calibration sensitivity during MDEQ training

Locked 2026-12-06 before any new runs. Stage21 remains the manuscript baseline. This is a limited exploratory sensitivity study on the existing development partition, not a new held-out confirmation. The five-seed results in validation/mdeq_warmup_training_five_seeds.md motivate the study.

## Settings

Use experiments/mdeq_warmup_training.py unchanged at source commit 0eed9ab66da7a2b8973fc77e3fbf383cc43302d6. The only experimental setting changed from the completed five-seed protocol is refit_every=3 instead of 2. Because continuation lasts three epochs, learned methods calibrate at epoch 1 only. All five methods (zero, learned2, static_cross, matched_local, feedback_cross) are run for each seed 1 through 5. Zero is rerun as the contemporaneous control. The architecture, pinned TorchDEQ revision 4f6bd5fa66dd991cad74fcc847c88061764cf8db, split seed70439, exact fit/validation/training IDs, data order seeds, 4096/64/512 sample counts, batch8, two common warm-up epochs, three continuation epochs, warmup budget40, continuation cap32 and target0.01, common-readout cap80, normalization, optimizer and phantom-gradient settings are unchanged. Recheck all config fields and split identities against original records. No pretrained parameters or official test examples. No hyperparameter search, no early selection of favorable seeds.

Each new run repeats the original seed's warm-up and restores its own shared model/optimizer state for all five methods. Compare the newly generated warmup hashes to the old hashes when available. Hardware nondeterminism may prevent byte-identical warm-ups, so comparisons among methods within a new seed are primary. Comparison against the older two-calibration results is exploratory, especially if the saved warm-up hashes differ. Record all failed runs and any environmental interruptions. No simultaneous GPU runs.

## Primary descriptive endpoint

Continuation sample-map calls including initialization, solver work, final checks, five tracked evaluations, and all calibration calls. For each seed and each comparator compute 100*(1 - continuation_cost_RFI_cross/continuation_cost_comparator). Report all five seed differences and their mean, for zero, learned2, static_cross and matched_local. Also report total counts including shared warm-up, solver-only calls, measured elapsed times including fitting and optimizer work, target attainment, and final common-zero-readout accuracy and residual. Retain all methods and seed results. Time excludes validation and checkpoint writes. Do not equate NFE to FLOPs or wall time. Report timing interruptions and distinguish wall-time findings from evaluation count savings.

## Preselected threshold for prominent main-text reporting

All five seeds and all five methods must complete with valid calibration, finite logged metrics and no loss of target attainment relative to the original protocol (all continuation batches met target). The mean paired continuation reduction versus contemporaneous zero should be at least 4%; mean paired reductions versus contemporaneous Learned2 and Static-cross should be positive. The mean paired common-readout accuracy difference for cross versus each of zero, Learned2 and Static-cross should be no worse than -1 percentage point. Also compare cross accuracy versus its earlier two-refit counterpart and report any additional loss. The 1 pp margin and 4% threshold are practical descriptive criteria chosen before these new runs, informed by previous results, not formal statistical noninferiority bounds or statistically calibrated decision thresholds. With only five development seeds and a shared validation partition, do not claim independent confirmation or statistically established noninferiority. A negative or incomplete outcome will be recorded briefly in the supplement rather than used to support a stronger claim. If all criteria are met, add at most one or two sentences to the main text and detailed results to supplement. Retain all existing results and keep main paper at 12 pages. No other new experiments are planned for this revision.

The original program already implements this schedule. No new algorithm or source modifications are needed. The command from the repository root in PowerShell is:

```powershell
foreach ($s in 1..5) {
    python -m experiments.mdeq_warmup_training --device cuda --seed $s --refit-every 3 --out "outputs/mdeq_singlecal_s$s"
    if ($LASTEXITCODE -ne 0) { throw "Seed $s failed. Preserve its logs and investigate before continuing." }
}
```

Use new output directories. Preserve config.json, warmup.csv, epochs.csv, steps.csv, validation.csv and failures.csv if present, plus local warmup.pt and latest checkpoints. Send logs, not model weights, for analysis. No new runs executed as of protocol lock.
