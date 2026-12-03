# Reviewer closure matrix — 2026-12-03

Source HEAD 652618f631d413347322e7e4cb55254734f5a085. Original submitted LaTeX and decision letter re-opened in chat; numerical revision evidence from repository validation reports and earlier recorded audits. This is a working paraphrase, not the reviewer correspondence or manuscript. No fresh raw-data audit in this work unit. Scores are subjective evidence-readiness ratings, NOT acceptance odds or reviewer ratings: 1 = absent/unsupported, 2 = major unresolved issue, 3 = useful but material limitation, 4 = strong scoped evidence with writing remaining, 5 = requested scientific test/correction essentially ready to document. No comment is formally closed until manuscript and response exist.

| ID | Original position | New evidence / response | Evidence readiness /5 | Remaining |
|---|---|---|---:|---|
| AE objective / R1-W1 | Standalone unreliable, hybrid fallback helps | Full historical cost, 12 weight conditions, matched F and F+J multistart; distinct calibrated RFI improves bounded-budget solve | 3 | Explicitly concede original objective limitations, explain extension and retained identity; cannot claim old optimizer fixed |
| AE downstream / R1-W2 | No significant accuracy in original Table VIII | CIFAR +2.9pp and +4.49pp vs zero at 8 maps in separate held-out cohorts, unchanged at larger budgets | 4 | Same-cohort curves; secondary endpoints; no superiority vs learned controls at convergence |
| R1-W3 | Pseudo-epochs, fixed-weight/readout tasks | Trained dense MNIST; official pretrained MDEQ CIFAR reproduced 95.02% full test; separate ImageNet validation | 4 | Training-in-loop not tested; narrow inference scope; ImageNet calibration disjoint unlabeled validation subset |
| R1-W4 | Local motivation, unsupported basin implications | Exact vector identity, affine calibration identity, explicit limits | 3 | Formal proofs in paper; no global convergence/basin guarantee |
| AE cost / R1-W5 / R2-3 | Final-solver-only NFE and inconsistent runtime | Historical complete F/J/SVD/attempt/time, budget caps; B direct multistart audit; repeated time-to-target | 5 | Consolidated online/offline cost tables; remove unsupported efficiency statements; audit scope not full old grid/equal FLOPs |
| R2-1 | Hadamard diagonal not sigma_min | Exact Gaussian Stein identity; 2x2 counterexample | 5 | Replace claim and figure language |
| R2-2 | Scalar full-gradient proposition mismatches vector implementation | Exact vector formulation | 5 | Insert proof and reconcile sign conventions |
| R2-4 | Learned initialization/solvers insufficiently distinguished | HyperDEQ-inspired adapted comparison and static, scalar, local controls | 4 | Verify primary literature, explicit IGNN comparison, no official HyperDEQ reproduction claim |
| R2-5 | No representative weight-initialization comparison | Gaussian/orthogonal/GOE, 4 scales, 5 seeds; 1920 common cells | 5 | Show negative results, seven failed calibration maps, eligible cohort denominator |
| R2-B2 | Specific contribution of multiscale probing | RMS/nominal controls and exact affine moment identity; no reliable incremental benefit | 2 | Present as limitation/negative finding, not superiority; keep RFI distinct |
| R1-B1 | Significance Fair | Trained model evidence and positive RFI comparisons | 3 | Novelty and methodological continuity still material rejection risks |
| R1-C2 | Missing three papers | Identified references | 2 | Independently verify bibliography and include |
| AE type/length / R1-C6 | Survey, 16 pages | 12-page regular-paper plan | 1 | Actual clean compiled manuscript incl bios/photos, clarify category |
| R1-C5 / R2-C4 / C7-C8 | Readability/organization/supplement | Proposed structure | 2 | Implement and check supplement placement |
| Response | Not yet drafted against final text | Evidence available | 1 | Exact original comments and changes/page references after compile |

## Priority evidence to display
- Historical MNIST64: zero23.50 F/.805ms, original base4968.45 F/197.164ms, corrected base8623.09 F/341.262ms, all same predictions. [Cost](../validation/historical_cost_results.md).
- Historical matched caps: corrected hybrid Gaussian66.25% vs F100% and F+J94.375%; GOE29.375% vs100% and62.5%. Direct negative evidence; not causal attribution of all earlier hybrid gains. [B](../validation/reviewer_closure_results.md).
- Weight grid: zero80.9375%, historical base76.9792%, hybrid81.7708%; nominal feedback95.9906 vs learned2 95.5189 vs zero88.5613 on eligible1696 only. [Weight](../validation/weight_initialization_results.md).
- CIFAR held-out 1000, budget10: RFI vs learned2 -12.02% residual; cross vs matched local no confirmed advantage. At8 accuracy94.5 vs91.6. Source earlier recorded confirmation in master/claim evidence.
- CIFAR held-out512 clean10: cross -12.78295% residual vs beta, local -13.04240%, both Holm significant; clean8 cross accuracy93.9453 vs zero89.4531, secondary. [A](../validation/reviewer_closure_results.md).
- ImageNet held-out1000, Anderson05 budget10: cross -7.60313% residual vs learned2; matched local ties; native fixed-point top1 72.2 vs70.7, exploratory. [ImageNet](../validation/mdeq_imagenet_results.md).
- CIFAR HyperDEQ adaptation held-out1000, budget10: cross -34.118973% residual vs 4000-step adapted solver, -22.164217% vs conv initializer under same solver. Not official implementation. [Hyper](../validation/mdeq_hyper_confirm_results.md).
- CIFAR target rel1e-2, Anderson05, 256 images, 3 repeats: vs zero -10.496% F, -9.044% batch time; same accuracy, no time win vs learned/local. [Target](../validation/mdeq_target_results.md).
- Dense development40: RFI64.0625%, zero11.09375%, learned2 47.34375%, beta48.75%, multi59.0625%, RMS59.375%. At80 multi fails both primary gates vs RMS. [Dense](../validation/dense_mrbi_reduction_results.md). Supplement/development.
- All attempted explicit multiscale variants retained in validation reports; no demonstrated specific multi advantage, no further search. Earlier smooth fixed-C loss slope near4; operator slopes not near4 at tested radii. Theory explanatory, not novel Stein or convergence theorem.

## Recommendation
Freeze new experiments per second consultation and author scope. Core original question remains; RFI is an improvement component within broader MRBI framework, not the same optimizer or evaluated sequential combination. Highest risks are novelty, multiscale-specific benefit, continuity, R1 significance. Build actual revised text and total-cost tables, use same-cohort plots, verify all citations, shorten to 12 pages and prepare point-by-point response. No editor contact, title approval, new experiments or manuscript edit in this work unit. Do not equate evidence readiness with completed revision.
