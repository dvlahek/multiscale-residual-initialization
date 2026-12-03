# ImageNet baseline results

Baseline supplied by the user: 1,000 official ILSVRC2012 validation images, deterministic cohort seed 97154, batch size 2. CSV SHA-256: 5c805d652249a5d4ce8753c22ec6db772afdd4b8b059098eb64b4101fa457b7b. All 1,000 rows are finite, complete and unique. CSV sample order matches baseline_ids exactly; baseline and planned evaluation IDs are disjoint. Top-1 flags agree with predictions and labels.

Pinned TorchDEQ revision 4f6bd5fa66dd991cad74fcc847c88061764cf8db; checkpoint SHA-256 5894904aebc1a9fef4123b58432f176475945b84783bb77a98e5bc5464e232b9; WNID mapping SHA-256 624954f06d059ddd477ab500dc059cf2628ac01e441d8a648d1dc6fbfe504c5a. Configuration reports exact first-batch real-image replay agreement (maximum logit difference 0.0). Top-1 76.4%, Top-5 92.3%; the upstream reported Top-1 is 75.7% on its benchmark. The smaller cohort and different preprocessing do not establish exact full-benchmark replication or improved accuracy. The baseline sanity gate passes.

All 1,000 rows use 27 map calls (26 iterations plus final check). Mean absolute residual 13.657916; mean relative residual 0.056617, median 0.050531, minimum 0.013450, maximum 0.243717. No sample reaches relative tolerance 1e-2 or 1e-3. Thus classification accuracy is high despite non-negligible equilibrium residual; this does not demonstrate initializer superiority or imply a particular accuracy gain from lowering residuals.

Proceed under the existing fixed ImageNet protocol. No changes to candidate architecture, controls, cohorts or budgets. Fit on reserved validation calibration IDs if training archive is unavailable; label the final cohort a held-out validation subset. The reference-coverage gate remains 80%, with Broyden cap 120 and relative residual threshold 1e-3. If it fails, do not relax it after inspecting evaluation outcomes.

    python -m experiments.mdeq_imagenet --stage experiment --data "E:/datasets/imagenet" --device cuda --batch 2 --fit-split val

Record config.json, eval.csv, predictors.pt and feedback.pt. If fitting stops at the reference gate, retain its config and terminal output. Raw CSV and fitted artifacts are not included in this commit.
