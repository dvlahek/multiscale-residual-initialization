# Temporary TPAMI working log

Append entries in chronological order. Each entry: date, relevant source HEAD/commits, work performed, evidence, decision, next action, limitations. The [master checkpoint](MASTER_CHECKPOINT.md) is the authoritative current handoff; validation documents retain detailed numerical evidence. Do not include private correspondence, manuscript text, credentials or raw weights. This log is for continuity across chats, not a publication artifact.

## 2026-12-03 — Initial consolidated handoff

- Source HEAD: `484d15aa70060a9677c0ad8e2ea19cbc42c15a09`. This entry consolidates the preceding revision work rather than pretending that every prior conversation was logged contemporaneously.
- Original MRBI archived; continuation defect and Hadamard/conditioning mismatch identified; v1.1 and corrected geometry separated from historical source. Matched-budget and full-cost tests expose original overhead.
- Frozen trained DEQ/MDEQ evaluations, learned RFI, matched spatial controls, time-to-target, HyperDEQ paper-inspired comparison and weight-initialization sensitivity completed; details indexed in master checkpoint.
- Multiple geometry-integration variants tested: isotropic/ aligned secant regularization, online refinement, corruptions and limited calibration, path secants, actual residual observation augmentation. All negative findings preserved; none establishes multiscale-specific practical benefit. Clean noninferiority is supported.
- Latest MRBI-RF commit `a411b18` implementation, `484d15a` results. Primary 8-image aligned multi failed; exploratory isotropic augmentation helps nominal RFI modestly but single-scale and matched-local controls are stronger.
- Independent consultation brief and verbatim reviews prepared separately for Claude, with original manuscript supplied by owner. No Claude answer available yet. No further geometry search authorized at this point.
- Owner requests persistent checkpoint updates after every article-relevant conversation/work unit, so a new TPAML chat can resume using GitHub. Added this handoff system and README pointer. No automation/Actions or deletion performed.
- Next: read Claude recommendation once provided; assess novelty and rigorous integration; then graph-domain/response/manuscript work. Source and validation files, not chat recollection, govern exact numbers.

## 2026-12-03 — Independent consultation assessed

- Source HEAD: `47d72583c5e0a6af96e7c0213410a66415e42c38`. Read the owner's uploaded consultation and compared its predictions with the recorded MRBI-RF run and actual code.
- Main recommendation: GSRR family, nominal RFI as zero-scale member; MRBI as scientific origin and reduction question. User preference to keep MRBI central remains; name and editorial strategy undecided.
- Corrected several technical points: normalized probes are not Gaussian for Stein; C^4 alone does not justify sixth-order remainder; affine result extends to approximate roots; finite-sample scale assignment need not cancel; even curvature misses odd nonlinearities; old CSV does not store individual +/- probes. Added normal-equation operator perturbation bound as a mathematical target.
- Proposed minimal diagnostic: affine/cubic unit tests, even and odd curvature plus direct matched-moment gaps on calibration data, dense nonlinear regimes, beta-I baseline. No code/run launched, no editor contacted, no external novelty verification. See [assessment](CONSULTATION_ASSESSMENT.md).

## 2026-12-03 — Mechanistic screen implementation

- Source HEAD 2fb797fa122edc0eddd275698c36d97248e5d8a4. Implemented paired-scale loss diagnostics, affine/cubic tests, frozen MDEQ scalar beta and unit Picard controls, representative dense tanh screen. Protocol: validation/reduction_screen_protocol.md. No GPU or dense dataset run performed here. No new parameter search, no independent test, no AE contact. Await user outputs.

## 2026-12-03 — Reduction screen results

- Source HEAD 774534e04ed3d52a101c82234efb07429d3b5c5f. Directly inspected uploaded novi.zip; results and QC in validation/reduction_screen_results.md.
- RFI beats fitted scalar beta at 8/10/20 on development; at10 pooled reduction14.07%, 504/512 wins, mixed downstream accuracy, local control still stronger.
- Dense smooth tanh exhibits near-fourth-order fixed-C gap scaling; MDEQ does not at sampled radii. MNIST Extreme reference coverage fails across all seeds. No new multiscale performance claim.
- Proposed next: matched-budget breast-cancer dense trial and operator-gap analysis, not further indiscriminate tuning. No new execution or editor contact.

## 2026-12-03 — Dense matched-budget trial implemented

