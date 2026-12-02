# Localized pilot and secant transport

The submitted localized pilot (CSV SHA-256 84728f386eb6ad99ae79bc1fc809a328e3d952ea82e89991def6594cb0dd48a2) contains 6,400 complete unique rows, exact map budgets and exact component accounting. The 128 evaluation IDs match the configuration.

Mean relative residual reduction of history_learned versus anderson_learned at budgets 10, 14, 20, 32, 40: 19.24%, 23.76%, 25.69%, 38.11%, 43.19%. Paired bootstrap 95% intervals (10,000 resamples, seed 42): [17.04,21.51], [21.43,26.03], [22.01,29.25], [31.69,42.63], [38.24,46.03]. Paired wins: 119,125,127,128,128 of 128. Relative successes at budget 32: 113/128 versus 106/128; budget 40: 125/128 versus 122/128. No absolute successes. All classification predictions correct on this development cohort.

Absolute ridge with the same safeguards and best-state selection is almost indistinguishable from relative ridge (mean residual 0.000556 versus 0.000549 at budget 40). Recycling increases mean residual at all budgets (22.72% at budget 10). Locality regularization has negligible effect; multiscale locality provides no benefit. Timing is exploratory: at budget 40 history learned 219.38 ms versus upstream learned Anderson 219.92 ms per batch of eight.

## Next pilot

The upstream Anderson routine evaluates residuals at X but updates the returned best state using F(X). Capture the real upstream trajectory and compare returning its best evaluated X (excluding the first two calls as upstream does), then include those two calls. This changes neither the trajectory nor map count; the final independent residual evaluation remains charged. Compare absolute ridge without the step bound, absolute ridge with the existing bound, and relative ridge with the bound. This isolates output selection, safeguard, and ridge effects without attributing them to multiscale geometry.

A new candidate estimates residual Jacobian action from the same history, using displacement differences S and residual differences Y relative to the latest state. For R=f-z, define Jhat=-I+(Y+S)(S^T S+eta I)^(-1)S^T. For shared Anderson weights w, xbar=Xw, rbar=Rw, construct q=rbar or the four branch-supported components of rbar. Estimate D=Jhat Q and choose damping beta around one by regularized least squares for rbar+D beta. Clip beta to [0.25,1.75] and accept it only if the model objective is no worse than the unit step. This is a local model, not an actual-residual or convergence guarantee. The update is xbar+Q beta. No additional map probes; extra tensor operations and timing are charged. Fixed damping 0.5 and 1.5, unit damping, and scalar transport are controls. The branch candidate also runs from zero. The initial learned predictor is unchanged.

Adaptive Anderson damping and multisecant methods are established: see Non-stationary Anderson acceleration with optimized damping (https://arxiv.org/abs/2202.05295), and Fang and Saad, Two classes of multisecant methods for nonlinear acceleration (https://doi.org/10.1002/nla.617). Do not claim novelty merely for adaptive damping. The specific branchwise history-based transport must earn any claim through comparison and literature review.

Use a new disjoint development cohort at permutation offset 4224. Check checkpoint/predictor provenance and exclusion of prior fitting and evaluation IDs. Budgets 10,20,40. Every method includes the final independent residual check. Mean beta and absolute deviation are batch-level diagnostics repeated in sample rows; deduplicate before aggregating. No test-set selection. The new implementation has not been executed with the external checkpoint in this environment.

    python -m pytest -q
    python -m experiments.mdeq_transport --device cuda --limit 128 --batch 8 --out outputs/mdeq_transport

Decision gate: if branch transport does not beat scalar transport and the matched global history control, do not claim a multiscale advantage. If the upstream gap is explained by returned-state selection, report that explicitly. Do not select solely on exploratory p-values.
