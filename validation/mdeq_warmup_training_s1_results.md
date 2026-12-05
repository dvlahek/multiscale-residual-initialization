# MDEQ random-initialization warm-up development run, seed 1

Received 2026-12-05. Input SHA-256:
- epochs(1).csv: fff515dd9c2bdc313aa9d5201433a6693b61eb66bb6ef7b7eb89e865d786259d
- steps(1).csv: 6e1e1bd7e74f577be03aee7ee04853316490e39fe4fee8c4a01959d7bc64e527
- validation(1).csv: c494805d11b7763b72caf7ca7a26ad8c676e371c0e6060bbc6af245700cba96c
- warmup.csv: 72d06969d4593192edcd438f884ebae1d07c923ba82cff8ea063f126fc14ecbc
- config(20261205-103530).json: ab3ad869c4742eff97aed950a9c9e943beeb6af1a275d3323943918abc4ab6ad

Config completed=true, all_methods_succeeded=true. 4,096 optimizer inputs, 64 calibration inputs, 512 validation inputs, all disjoint (4,672 unique IDs); two common warm-up epochs, three continuation epochs, batch eight, cap 32 and target .01, fit at epochs 1 and 3. Random weights, no pretrained checkpoint. Common validation budget 80. The 15 continuation epoch rows, 2 warm-up rows, 8,704 unique batch records and 18,944 unique validation records are internally consistent. Recomputed all epoch training losses, residuals, success rates, NFE and validation means from batch/individual logs. Checked finite metrics, positive gradient norms, NFE caps, init call counts and total NFE=solve+6. All validation IDs and labels consistent. All method predictions at epoch zero have equal accuracy 42.3828125%. All 15 method-epoch cells have exactly identical deployed32 and common80 predictions (not merely equal accuracy). No official test evaluation. Weights not supplied; no independent replay.

| Method | Final common accuracy | Overall NFE incl warm-up | Overall seconds | Continuation NFE incl fit | Continuation seconds incl fit | Mean solve NFE per input |
|---|---:|---:|---:|---:|---:|---:|
| zero | 48.2421875% | 560096 | 707.293458 | 183264 | 228.154931 | 8.9140625 |
| learned2 | 53.125% | 563824 | 707.044098 | 186992 | 227.905570 | 8.3424479167 |
| static_cross | 52.1484375% | 560696 | 828.941529 | 183864 | 349.803001 | 8.087890625 |
| matched_local | 50.390625% | 558288 | 760.729546 | 181456 | 281.591018 | 7.8919270833 |
| feedback_cross | 49.8046875% | 557968 | 704.894274 | 181136 | 225.755747 | 7.8658854167 |

Shared warm-up 376832 sample-map calls and 479.1385278 seconds. Each learned arm has 10752 sample-map calibration calls across two fits (64/64 valid per fit). All 1536 continuation batches per method met .01 target, none reached cap. RFI-cross solve NFE reduction 11.7587% vs zero, 5.7125% vs Learned2, 2.7449% vs Static-cross. Including tracked calls and fitting, continuation reductions 1.1612%, 3.1317%, 1.4837% respectively; overall including warm-up 0.3799%, 1.0386%, 0.4865%. Overall time vs zero -0.3392%, continuation -1.0516%. Timings vary substantially, one seed only, no confirmed speedup. Training time includes backward/optimizer but excludes validation and checkpoint writes. Map counts not total FLOPs.

RFI-cross common accuracy +1.5625 pp vs zero, -3.3203125 pp vs Learned2, -2.34375 pp vs Static-cross. Exploratory exact paired McNemar tests on the same 512 validation images: cross vs zero 39 gains/31 losses p=.402963; cross vs Learned2 23/40 p=.0429565 (unadjusted); cross vs static 30/42 p=.194505. Matched local vs zero 36/25 p=.200031. These quantify a single seed's predictions, not training-seed robustness or a confirmatory test; do not claim superiority or noninferiority. Learned2 vs zero 38/13 p=.000621. Warm-up accuracy 29.4922%, then 42.3828%. All methods reach target but learned controls have higher final accuracy. RFI has demonstrated feasibility and modest calibration-inclusive map savings, not a practical accuracy-efficiency advantage.

Next: repeat unchanged development protocol for seeds 2–5, retain all outcomes and use seed-paired summaries. No change to hyperparameters based on this seed alone. Larger dataset/longer training and tighter target may be a separate prespecified study; no test-label access until locked protocol. Continue IGNN development in parallel on a separate device or sequentially for valid timing. No manuscript changes.