- Source HEAD ed4db3a6e15667395ea9a057cd851244f1fb9dde. Added experiments/dense_mrbi_reduction.py, tests/test_dense_mrbi_reduction.py and validation/dense_mrbi_reduction_protocol.md. Matched observation counts and separate weighted paired operator diagnostic, all online maps capped and reference diagnostics accounted separately.
- Primary budget80 multi vs RMS, two predefined practical thresholds. New development inputs, old screened map seeds. No independent confirmation or execution yet. Next inspect outputs; stop if gate fails.

## 2026-12-03 — Scope tightened to original TPAMI revision

- Source HEAD eaf80358e8f31bc70d38a0d1f3db6c1a3dc14a7e. Owner emphasized acceptance of the existing manuscript rather than a new paper. Re-read original reviewer reports and mapped requirements to completed evidence and remaining gaps.
- Added working/REVISION_SCOPE.md, updated master checkpoint. Finish current dense experiment; no new open-ended geometry search. Prioritize direct reviewer responses, concise theory correction, full cost accounting, accurate claims, literature distinction and 12-page revision.
- No new experiments, manuscript edits, editorial contact, or deletion in this work unit.

## 2026-12-03 — Dense startup serialization fix

- Source HEAD 0b12e91cfe9b030f8ca3a39deb864aeab3518ca8. User observed 3 passing tests, then JSON TypeError for NumPy int64 before calibration. Patched excluded/reserve ID serialization and added regression test. No protocol change; updated tests not executed here. Await rerun.

## 2026-12-03 — Dense trial completed; close exploratory multiscale search

- Source HEAD 55d34cca1ef670f370348e42362f5793a7dfc509. Directly inspected six uploaded artifacts; results in validation/dense_mrbi_reduction_results.md. 11,520 rows, all budgets valid, all seeds eligible, operator SHA matches.
- Primary multi vs RMS gate fails both thresholds at80: -.3125pp, -.044444 log10 gain. RFI at40 +52.97pp vs zero and +16.72pp vs learned2, development only. Operator-gap slopes not fourth order at tested scales despite near-fourth-order moment/earlier loss behavior.
- Stop multiscale performance search; follow REVISION_SCOPE. Prioritize direct reviewer closure and manuscript. No new run or editorial contact.

## 2026-12-03 — Positive evidence and acceptance risk assessment

- Source HEAD b8ac4e4f25e32bfee97830e05dc6c6d2e281f3f3. Reopened dense, ImageNet, HyperDEQ and time-to-target validation reports. Consolidated supported positive claims and their limits in working/CLAIM_EVIDENCE.md. Dense multi beats zero and static learned2 but fails primary RMS contrast; RFI evidence stronger. Acceptance remains uncertain, especially significance and continuity of MRBI. No further multiscale search, no new run or editorial contact.

## 2026-12-03 — Reviewer-directed validation code

- Source HEAD 6cd2adc5eb6c16796d825faaec287eceee80acbc. Implemented frozen scalar test and original MRBI vs matched total F / joint F+J resource envelope multistart. Protocol validation/reviewer_closure_protocol.md. No new method or tuning. Tests added for actual caps and historical accounting; external execution not yet observed. Prepare updated local Claude package with evidence and original reviewer requirements. No manuscript edit or editor contact.

## 2026-12-03 — Reviewer-directed test results

- Source HEAD 81262e72ea925220eef0d075b981c127d433d3d9. Read novadva.zip directly; validated all 40,704 rows. Both scalar primary comparisons passed on new CIFAR512; secondary clean8 accuracy +4.49pp vs zero. Historical multistart beats both original and corrected base/hybrid under representative matched-F and F+J caps; negative result retained. See validation/reviewer_closure_results.md.
- Direct R2.3 comparison and independent scalar confirmation complete. Next reviewer closure and compact theory/training-gap decision; no new experiment or editorial contact. Await Claude's second consultation.

## 2026-12-03 — Second independent consultation assessed

- Source HEAD c94d2c44cee2c5339106b638e328c34379721e33. Read complete second consultation and applied its decision rules to completed A/B results. Both A contrasts pass; B negative for historical MRBI. Recommend freezing new experiments, preserving original scientific question, correcting theory and introducing clearly distinct RFI extension.
- Added working/SECOND_CONSULTATION_CLOSURE.md: corrected affine assumptions, finite-sample and ridge caveats, no causal overstatement from B, no historical optimizer equivalence, manuscript execution sequence and risks. Proposed title and editorial note await author decision. No new experiments or edits to manuscript; no editor contacted.

