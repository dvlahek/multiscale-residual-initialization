# Single-calibration training sensitivity: completed five-seed results

2026-12-06. Input 1-5.zip SHA256 b5b4400f287e3c7196bb15bd61ef239bc7fe79cf0fb9f4654913bd36984a85d9, CRC passed. All five configurations completed and all methods succeeded. Checked 75 continuation epoch rows, 10 warm-up rows, 43520 batch records and 94720 validation records. Unique record keys, finite numeric values, positive gradient norms, initialization accounting, solve+6 accounting, cap32 and warm-up40 verified. Recomputed epoch train counts, accuracy, loss, solve and post residual, target sample/batch rates and common validation accuracy/residual from raw records; checked cumulative NFE/time and validation IDs. Every learned arm has one valid 64-sample calibration at epoch1 (5376 sample-map evaluations); no calibration at epochs2/3. No failed arms.

Compared all five original configurations against new configs. Only differing fields are out, upstream, refit_every (2 to 3), warmup_seconds and warmup_sha256. All five warm-up artifact hashes differ. Identical sample IDs, settings, seed and method order within corresponding runs. Thus comparisons within new runs are primary; comparisons between schedules are exploratory and do not isolate calibration frequency from differences in warm-up states. No independent checkpoint replay.

| Method | Mean solver NFE | Mean continuation sample-map calls incl calibration | Mean overall calls | Final common accuracy %, mean ± sample SD | Failed target batches /7680 | Mean continuation seconds |
|---|---:|---:|---:|---:|---:|---:|
| zero | 9.968620 | 196222.4 | 573054.4 | 45.078125 ± 1.046336 | 13 | 386.901223 |
| learned2 | 9.579818 | 196820.8 | 573652.8 | 45.5078125 ± 3.363120 | 8 | 370.315455 |
| static_cross | 9.445573 | 195171.2 | 572003.2 | 44.5703125 ± 1.969657 | 10 | 350.650034 |
| matched_local | 9.316146 | 193580.8 | 570412.8 | 47.109375 ± 2.333147 | 15 | 344.041957 |
| feedback_cross | 9.213281 | 192316.8 | 569148.8 | 43.671875 ± 2.238012 | 10 | 346.584107 |

All target failures in seed2; each failed batch has one failed sample. Target attainment cross 7670/7680 (99.8698%), zero7667/7680, learned2 7672/7680, static7670/7680, local7665/7680. All methods retained; capped failures included in cost.

Mean paired reductions (cross vs zero/learned2/static/local), solver NFE: 7.269921/3.995125/2.657183/0.893788%; continuation including fit: 1.813080/2.339000/1.526535/0.572930%; overall including common warm-up: 0.659040/0.789973/0.505824/0.211519%. Continuation cross wins 4/5,5/5,5/5,3/5. Accuracy differences in pp: -1.40625/-1.8359375/-0.8984375/-3.4375. No statistical noninferiority claim. Cross vs original two-refit cross final mean accuracy 43.671875 vs45.9765625, difference -2.3046875 pp (exploratory across rerun warm-ups).

Per-seed continuation costs (seed1..5): cross 209448,216432,174968,179000,181736; zero211608,227728,172208,180000,189568; learned2 211600,220768,180400,186232,185104; static209504,218408,179168,182656,186120; local209232,222528,174400,179192,182552. Cross-vs-zero paired savings 1.02076,4.96030,-1.60271,0.55556,4.13150%. Cross final accuracy % 42.96875,44.921875,42.3828125,46.875,41.2109375; zero43.9453125,44.53125,44.53125,46.2890625,46.09375; learned2 44.53125,42.7734375,44.7265625,51.3671875,44.140625; static44.53125,41.9921875,44.921875,47.4609375,43.9453125; local48.2421875,43.359375,47.4609375,49.609375,46.875.

Timing: mean paired cross reduction vs zero9.841994%, dominated by seed1 39.33434%; remaining seed2..5 effects 4.93075,-2.26903,2.72740,4.48651%. Mean paired vs learned2/static/local6.65519/1.13615/-0.90824%. Seed1 shows large runtime variations, no robust wall-time claim. NFE is not FLOPs. Counted elapsed training/fit time across five shared warm-ups and 25 continuation arms 11759.0s, excludes validation and checkpoint writes.

## Locked gate decision

FAIL for main-text prominence. Required mean continuation saving >=4% vs zero, observed1.813%; required accuracy no worse than -1pp vs each of zero/Learned2/Static, failed vs zero and Learned2; required all batches reach target, failed. Positive continuation saving vs Learned2 and Static-cross passes. Compared with original two-refit study (11.5953% solver,1.5273% continuation,0.5336% overall, -0.9375pp cross vs zero, all targets hit), the new results do not materially strengthen training claim. Retain original main result, report this sensitivity briefly with all five methods in supplement, no further experimental escalation. Do not select local as a new primary on basis of observed accuracy. No manuscript changes or public binary publication in this work unit.
