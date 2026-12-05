# MDEQ shared-warm-up training: five development seeds

2026-12-05. Input mdeq_warmups.zip SHA-256 d420d9c8affc34e641f2dca7a9ce62b6b32982c88ec8f6875e054f06a80ae35c, ZIP CRC passed. Archive has seeds 2–5 (seed 1 directory empty); seed 1 reopened from original five uploaded files. Audited all 75 continuation epoch rows, 10 warm-up rows, 43,520 batch records and 94,720 validation records. All configs complete and all methods succeeded. Same 4,096 optimizer inputs, 64 calibration inputs and 512 validation inputs across seeds; disjoint within each run. Same settings and architecture as seed 1; random initialization, two common warm-up epochs, three continuation epochs, target .01, cap 32, two refits, batch 8. All calibration references valid. Checked unique record keys, finite metrics, positive gradient norms, init NFE, NFE caps and solve+6 accounting, predictions vs labels, and recomputed per-epoch losses, accuracy, residuals, success rates, NFE, cumulative NFE/time from available logs. Deployed32 and common80 predictions differ on only one validation image (seed 3 cross epoch 3). No independent replay or weights supplied.

## Final results (mean and sample SD across training seeds)

| Method | Common accuracy % mean ± SD | Mean solve NFE | Continuation sample-map calls incl fit | Overall sample-map calls incl warm-up |
|---|---:|---:|---:|---:|
| zero | 46.9141 ± 2.4643 | 9.675521 | 192620.8 | 569452.8 |
| learned2 | 47.1875 ± 4.6396 | 8.994271 | 195001.6 | 571833.6 |
| static_cross | 46.6016 ± 3.8487 | 8.864323 | 193404.8 | 570236.8 |
| matched_local | 46.7969 ± 3.2111 | 8.596615 | 190115.2 | 566947.2 |
| feedback_cross | 45.9766 ± 3.1329 | 8.548698 | 189526.4 | 566358.4 |

All 7,680 continuation batches per method attained target .01. Maximum solve NFE zero 16, learned2 27, static 17, local 23, cross 26. Each learned arm costs 10752 sample-map calls for two calibrations; common warm-up costs 376832. Cross vs zero/learned2/static respectively: mean of paired seed percentage reductions in solver NFE 11.5953/4.9712/3.6249%, all five seeds lower; continuation including tracked calls and fitting 1.5273/2.8038/2.0194%, wins 4/5,5/5,5/5; overall incl warm-up 0.5336/0.9560/0.6811%. Ratios of means differ slightly (solver 11.6461/4.9540/3.5606%; continuation 1.6065/2.8078/2.0053%). Local and cross comparable (mean paired continuation saving cross 0.2912%).

Exploratory paired t intervals on seed percentage reductions, 95%, solver vs zero [10.0742,13.1163], learned2 [3.3024,6.6400], static [2.1620,5.0878]; continuation vs zero [-0.1225,3.1772], learned2 [1.8889,3.7188], static [1.2760,2.7629]. Five seeds only; paired two-sided exact sign test 5/5 p=.0625. No confirmatory significance claim. Accuracy cross minus zero -0.9375 pp (paired t interval [-3.0194,1.1444]); minus learned2 -1.21094 pp [-3.1312,.7094]; minus static -.625 pp [-2.1721,.9221]; minus local -.8203 pp [-1.8114,.1707]. No established accuracy improvement or noninferiority. Shared validation set across seeds, no test evaluation.

Per seed (1–5): cross final common accuracy % 49.8046875,42.578125,48.2421875,46.09375,43.1640625; zero 48.2421875,45.3125,50.390625,46.484375,44.140625; learned2 53.125,42.578125,50.5859375,46.6796875,42.96875; static 52.1484375,42.578125,48.828125,45.1171875,44.3359375; local 50.390625,44.3359375,49.21875,47.265625,42.7734375.
Continuation NFE cross 181136,176136,198552,210808,181000; zero 183264,175104,203824,216512,184400; learned2 186992,182264,205416,216360,183976; static 183864,181432,203128,214000,184600; local 181456,176016,201536,210808,180760.

## Timing

Seed 4 zero epoch 3 recorded 13298.695605 seconds versus 97.685815 and 77.332314 in epochs 1 and 2. Cause unknown; do not infer algorithmic runtime superiority. Preserve recorded value; no silent exclusion. Median continuation seconds zero228.15, learned2 233.36, static322.07, local235.94, cross237.63. Sensitivity excluding seed 4 for ALL methods gives mean zero230.24, learned2 233.12, static294.06, local241.88, cross254.40; not a controlled rerun. No reliable speedup conclusion. Timed totals include calibration/backprop/optimizer, exclude validation/checkpoint writes; NFE is not FLOPs.

## Decision

Training applicability now tested in five paired random-init development runs, not merely frozen inference. Reproducible solver-call reduction and modest calibration-inclusive work saving over learned controls, no accuracy or wall-time superiority. Next prioritize actual ogbn-arxiv results (synthetic smoke from console succeeded; real run initially failed only due to checkpoint path). Consider a separate larger training study with a locked protocol: more training inputs, longer training, tighter .001 tolerance, separately evaluated infrequent refits; predefine accuracy margin and work endpoint and use held-out evaluation only after development. No manuscript/public release changes. No new experiments performed here.