## 2026-12-03 — MRBI improvement framing

- Source HEAD 4fbfec122b6149cebda57f23ae682cff626e42e6. Owner proposes RFI as an improvement component of the MRBI framework. Record distinction between original optimizer and evaluated calibrated extension; no untested combined pipeline or multiscale superiority claim. No new runs, title decision, manuscript edit or editorial contact. Continue manuscript assembly.

## 2026-12-03 — Reviewer closure matrix

- Source HEAD 652618f631d413347322e7e4cb55254734f5a085. Reopened original LaTeX, decision letter and key validation reports; consolidated original issues, new evidence, subjective readiness ratings and remaining work in working/REVIEWER_CLOSURE_MATRIX.md. No raw-data re-audit or manuscript edits in this work unit. No experiments or editorial contact. Continue manuscript assembly.

## 2026-12-03 — MRBI–RFI continuity source check

- Source HEAD f3796a7600e891aba8a1b43765f25e13c8cca7fe. Reopened original LaTeX and code and RFI/augmented-family implementations. Documented genuine Newton-correction and residual-observation links, precise limits and existing same-setting weight-grid comparison in working/MRBI_RFI_CONTINUITY.md. RFI distinct calibrated improvement, not mathematical reduction of historical optimizer. No new experiments or manuscript/editor changes.

## 2026-12-03 — Stage 1 manuscript methodology

- Source HEAD 4927e6ef698c6c28ff572ad9d78ecc071c8e7ada. Inspected uploaded original LaTeX archive; created local-only stage1 package with revised methodology and integrated draft. Both LaTeX builds succeeded (3-page methodology preview, 14-page integrated working copy). Original manuscript and correspondence not committed. All legacy sections outside methodology still need revision; no submission-ready claim. Next exhibits and results rewrite. No new experiments or editor contact.

## 2026-12-03 — Blue revision marking

- Source HEAD 0e6887d0ad9a6501701d3c303cd1ca3754b35969. Author requests all revisions blue; delivered local clean and marked stage1 source/PDF pair, verified matching text and colors. Record cumulative marking rule for next stages. No scientific change, manuscript committed, new experiment or editor contact.

## 2026-12-03 — Stage 2 manuscript exhibits and results

- Source HEAD e2f9cf0d77c140731908166cd6a2427c3c009531. Local-only stage2 package compiled in clean/blue form (10 pages each), six tables and fixed-cohort budget plot regenerated from frozen outputs. Added verified Numerical Algorithms 2026 citation, abstract-only claims. All weight-init conditions and calibration coverage reported. Original front matter/related work/conclusion remain provisional; no final manuscript or editor contact. Next Stage3 narrative/literature and response.

## 2026-12-03 — Author writing style requirement

- Source HEAD 16f7bfe4e44c3207e45ed8c14e1ce45d55c35e3d. Read author's TNNLS PDF and Wikipedia language guidance. Applied style pass to all current revised prose and table notes, verified equations/table bodies unchanged and matching 11-page clean/marked builds. Full Numerical Algorithms PDF now checked for scalar citation. Added working/WRITING_STYLE.md as binding project rule. Local package only; no manuscript committed. No new runs or editor contact.

## 2026-12-03 — Stage 3 full manuscript narrative

- Source HEAD caa8600edfd7c9cfa1c66f9b34405360a6030aef. Local-only Stage 3 package, revised front matter, related work and conclusion, verified reviewer references and matrix ensemble definitions, 10-page clean and cumulative blue PDFs. No changes to numerical evidence or methodology equations. Obsolete appendix preserved as historical source only. Next point-by-point response, authors and final layout/evidence checks. No new experiments or editor contact.

## 2026-12-04 — Stage 3 recheck

- Source HEAD e5b31405bad5d0f306d6b56698e6f18579a3dfc4. Reopened exact local Stage 3 package and original reviews, reran exhibit generator separately; manifest and CSV checks pass. Inspected PDF pair and solver implementations. Documented concrete corrections and remaining risk in working/STAGE3_AUDIT.md. No manuscript edit, new runs or editorial contact.

## 2026-12-04 — Selective revision correction

- Source HEAD ef9ed813cbbdeef9b56d08f88b1812e8c46a72ae. Owner clarified style applies only to additions/necessary changes. Restored original wording and equations in local Stage 3, selective blue markup, verified matching 12-page builds and unchanged numeric exhibits. Updated binding WRITING_STYLE.md. No new experiments. Technical audit corrections and final 12-page layout remain pending.

