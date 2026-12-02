# Historical MRBI cost on a frozen MNIST DEQ

Checkpoint: final recurrent-gain development model (64 latent dimensions). Solver: SciPy hybr. Cohort: first 64 examples of the fixed development validation ordering. All 384 rows are complete and unique by sample and method. All six policies converged and returned identical predictions for every example (63/64 correct).

| Policy | Mean final nfev | Mean total F calls | Mean J calls | Mean solver-region time (ms) | MRBI activations |
|---|---:|---:|---:|---:|---:|
| Zero | 22.50 | 23.50 | 2 | 0.805 | 0 |
| Historical base | 8.234375 | 4968.453125 | 2 | 197.164 | 64 |
| Corrected base | 6.625 | 8623.09375 | 2 | 341.262 | 64 |
| Corrected residual-only | 6.625 | 4294.53125 | 2 | 151.768 | 64 |
| Historical hybrid | 22.50 | 24.50 | 3 | 1.294 | 0 |
| Corrected hybrid | 22.50 | 24.50 | 3 | 1.208 | 0 |

The corrected base reduces final solver nfev by 70.56% while increasing total F calls 366.94-fold and mean solver-region time 423.82-fold relative to zero. The residual-only control has the same mean final nfev at roughly half the total F calls of the corrected base. Neither hybrid activates the detector. All policies attain the historical success tolerance. Lower final residuals do not establish an accuracy benefit.

These are unrestricted CPU solver-region measurements, not matched wall-time results. Encoding and classification are excluded. The cohort is small, locally stable and not representative of all implicit models. Timing lacks repeated latency measurements. No efficiency or superiority claim is supported on this cohort.

Source: historical_cost.csv (SHA-256 `91031adca535de958cb2cbc35b31c9581ff8261763a79305a576d95fb59b1535`).
