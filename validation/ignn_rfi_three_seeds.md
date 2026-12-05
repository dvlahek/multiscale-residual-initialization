# ogbn-arxiv RFI development comparison

Received 2026-12-05, ignn_rfi_dev_s2.zip SHA-256 93031c9063e266572814ff0d8b5511617a7b9d667ee1a00cd11ddd6fc7a5bdd4, CRC passed. Despite the archive name it contains all three model seeds 0–2, each with config.json, calibration.csv, eval.csv and coefficients.pt. All configs complete and successful, validation split only, checkpoint Git blob identifiers agree with pinned CAT-MWBP models. 216 unique evaluation rows, 18 calibration rows; finite reported metrics, consistent map-call and SpMM counts, fixed budgets, independent final check, success flags and contraction bound arithmetic. All learned calibrations attain reference tolerance 1e-6 and use 99 training-subgraph map calls. Each local/static pair has 2080 coefficients and each graph/static-graph pair 3104. Model weights and coefficient contents not independently replayed. Full graph 169343 nodes, 2484941 normalized entries with loops, width32, rho .95, 5418976 coordinates. Calibration graph 90941 training nodes and 829007 entries. Same graph for all models, no independent node-replicate inference.

## Fixed-budget results

Mean relative residual across models, Anderson05 budget8: zero .01059843, picard2 .01022577, learned2 .006681589, static_graph .005591873, rfi_local .006681072, rfi_graph .003912079. Mean validation accuracy (%) respectively 67.4027,67.5280,67.4978,67.5571,67.4821,67.6141. Cross-graph correction versus static_graph mean paired relative residual reductions (%): Anderson05 budgets4,8,16,32 =37.69,30.04,20.04,13.91; Picard =37.69,27.79,13.59,0.57. All 24 cells lower, but the learned initializers at budget4 have identical returned states for Picard and Anderson, and budgets/solvers on same model are correlated. No independent 24-trial inference. At Anderson8 per-seed improvements vs static graph 29.75,30.33,30.03%; mean paired vs zero 63.08%, vs Learned2 41.45% (extra SpMM). At Anderson4 mean accuracy zero58.0814%, Learned2 62.9316%, Static-graph65.8288%, RFI-graph66.4429%; graph vs static +0.6141 percentage points. At budget32 Anderson all methods attain same mean accuracy 67.8110%, matching full-reference accuracy. Local RFI does not consistently improve on Learned2; graph context matters in this architecture. At high budgets small absolute differences near numerical precision; no universal superiority claim.

## Target experiments

All 72 target cells successful. Mean full-graph map calls / total sparse multiplications (including context):
| Solver | Target | Zero | Learned2 | Static-graph | RFI-graph |
|---|---:|---:|---:|---:|---:|
| Anderson05 | .01 | 9/9 | 8/8 | 8/9 | 7/8 |
| Anderson05 | .001 | 13/13 | 12/12 | 12/13 | 11/12 |
| Picard | .01 | 10/10 | 9/9 | 8/9 | 7/8 |
| Picard | .001 | 17.667/17.667 | 16/16 | 15.667/16.667 | 15/16 |

At Anderson .001 mean seconds zero .232847, Learned2 .162238, static_graph .164666, rfi_graph .140138; mean paired reduction vs static 14.895%. Mean accuracy graph67.7842%, static67.7965%, zero67.7942%. At Picard .001 mean seconds .017494/.015883/.016327/.015769 respectively. Do not equate NFE and total work. Each graph fit takes mean .532770s including induced graph preparation, 99 subgraph map calls and one additional subgraph SpMM. Static-graph mean .566956s. Calibration-inclusive single solve is not faster than zero. Timing one repeat per cell, identical order seed0 across model seeds; preliminary only. No claim about deployment break-even on an identical graph where equilibrium may be cached.

## Next protocol recommendation

Freeze Anderson05 budget8, graph vs equal-parameter static_graph as primary residual comparison for the held-out test-label evaluation. Preserve all original methods, four budgets, both solvers and both target tolerances; .001 Anderson target as main resource comparison. Report all results including local weakness. Three randomized timing repeats, different order seed per model, no simultaneous GPU experiments. Same checkpoints, calibration graph, ridge and solver settings. This is a recommended next run, not executed or claimed as independent graph validation: numerical residual already evaluated on the full graph, only held-out labels are new. No comparison to published IGNN-Solver performed. Stage15 manuscript and public release unchanged.

User also clarified that the anomalous 13298.7s Zero training epoch on MDEQ seed4 included laptop sleep while away. Retain original timing and document interruption; repeat all arms of seed4 under controlled conditions if timing is used. Numerical training conclusions remain unchanged; no speedup claim.