## 2026-12-04 — Compact selective revision and title

- Source HEAD ac395a5e289d0ec8285725fe55b3b8c724c9c3b9. Shortened II-B/C/D and III-A, removed duplicate residual definition, added "and Feedback" in blue to original title. Verified both 11-page local builds and unchanged result exhibits. Free space for biographies, final length unverified until real author details added. No new experiments or manuscript committed. Continue audit fixes, supplement and response.

## 2026-12-04 — Targeted continuity suggestions assessed

- Source HEAD 42744b261dfc843f39e00ccb8072c463b48ea654. Reopened compact manuscript source. Accepted four targeted additions in principle, with corrected unregularized-bound statement, explicit Gaussian cross-moment normal-equation derivation, structural/zero-scale limitations and measured cost rationale. Recorded in MASTER_CHECKPOINT. No manuscript edit or new run.

## 2026-12-04 — Targeted continuity bridge and compact related work

- Source HEAD edc72d25be8caebc6865c31cfd01b4c91d4e2372. Added Newton and Gaussian normal-equation bridge, explicit original MRBI cost rationale, corrected solver return rule. Shortened Related Work ~30%, integrated numbered citations, preserved all previous citation keys in main.tex and original wording where retained. Local clean/blue 11-page builds verified, numeric exhibits unchanged. Citation preference recorded. Remaining audit and supplement/response pending. No new experiments, manuscript committed or editorial contact.


## 2026-12-04 — Stage 5 selective compression

- Source HEAD 825aad038a3fda0a3a7b553ffb45a84f9d1683b7. Compressed seven equation displays into prose, added NFE/CI and nominal RFI terminology, single-column comparison diagram, Holm-adjusted values in Table IV from existing p-values, clarified Table I and Table VI placement. User requires word-level blue marking for minor original-text edits; cumulative new text remains blue. Local Stage 5 ZIP and clean/marked PDFs, 11 pages, checked compilation and matching extracted text except discretionary hyphen, unchanged previous CSVs/bibliographies/plot files. Generator syntax checked, not rerun. No manuscript committed, new experiments or editorial contact. Continue technical reproducibility, supplement and response.


## 2026-12-04 — Stage 6 independent critique addressed

- Source HEAD 65c4e54087030ae50bb57b9f58c7b0a483072700. Recomputed target and static-cross descriptive comparisons from Stage 5 CSVs; inspected static control implementation and scalar confirmation config code. Added full additional method and target reporting, corrected abstract to <200 words, related work/intro/definitions/limitations and references, standardized NFE. Added interim supplementary results and cost provenance CSVs; raw calibration files absent, full timing verification pending. Both local manuscript PDFs 11 pages, 3-page interim supplement, original data and methodology unchanged. Stage 6 local ZIP only; see checkpoint for hash and remaining work. No new experiment or editor contact.


## 2026-12-04 — Stage 7 final minor review polish

- Source HEAD 3fb238724ede7f69262f16055d047cb405f7249b. Six follow-up comments addressed; source verification revealed Static-cross and RFI-cross each fit 186,080 coefficients, with 480 extra fixed zero entries stored for RFI. Corrected manuscript and documented derivation in supplement. Abstract introduces MRBI; conclusion reduced; Offline NFE; aggregate-data scope; existing IGNN volume/pages independently verified via PubMed (IEEE landing page inaccessible). Added source-derived Anderson05, HyperDEQ and scale protocol details. Local 11-page clean/blue and four-page supplement, data unchanged. See master for package hash and unresolved timing/author/response items. No manuscript committed, new experiments or editor contact.


## 2026-12-04 — Stage 8 scientific narrative polish

- Source HEAD e6f98dcc392679445d7df22c36b34ad75b98bbc2. Owner requests confident scientific interpretation, no repeated defenses, original IEEE TNNLS style. Reopened style reference and exact Stage 7 source. Verified 11/11 mean residual wins against each static initializer across tested solver/budget cells using aggregate CSVs; checked paired image wins. Revised narrative and contributions, consolidated general scope restrictions in Limitations, preserved mathematical assumptions and negative results. Abstract 197 source words, both PDFs 11 pages, normalized full text matches; minor bibliography pagination difference. Original numeric exhibits, equations/propositions/proofs and supplement unchanged. Stage 8 local package only; no new experiments or editor contact. Remaining timing provenance, supplement/data availability, bios and reviewer response.


