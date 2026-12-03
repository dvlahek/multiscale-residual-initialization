# Dense MRBI reduction trial — completed development results

Date: 2026-12-03. Protocol: dense_mrbi_reduction_protocol.md. Source implementation eaf8035, JSON fix 55d34cc. Direct Python inspection of uploaded six artifacts.

## Integrity and provenance
SHA-256:
- config.json: 42c7e6c2f368c82105fa14a32f62ebc7ebe35b89d88026349c4bd598da19d13f
- eval.csv: 5f82c42f06fa84aa34ad6045f61c42bc98d69d210eceea6b930aca90e5e9752d
- fit.csv: b5265f68b22cdf72c6112c503fa02dceaa7d5be7bcfbfbb43f5eb1e050db69bb
- moments.csv: 9ab03cd487936b77814d66cc305f81b3240a8631bd6caccfe0e347894eee2031
- operators.npz: ae84e873a3b15cd8814de5df2ba17f73b1c397973054782075b662212cd80169 (matches config)
- references.csv: 57a4108fc4caa0eac14cc84e408e27f32b3803444a0af3c4f61bf898efe34522

Completed=true; all five seeds eligible. 11,520 rows, 128 per seed/budget/method; no duplicate evaluation keys, all total budgets respected and component sums consistent, zero online J, one final evaluation, init 0 or 2 as specified, finite residual/time, success exactly residual<=1e-8. Eval IDs match config and disjoint from fit and excluded previous IDs. 40 moment rows, 640 reference rows with unique seed/input keys and reference validity matching evaluations. All 40 operator perturbation inequalities hold as recorded. NPZ loaded with allow_pickle=False, 30 finite arrays. User previously reported 3 original tests passed; the new serialization test has not independently been observed passing. No raw artifacts committed. This is development on previously screened map seeds, not independent confirmation.

## Performance
All methods evaluated on 640 seed-input cells at each budget. Success (%), mean absolute residual, mean total F:

| budget | method | success % | mean residual | mean F | mean log10 residual |
|---:|---|---:|---:|---:|---:|
|40|zero|11.09375|.32400711|39.771875|-3.01120024|
|40|learned2|47.34375|.06299682|39.1109375|-6.45582168|
|40|beta|48.75|.05917849|39.1375|-6.45478511|
|40|rfi|64.0625|.04848267|38.3046875|-7.07987250|
|40|rms|59.375|.04239438|38.3875|-6.91104061|
|40|multi|59.0625|.04660594|38.3734375|-6.85850453|
|80|zero|60|.08309109|61.8796875|-5.53195219|
|80|learned2|95.9375|.00328228|44.9515625|-8.26168045|
|80|beta|95.78125|.00290575|44.75|-8.29575864|
|80|rfi|96.09375|.00280947|42.85625|-8.33978408|
|80|rms|96.875|.00257272|43.0890625|-8.37042286|
|80|multi|96.5625|.00198730|43.259375|-8.32597858|
|160|zero|64.21875|.04225274|91.2046875|-5.86319316|
|160|learned2|96.71875|.00102218|47.728125|-8.31791109|
|160|beta|97.03125|.00088058|47.190625|-8.33546810|
|160|rfi|96.71875|.00186967|45.521875|-8.36085096|
|160|rms|97.65625|.00076938|45.1859375|-8.42208424|
|160|multi|97.34375|.00093948|45.5359375|-8.36767611|

Primary gate FAILS both conditions: multi minus RMS success -0.3125 percentage points (0 rescues,2 hurts); mean paired log10 residual reduction RMS-minus-multi -0.044444; mean F reduction -0.1703125. Required >=+2 pp and >=+.05. Seed success differences pp [-.78125,0,-.78125,0,0], log gains [-.021836,-.020633,-.056942,-.049709,-.073102]. Lower arithmetic mean residual at80 does not reverse decision. RFI at40 vs zero +52.96875 pp (359 rescues/20 hurts), learned2 +16.71875 pp (129/22), beta +15.3125 pp (126/28), RMS +4.6875 pp (66/36), multi +5 pp (68/36). These are secondary development contrasts, not prespecified independent tests. At80 RFI mean F 42.856 vs zero61.880 (30.74% fewer), but single-pass timing noisy (RFI .3986ms vs zero .4091ms, RMS .2819ms); no latency superiority asserted. Budget cap not equal realized F. No labels/readout or classification experiment.

## Reference roots and cost
Fit valid 126/124/120/128/126 of128 =624/640. Actual shared offline F 153,129 (reference31,449, feature1872, shared probes119,808), J4191; sum measured fit seconds .242808. Standalone augmented method would use 12 extra observations per valid sample, not the full diagnostic sweep. Separate eval reference diagnostics 33,329 F,4517 J, 628/640 valid; these are not inference costs. At80 multi618 successes,607 with valid reference,544 match reference within1e-4; RMS620 successes,609 with valid reference,545 match. All618 joint successes share the same greedy root cluster (zero differing cluster IDs). This suggests the primary comparison does not simply switch roots among joint successes, not proof of uniqueness/basin identity. Some successful solutions differ from diagnostic reference; no downstream accuracy claim.

## Mechanism
Median relative differences across five seeds (paired all-directions-at-all-scales bank vs RMS):
| t | Gram | cross | operator | absolute operator Frobenius |
|---:|---:|---:|---:|---:|
|.125|.000075|.000015|.000408|.003621|
|.25|.001067|.000227|.002248|.018222|
|.5|.010204|.003059|.013307|.095061|
|1|.043497|.023309|.052200|.301023|

First-three-t log-log slopes of medians: Gram3.54048, cross3.84574, relative operator2.51434, absolute operator2.35725. Across all four:3.07762,3.56139,2.35670,2.15155 respectively. Matched-cost multi (random balanced scale assignment) corresponding first-three slopes Gram1.62880, cross1.96160, relative operator.11228, absolute operator-.09731; at t=1 median relative operator gap9.8557%, versus paired5.2200%. Finite-sample moment mismatch and inverse conditioning can affect operator behavior. Do not assert observed fourth-order scaling of the operator. Earlier fixed-C smooth tanh loss gaps near order4 and these moment curves provide supporting evidence for asymptotic matched-moment theory, but tested t values not necessarily asymptotic; the algebraic upper bound holds, is loose (median paired absolute bound15.7107 vs actual .3010 at t=1), and is not convergence certification. Need rigorous assumptions (smoothness/integrable moments, uniform positive ridge lower bound as t->0, structured operator formulation, data-dependent ridge), not proof by empirical slope.

## Decision
Per prespecified gate and owner revision scope: stop exploratory multiscale performance searching. No dense independent confirmation of multiscale because development failed. Keep negative outcomes. Compact theory correction and reduction explanation in existing MRBI manuscript; do not claim multiscale augmentation needed or superior. Strong budgeted residual-feedback development signal justifies retaining the extension, but remains different from original online MRBI. Next focus direct reviewer closure, independent scalar feedback control on untouched CIFAR test cohort, verify original MRBI vs matched total budget multistart including Jacobian/SVD/attempt costs, and assess whether small training-in-loop experiment is necessary. No new experiment, manuscript edits or editor contact in this work unit.
