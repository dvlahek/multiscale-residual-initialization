# R2.5 weight initialization: results

Input config SHA-256 7ad2e9eafa00f43a5b915a4306f9ed03ba9bc2bf6d8ca77d9b3b98c5715cc28d; evaluation CSV 2decca0274db7f80620693e27b3621133a8bcd580a99102c6c5a4ef5c7892855; fit CSV 9e48e519225a591698ab243a7caf8bd5f86e9ae2bba7113341e550fea67175e0. All 13,440 planned rows, 1,920 sample-map cells with seven methods each, zero duplicate keys. 12,992 executed, 448 intentionally unexecuted learned-policy rows with missing residuals because the predeclared 80% reference coverage gate failed. No missing residual on executed rows, no infinities, no successful row with residual >1e-8. Fitting and evaluation IDs disjoint, evaluation IDs agree with configuration. 60 fits, 53 pass; 7 failures all GOE: scale .7 seed0; scale 1 seeds1,2,3; scale 1.6 seeds2,3,4. Total valid references 7297/7680; successful fits 6646/6784. All fitting attempts together cost 268085 F calls, 39957 J calls, 19938 feature-map calls and 3.131586 s (shared fitting of both learned controls, including failures). Successful fits alone cost 174355 reference F, 25210 J, 19938 feature F and 2.092899 s.

## Primary original MRBI comparison, unrestricted cost

Success rates (%) across five matrix seeds and 32 common inputs per seed. Method order zero, v1_base, v1_hybrid, v1_1_base, v1_1_hybrid.

| Ensemble | Scale | Zero | Original base | Original hybrid | Corrected base | Corrected hybrid |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Gaussian | .3 | 100 | 100 | 100 | 100 | 100 |
| Gaussian | .7 | 100 | 100 | 100 | 100 | 100 |
| Gaussian | 1 | 96.875 | 87.5 | 96.875 | 84.375 | 96.875 |
| Gaussian | 1.6 | 65 | 53.75 | 66.25 | 51.25 | 66.25 |
| Orthogonal | .3 | 100 | 100 | 100 | 100 | 100 |
| Orthogonal | .7 | 100 | 100 | 100 | 100 | 100 |
| Orthogonal | 1 | 100 | 100 | 100 | 100 | 100 |
| Orthogonal | 1.6 | 88.75 | 86.875 | 89.375 | 86.875 | 89.375 |
| GOE | .3 | 100 | 100 | 100 | 100 | 100 |
| GOE | .7 | 63.75 | 46.25 | 65 | 39.375 | 64.375 |
| GOE | 1 | 26.25 | 21.25 | 29.375 | 19.375 | 29.375 |
| GOE | 1.6 | 30.625 | 28.125 | 34.375 | 26.875 | 34.375 |

Original standalone never improves aggregate success in any of 12 conditions. Six ties and six lower. Across all 1920 instances zero 1554 successes (80.9375%), original base 1478 (76.9792%, 16 rescues/92 hurts), corrected base 1453 (75.6771%,15/116), original hybrid 1570 (81.7708%,16/0), corrected hybrid 1569 (81.71875%,15/0). Mean total F per instance respectively 23.312,2094.889,3300.294,481.205,688.313 (order zero, original base, corrected base, original hybrid, corrected hybrid). Base cost ratios ~89.86 and 141.57 relative to zero. Mean runtime ms .289,77.348,120.545,16.980,24.366. Original base primary two-sided paired Wilcoxon on five per-seed success-rate differences within each family/scale (all-zero differences assigned p=1) has minimum nominal p=.0625; none significant even before Holm correction over 12 cells. Report descriptive rates rather than treating 160 inputs as independent matrix draws. This uses the lightweight historical audit parameterization, not exhaustive original settings.

## Secondary learned policies: coverage-conditioned comparisons

Both learned methods have identical eligibility; 53/60 matrices and 1696/1920 inputs. Compare zero on exactly the same eligible instances.

| Ensemble | Scale | Eligible inputs | Zero (%) | Learned2 (%) | Feedback (%) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Gaussian | .3 | 160 | 100 | 100 | 100 |
| Gaussian | .7 | 160 | 100 | 100 | 100 |
| Gaussian | 1 | 160 | 96.875 | 99.375 | 99.375 |
| Gaussian | 1.6 | 160 | 65 | 93.75 | 95 |
| Orthogonal | .3 | 160 | 100 | 100 | 100 |
| Orthogonal | .7 | 160 | 100 | 100 | 100 |
| Orthogonal | 1 | 160 | 100 | 100 | 100 |
| Orthogonal | 1.6 | 160 | 88.75 | 89.375 | 90 |
| GOE | .3 | 160 | 100 | 100 | 100 |
| GOE | .7 | 128 | 70.3125 | 94.53125 | 96.875 |
| GOE | 1 | 64 | 29.6875 | 65.625 | 71.875 |
| GOE | 1.6 | 64 | 50 | 70.3125 | 67.1875 |

Eligible success counts zero 1502/1696 (88.5613%), learned2 1620/1696 (95.5189%), feedback 1628/1696 (95.9906%). Feedback rescues 132 zero failures and hurts 6 zero successes; vs learned2 21 gains/13 losses. Mean total F 20.162736,15.963443,14.977005; mean J 2.939858,2.391509,2.349646; mean seconds .0002540374,.0002136084,.0002104620. Feedback reduces total F by 25.72% and observed solver-region time by 17.15% vs zero on eligible cohort. Single-pass CPU timing descriptive. Offline cost excluded from these inference means, reported separately above. At Gaussian 1.6 all 5 fits pass; zero 104/160, learned2 150/160, feedback 152/160; per-seed zero rates .5,.46875,.65625,1,.625; feedback .9375,.875,.96875,1,.96875. This is +30 percentage points, but mostly shared with learned2 (+28.75 points). Feedback success on GOE 1.6 eligible inputs is below learned2. No general superiority over learned2 demonstrated. With nonexecution counted as unsuccessful, feedback 1628/1920 (84.7917%), learned2 1620/1920 (84.375%), zero 1554/1920 (80.9375%); this endpoint includes availability, not actual solver failures. A hypothetical zero fallback for ineligible configurations yields 1680/1920 (87.5%) for feedback; computed from existing outcomes, not a separately executed policy. 

## Decision

R2.5 requested experiment completed: original zero/MRBI comparison across representative weight ensembles, negative findings retained. Dense feedback adaptation shows descriptive improvement on eligible maps, but reference coverage fails in difficult symmetric regimes and static learning explains most of the success gain. This is not a classification experiment, training experiment, matched-budget comparison or proof of generalization to arbitrary maps. No more weight-ensemble tuning on this evaluation set. Need integrate all conditions and limitations into revision; next independent architecture/IGNN comparison and mathematical closure. Raw CSVs not committed.