## 2026-12-04 — Stage 9 expanded supplement

- Source HEAD c3dc6bda2bb460c9c8c14bcf8ccbce0f7650e4bf. Created 14-page supplementary PDF and aggregate data/reconstruction package, expanded implementation and numerical/cost/statistical results. Corrected supplemental learned-solver labels, recovered indexed calibration config fields and verified all rounded Table V costs. Main article and both PDFs unchanged byte-for-byte. Both ZIPs pass CRC. Raw config bytes and per-instance data unavailable, not independently rehashed or statistically reanalyzed. No new experiments or editor contact. See master for hashes and pending submission tasks.


## 2026-12-04 — Stage 10 main manuscript precision

- Source HEAD 89f6196579b26eedb5c44c37172008cc07fd47d6. Addressed follow-up critique by refining Newton motivation, abstract detector limitation and terminology, scale claim, dense development comparison and 40-evaluation residual convergence. Verified exact CIFAR CSV reductions and dense success differences. Only two main source files and PDFs changed, plus README; supplement/data unchanged. Both builds 11 pages, normalized text identical, no overfull boxes or unresolved references. Local package hash in master checkpoint. No new experiments or editorial contact.


## 2026-12-04 — Stage 11 conclusion continuity

- Source HEAD cc016b3c751e6aaaa45bbe5ea724b53c8ca52f17. Added owner-supplied conclusion sentence connecting original MRBI matched-budget findings to offline correction estimation. Both PDFs compiled to 11 pages, normalized text matches. Supplement and data unchanged. Local 89-file package hash in master. Availability statement pending explicit public release decision; no visibility change, manuscript committed, new experiments or editor contact.


## 2026-12-04 — Stage 12 mathematical continuity

- Source HEAD a9f5ffc0c96231f71305aa5434080cd25e5ad5cc. Addressed three bridge comments in III-E/F and added empirical motivation in Introduction; clarified estimator-specific rank bound, P/W cross-moment relation and inverse-action regularization. Preserved all mathematical equations/propositions/proofs and experimental data, including supplement. Conclusion unchanged (already addressed). Both PDFs 11 pages, normalized text equal, successful builds. Local archive hash in master. No new experiments, manuscript committed, repository visibility change or editorial contact.


## 2026-12-04 — Stage 13 revision marking options

- Source HEAD d8abccec03b5baa10a39a569c7a96533a7969e70. Owner noted extensive blue marking. Created optional blue margin-bar/blue-caption compact marked PDF, retaining traditional full-blue and clean builds. No changes to scientific wording, numerical exhibits or supplement. 11 pages, verified aligned text and margin marks; archive hash in master. No experiments or editorial contact.


## 2026-12-04 — Response to reviewers draft

- Source HEAD e22fb7ce3953655e70c0e6be44ad66f771127741. Created separate local 12-page point-by-point DOCX using the owner's supplied format, verified 76 verbatim source lines, checked section/equation/table and supplementary references against Stage 13. Pending final author metadata, 12-page manuscript verification, category correction and code/data availability. No new experiments or editor contact; private correspondence not committed.


## 2026-12-04 — Stage 14 response and statistical precision

- Source HEAD f8fe8d4321b811b12d4757b304d064f345c627a5. Implemented eight review-of-response corrections; preserved all original reviewer wording. Added exploratory unadjusted ImageNet accuracy p-value in response/main/supplement, verified p from recorded discordant counts, replaced identical-predictions claim with equal accuracy. Clarified MRBI-RFI motivation and removed-table rationale, matched-restart interpretation, common reference fitting and disjoint ImageNet calibration. Official IEEE default single-anonymous; manuscript-specific setting must be confirmed. Local 96-file ZIP, 11-page main, 14-page supplement and 12-page response; hashes in master. No new experiments, manuscript edits beyond targeted wording, external contact or private files committed.


## 2026-12-05 — Stage 15 author information

- Source HEAD 3c4522dcd8fccaa613ad13f2e81b3a11f7a5af45. Inserted author names, FOI affiliation, public institutional e-mails, corresponding-author designation, supplied translated biographies and cropped photos. All three builds 11 pages inclusive of author details; science, data, bibliography and supplement unchanged. Updated four response paragraphs on article category/length, all reviewer quotes unchanged. Local 99-file archive and 12-page response hashes in master. Confirm corresponding author and submission-specific anonymity; finish code/data release and category correction. No private files committed or editorial contact.


## 2026-12-05 — Minimal public research repository

- Source HEAD 56ead2a29ebcf64a40fea1e4f00083547b08921c. Owner supplied new public repo dvlahek/mrbi-rfi. Committed selected scientific source, supporting modules, nine tests, 19 CSV summaries, short documentation and settings to main at e9e18640f35a970ac956bbf9103b4c775bc87a14. Verified original snapshot blob and all CSV hashes against Stage 15; no scientific algorithm changes, private material or workflows. Recomputed primary summary figures locally; clone failed due to DNS, so release tests not executed. Exact model/fit artifacts and raw outputs, license selection, clean clone test and availability statement remain pending.


## 2026-12-05 — Reopen training experiments

- Source HEAD 0d9b7ac6838a0af9abd1bf525cc5626bc10213e1. Owner requested additional experiments for R1. Added fine-tuning pilot and protocol in private working repository. Same pretrained MDEQ and parameter updates, fixed normalization, matched forward and phantom calls, disjoint development inputs, full calibration accounting, common and deployed validation. Source review only; GPU execution and pilot results pending. No new manuscript or public release changes.

- Added synthetic training tests covering all five methods. Tests not yet executed.


## 2026-12-05 — MDEQ fine-tuning pilot results

- Source HEAD 05646ae44f7fc990ea5a2760e23b3f2fd84505b1. Audited both runs in uploaded mdeq.zip, checked aggregate accounting against raw batch and validation logs. Results and limitations in validation/mdeq_training_pilot_results.md. RFI numerical benefit survives fine-tuning but accuracy ceiling and calibration cost prevent a positive training efficiency/generalization claim. No new GPU experiment or manuscript changes.


## 2026-12-05 — MDEQ warm-up and IGNN development protocols

- Source HEAD 50573a5f1adf5f2e273442bec571ad2dc42707b5. Added two private experiment programs, protocols and synthetic test modules. MDEQ random initialization/shared warm-up addresses accuracy ceiling and counts refits, training and target attainment. IGNN uses pinned CAT checkpoints, training-induced calibration and full-graph solver evaluation with matched controls and sparse multiplication accounting. No test-label access by default, no new numerical results. Source review only; user-side tests and smoke runs pending. Stage 15 and public release unchanged.


## 2026-12-05 — MDEQ random-initialization seed 1 results

- Source HEAD db41d9fe99ccaa65335de4cce0ee224031a20765. Audited five uploaded development files; all metrics and accounting internally consistent. Recorded accuracy/cost trade-off, exact paired exploratory tests and limitations in validation/mdeq_warmup_training_s1_results.md. RFI modestly reduces full sample-map work including calibration but learned static controls yield higher accuracy. Next repeat unchanged protocol on seeds2–5. No new runs or manuscript/public changes.


## 2026-12-05 — MDEQ five-seed development results

- Source HEAD e4dffdeb257181bb6676d4ad622b62954be20cc9. Audited uploaded seeds2–5 archive and original seed1 files; recorded per-seed accuracy/NFE, paired effects, exploratory intervals and timing anomaly in validation/mdeq_warmup_training_five_seeds.md. Numerical advantage reproduced but not accuracy or wall-time advantage. No new GPU runs or manuscript/public changes.


## 2026-12-05 — IGNN three-model development results

- Source HEAD cd588cac3a594aadf4a659fd20d46406ef9da388. Audited three completed IGNN runs in uploaded ZIP; recorded all key effects, matched costs, limitations and recommended final held-out evaluation in validation/ignn_rfi_three_seeds.md. User attributed previous MDEQ timing anomaly to laptop sleep. No new runs or manuscript/public changes.


## 2026-12-05 — IGNN final test-label results

- Source HEAD 8c4d52fd42b1d1c24f2cfb7d60b3887229acc398. Audited final three-model ZIP, all 648 evaluation rows and 18 fit rows, recorded matched residuals, target accounting, repeated online timing and held-out accuracy in validation/ignn_rfi_test_results.md. Same transductive graph; timing confirmation not independent numerical graph validation. No new experiments or manuscript/public changes.


## 2026-12-05 — Stage 16 main paper cross-architecture results

- Source HEAD 5949573b585f313129bf581dffffb9b0ec18170d. User requested prominent main-paper treatment of three large datasets. Edited Stage15-derived local manuscript, added graph and MDEQ training sections/tables plus new abstract/conclusion contribution; retained scale findings in prose and complete supplementary tables. All main builds 12 pages, supplement 17. ZIP SHA256 5f72ab31e1620a7811b0c4f950c5f530ebde913c0b29d6a071eb7bc3c385eaa8. Original CSV-derived exhibits and provenance included, no private manuscript files committed. Response alignment and public reproducibility work remain pending.


## 2026-12-05 — Stage 17 large-model narrative and color exhibits

- Source HEAD 3d06d7b818147abe5c6c860419085763bdf5f1a5. Updated local Stage16-derived manuscript, supplementary protocol chronology and response letter per owner request. All main builds 12 pages, supplementary 18, response 13. Rebuilt three-dataset Fig. 2 and preserved CIFAR accuracy/local control in Fig. S5. Stage16 data/methodology/evaluation sources unchanged; exact archive SHA256 d9ab9ce4ba47de209c096c303f57f7659678473296b4ceb68fea474b27945580. Reviewed initial protocols and development-to-test selection history; no claim of independent graph confirmation. No private manuscript material or new public changes. Verify degree information and finalize release/availability and submission metadata before submission.


## 2026-12-05 — Stage 18 response draft checked against original decision

- Source HEAD 09bcf13e85180d2d39706fb9eeb097cc904907d8. Compared full supplied original review text with Stage17 response; preserved 76 source lines exactly after Markdown transport decoding. Updated B1/B2 response, R1 training pilot context and administrative wording. Local 13-page response draft, manuscript unchanged, editor not contacted.


## 2026-12-05 — Stage 18 separated author ZIP

- Source HEAD 9050797e14048ebe2739f2a4ae69bd6c4c746e65. Packaged Stage18 main CLEAN and MARKED sources/PDFs, compact marked alternative, supplement, response and exhibit data. Verified page counts, text equality after normalization, direct LaTeX inputs, ZIP CRC. 109 files, SHA256 aad67d951de8d713428d92000c5caaeca1280a443e5cae54dd4018c15fd88d6f. No editor contact or public changes; submission metadata and availability pending.


## 2026-12-05 — Stage 18 single-file LaTeX package

- Source HEAD 33b16758fb766dab714c860dca9aa35d3dc4c095. Consolidated all referenced LaTeX sections/tables into one main.tex for each of CLEAN and MARKED and one supplementary source. Compiled each source three passes, checked identical text and raster output across all 42 pages. ZIP 66 entries, CRC passed, SHA256 bd9c8344680f95f42e631b837e121172fbff7b88398eca55b719c02a9b85430a. No scientific content changes or manuscript/public repo files committed.


## 2026-12-05 — Stage 19 empirical and methodological continuity

- Source HEAD a29d5a7ae303e6af934a1b94cc5b538765d08de6. Verified Gaussian 1.6 comparison and Newton proxy source; clarified difference between weight-grid counts and Table I independent final check. Edited main, supplement and four author response paragraphs, preserved reviewer text and all CSVs. Compiled clean/marked12 pages and supplement18, fixed microtype expansion and long-hash line break. Local single-source package 65 entries, CRC passed, SHA256 42d26a1357391d1f2bb6bcd81e2f7fea793d6098f7864fa3aa2d9df64a2cbeb7. No new GPU runs, editor contact or public changes; MiKTeX user-side check pending.


## 2026-12-05 — Stage 20 related-work revision and cost statement

- Source HEAD 156c7b3793d8c0a948dc1923bd9629586d0ffe0e. Owner approved abstract and online-time statement; requested non-defensive expanded related work without repetitive contribution statements. Merged II-C/D, added two sourced graph references, shortened repetition and aligned response numbering. Verified 39.85% mean paired reduction in IGNN online time vs zero excluding calibration. Compiled all three single-file sources, checked 12/12/18 pages and 14-page response, normalized text equality, unchanged numerical CSVs and mathematical/exhibit environments. Local ZIP 66 entries, CRC passed, SHA256 1e4f9aa14b93f0c5274bb6229810aee657aed3a092bf5aa675f47608f4eee38a. No new experiments, editor contact, or public repo changes.


## 2026-12-05 — Stage 21 style and learned-solver positioning

- Source HEAD ae7abdcbbccf25dd20dc02f1acc3d71f0f6fa8a2. Restored precise II-A comparison required by R2.4, linked III-E to defect correction, removed prose colon/semicolon connectors in main, supplement and author responses, added limited truthful code-availability statement and retained confirmed biographies. Reviewed exact TNNLS style reference, checked IGNN-Solver source. Verified 12/12/18/14 pages, unchanged data/math/exhibits and reviewer text. Local ZIP 66 entries CRC passed, SHA256 9335fb205ac2734b63cd63913983bcfdd7b86d1e4ada4ab7eac5ef10ca46b19d. No public release edits or editor contact.


## 2026-12-05 — Extend public repository with graph/training code

- Source HEAD 1d4aba9f1e5220b8665e3bbcc63b53942340b9d3. Public commit 3e50aaeed8f8612267c78f163ac70dfe8ecc7b97 adds three exact experimental scripts, three tests, OGB dependency, run instructions and four selected numerical CSVs. Verified source blob identity, pinned public CAT checkpoint availability and public CSV headline calculations. No model copies, private material or new runs. License awaiting author approval and clean clone tests pending; Stage21 manuscript unchanged.


## 2026-12-05 — Public code license

- Owner approved MIT. Public commit 9d15a1d45fcb4e55aeab3dbe5917503eb427b41c adds LICENSE and README note. Public HEAD verified. No tests or experiments executed, no private material released.


## 2026-12-05 — Release tests and original records

- Source HEAD f6b1e3d6b6ba3e860253c3e28a151578b2d1d377. Verified exact public IGNN source/test hashes and executed 7 passing unit tests and 48-cell synthetic CPU smoke, all targets reached. DNS blocks clean clone; no full-suite claim. Local raw-results/config archive 54 entries CRC passed, SHA256 0283e173ba258e394ff9a610797c41e901c9245e647fe1d7e01cae231e946836; normalized paths only, all CSVs preserved, primary effects recomputed and Stage21 exhibit data matched. Local fitted-artifact collection script checks original hashes; actual five tensors unavailable here. No public repo change or manuscript edit.


## 2026-12-06 — Windows checkout fix and frozen artifacts

- Source HEAD 1f4cf0e39a1cf7ce52242de76f5d4d22c5df2502. User clean-clone tests 44/45 passed; confirmed CRLF hash exactly and fixed snapshot test in public commit 947706111f9618775f54b45c6ac1d74aa88e94b2. All five original tensors and configs received, verified and safely loaded; packaged sanitized public-ready archive and ran manifest verification. Missing mdeq_target/config.json for Hyper confirmation; binary upload and post-fix test rerun pending. Stage21 unchanged.


## 2026-12-06 — Windows test confirmation

- User reports all 45 tests passing (14.70s), two PyTorch warnings, after CRLF fix. Public HEAD 947706111f9618775f54b45c6ac1d74aa88e94b2 verified. No public modifications or new experiments.


## 2026-12-06 — Complete frozen-artifact package

- Received missing original target config; checked hash chain and exact test permutation, completed sanitized bundle (14 entries, SHA256 721f8e7e8e176d4dea35bb06ee987da825aa23087315aff2e590a3fd93e362db). All 11 manifest files verified. Binary publication pending. Discussed limited training refit-frequency sensitivity, not executed or implemented.


## 2026-12-06 — Locked single-calibration experiment

- Source HEAD 0eed9ab66da7a2b8973fc77e3fbf383cc43302d6. Checked exact existing program and original config; locked one-setting sensitivity protocol (--refit-every 3) and preselected descriptive thresholds in validation/mdeq_single_calibration_protocol.md. CUDA unavailable locally; no runs or manuscript changes. User-side sequential GPU runs pending.


## 2026-12-06 — Single-calibration results

- Source HEAD 31673dbc03068045e7fb156fdf5447ba3c3d7013. Audited all five seeds from 1-5.zip, 75 epoch/43520 batch/94720 validation rows. Recorded exact summaries and locked gate failure in validation/mdeq_single_calibration_results.md. Matched original configs except refit schedule/path/timing/warmup hashes; all hashes differ. No main-text promotion, supplement-only sensitivity, no more experiments recommended. Stage21 unchanged.


## 2026-12-06 — Products replication branch

- Branch experiment/ogbn-products-replication from 90fdbee0. Added separate driver, tests, requirements, locked protocol, README and sequential runner. Uses pinned CAT-MWBP training source and unchanged RFI functions. No full graph execution or manuscript changes.
