# MASTER CHECKPOINT — TPAML / TPAMI revision

**Last updated:** 2026-12-03  
**Research source HEAD before this checkpoint:** `47d72583c5e0a6af96e7c0213410a66415e42c38`  
**Status:** Major revision in progress; reviewer-directed tests A/B completed, second independent consultation assessed. Recommend experimental freeze and manuscript reconstruction. See [reduction screen results](../validation/reduction_screen_results.md) and [consultation assessment](CONSULTATION_ASSESSMENT.md).  
**Read first:** this document, then [working log](WORK_LOG.md), then relevant validation protocols/results. The repository code, raw local artifacts and verified numerical tables take precedence over this summary.

## 0. Continuation protocol for every relevant chat

The owner explicitly requests a persistent checkpoint after every conversation/task that materially advances this article. At the beginning of a new TPAML chat, inspect current main HEAD, read this file and the latest WORK_LOG entry, and inspect referenced source files/results as needed. Do not rely solely on memory. At the end of each substantive turn or work unit, update this checkpoint if current state changes, append a dated log entry recording exact evidence, decisions, open issues and next action, and commit to main using an expected-HEAD check. A chat may end without warning: checkpoint at the end of each relevant work unit rather than waiting for a session-end signal. For code, include paths and commit references; for experiments include cohort, budget, controls, outcome, limitations, and whether outputs were actually read. For routine discussion without a changed decision, no duplicate entry is necessary. No GitHub Actions. No automated destructive cleanup. Do not claim execution or numerical verification unless performed. If repository access fails, disclose and provide a handoff for later commit.

These are temporary private-repository working records. The owner intends to remove them from the final release. Removing tracked files does not remove prior Git history; any history rewrite or release sanitization requires explicit later authorization. Do not store reviewer correspondence, private submission URLs, unpublished manuscript text, credentials, personal data or raw model weights in these logs. The original reviewer reports and manuscript are supplied separately by the owner when needed.

## 1. Article and review obligations

Original title: *Initialization as Inference Design in Implicit Equilibrium Models via Multiscale Residual Localization*. TPAMI-2026-04-1433; Major Revision received 2026-12-01; official due date 2027-01-30; working target 2026-12-15. Original submission mistakenly marked Survey; intended regular research paper, clarify with editorial office. Editor asks 12 pages including refs, biographies/photos; clean PDF and separate point-by-point response; optional marked copy separately. Original manuscript ~16 pages. Do not upload unpublished manuscript/reviewer text to GitHub. User has a separate Claude consultation brief and original reports in chat attachments; Claude's response was received and read on 2026-12-03; our critical assessment is in [CONSULTATION_ASSESSMENT.md](CONSULTATION_ASSESSMENT.md).

Review issues (paraphrases, not verbatim):
- R1: unreliable standalone MRBI; hybrid fallback confound; limited downstream accuracy gain; trained large DEQ evaluation; local theory not global guarantee; inconsistent full runtime/NFE; paper type/page limit. Significance rating Fair.
- R2: Gaussian Hadamard detector measures smoothed Jacobian diagonal, not smallest singular value; scalar full-gradient proof does not justify vector implementation; account for all maps/Jacobians/SVD/attempts and matched budget restarts; distinguish from Neural Deep Equilibrium Solvers and IGNN-Solver; compare representative weight initialization statistics. Significance rating Good.
- AE: core objective, downstream task, complete cost, type/length.
- Reviewer 2 asks for conceptual comparison with IGNN-Solver, not explicitly a full IGNN experiment. An architecture-transfer experiment remains optional but useful. R1's request about training applicability is only partially addressed by frozen pretrained evaluation; do not imply training improvement.

## 2. Mathematical facts and method boundaries

Use F(z;x)=z-f_theta(z,x), r=-F. Historical MRBI uses Gaussian smoothing and Hadamard probing, L-BFGS-B, continuation, acceptance and hybrid fallback. Stein: E[F(z+a u) odot u]/a = E[diag J_F(z+a u)] for standard normal u and suitable regularity. Not a sigma_min estimate. Example [[1,1],[1,1+eps]] has large diagonal but near-singularity. Full outer-product expectation E[F(z+a u)u^T]/a estimates smoothed Jacobian; finite-rank probes cannot certify sigma_min. Historical continuation bug in final original code uses final_sigma/final refinement every stage; corrected v1.1 separate, original snapshot retained, historical provenance not assumed.

RFI (residual feedback initialization): h=f(0,x), zhat=A h+b, r=f(zhat,x)-zhat, z0=zhat+C r. Frozen backbone, two map calls, zero-intercept C trained from reference correction delta=z_ref-zhat using structured ridge. Channel-wise branch operator with local or cross-resolution features. Cross-scale superiority not established over matched local context. RFI is an empirically supported learned extension of the broader research question, not the historical Gaussian MRBI optimizer.

A-MRBI: augment RFI fit with normalized inverse-action secant penalty gamma||C y-u||^2; gamma=0 reproduces RFI. Central secants of F, not f-z. For locally Lipschitz J, e_new=(I-CJ)e+O(||C||||e||^2); sampled inverse action is not a full inverse, norm bound, or contraction certificate.

Equilibrium path: delta=z*-zhat, S_a=[F(zhat+a delta)-F(zhat)]/a. Exact root gives S_1=r, approximate root gives S_1=r+F(z_ref). Integral Jacobian identity r=(integral_0^1 J_F(zhat+t delta)dt)delta; if invertible delta=Jbar^{-1}r. Lipschitz J bound ||r-S_a|| <= L(1-a)||delta||^2/2 for exact root, plus ||F(z_ref)|| for approximate root. This is standard calculus, not by itself novel.

MRBI-RF: actual perturbed-state pairs p=zhat +/- a u, (f(p)-p,z_ref-p), one nominal + six extra observations; same two-call online RFI update. Affine F and zero-mean isotropic unit covariance: E||E_C(z+a u)||^2=||E_C(z)||^2+a^2||I-CJ_F||_F^2; general covariance trace(K Sigma K^T). With matched second moment, multiscale and single-scale expected objective identical in affine case. Nonlinear Taylor cross terms matter. Normalized and branch-aligned probes are not standard Gaussians. No global root/basin guarantee. Mathematical linkage is substantive motivation, not proof of algorithmic equivalence or novelty.

## 3. Verified research progression and evidence map

All figures below summarize previously reported/recorded experiments; consult linked validation files and local CSV/config/weights for exact definitions and provenance. Do not treat development results as independent test results.

| Stage | Key outcome / source |
|---|---|
| Original archive and v1.1 correction | `2b3c50b`, `162b2dd`, `1a59078`; [theory](../theory/residual_geometry.md) |
| Matched-budget/cheap geometry/adaptive restart | `40598cc`, `45ba158`, `72d92ce`; negative. |
| Trained dense MNIST DEQ | `6429376`, `0c2dae4`; 97.9% test accuracy, easy convergence; no demonstrated initializer advantage. |
| Historical total cost | [results](../validation/historical_cost_results.md); zero mean 23.5 total F / .805 ms, v1 4968.45 /197.16 ms, v1.1 8623.09 /341.26 ms; same success/accuracy, final solver nfev alone misleading. |
| MDEQ CIFAR reference | Official TorchDEQ pinned `4f6bd5fa66dd991cad74fcc847c88061764cf8db`; official CIFAR 95.020% full test reproduced; [reference](../validation/mdeq_reference.md). |
| Learned static/geometry/history | `293ec79`, `d88fd18`, `bd86a1c`, `385a418`; apparent history benefit almost entirely due to upstream Anderson returning F(X) rather than evaluated X. Use controlled fixed05 strong baseline. |
| RFI confirmation | `35e96ba`; 1000 official CIFAR test inputs, budget10 cross residual .055929 vs learned2 .063573 (-12.02%), matched local .055879 (no superiority). At 8 calls accuracy94.5% vs zero91.6%; at larger budgets comparable. |
| Time to target | [results](../validation/mdeq_target_results.md); 256 disjoint official test, 3 repeats, Anderson .01 target cross vs zero NFE -10.50%, latency -9.04% (CI5.31–12.43% reduction); no time superiority vs strong learned/local controls; identical predictions. |
| ImageNet | [results](../validation/mdeq_imagenet_results.md); 1000 disjoint validation images; cross vs learned2 Anderson10 residual -7.60%, matched local equivalent. Anderson10 accuracy67.9 vs zero53.7, BUT original fixed-point zero already70.7, cross72.2. No cell success at rel1e-3. Calibration from separate validation subset, not training archive. |
| HyperDEQ comparison | [results](../validation/mdeq_hyper_confirm_results.md); paper-inspired adaptation (not official implementation), frozen 4000-step variant; 1000 new official CIFAR test images, cross vs adapted residual -34.12%, vs conv initializer -22.16% at budget10, no accuracy/time superiority. |
| Weight initialization | [results](../validation/weight_initialization_results.md); 5 seeds, Gaussian/orthogonal/GOE, scales .3/.7/1/1.6. Historical base never improves aggregate success across 12 conditions, large overhead. Eligible 1696 cells zero88.56%, learned2 95.52%, feedback95.99%; seven failed fit cells all GOE, no universal superiority. |
| Isotropic A-MRBI | [results](../validation/mdeq_amrbi_isotropic_results.md); 13,056 dev rows, no gain vs RFI. |
| Aligned A-MRBI | [results](../validation/mdeq_amrbi_aligned_results.md); 22,272 dev rows; aligned multi .0176% worse than RFI at budget10, negligible. |
| Online refinement | [results](../validation/mdeq_mrbi_online_results.md); 4,224 dev rows, gate activated 0/128; overhead/restart worsens RFI by32.05% at20, forced multi worse265.87%. |
| Stress/low data | [results](../validation/mdeq_amrbi_robust_results.md); 512+512 disjoint official test images; clean noninferiority passes 1% margin, degraded multi .0808% worse than RFI, local better. Inverse-action error improves .156% aligned/.339% isotropic vs RFI, single matches or beats multi. 32 calibration images enough for similar average degraded residual for RFI too. |
| Path secants | [results](../validation/mdeq_amrbi_path_results.md); 10,752 dev rows, best multi .0344% worse vs RFI, endpoint essentially identical. |
| MRBI-RF | [results](../validation/mdeq_mrbi_rf_results.md), `484d15a`; 21,504 dev rows; primary aligned multi at8 worsens3.94%; isotropic multi improves .97% but single middle improves1.58%, matched local improves4.03%. No multiscale-specific benefit; at32/256 augmentation worse. |

## 4. Current scientific decision

User insists on preserving MRBI as central idea and integrating RFI as a genuine extension, not simply relabeling it. Need satisfy reviewers, not force a positive outcome. Current evidence supports RFI; it does not support a practical incremental benefit of explicit multiscale perturbations. Clean noninferiority does not establish necessity or equality across all metrics. All negative results retained. Multiple stop rules failed. Independent consultation now supports a targeted mechanistic screen rather than another parameter sweep; the suggested proof assumptions and curvature diagnostic require correction. See the assessment. Potentially useful direction: mathematically characterize when multiscale observations reduce to an efficient residual correction, with a nontrivial theorem or testable prediction. Do not claim a new theorem from a standard identity alone; verify novelty against learned initializers, inverse-action/preconditioning, multisecant/quasi-Newton and related work. Consider whether substantial method change requires editorial clarification. No final title/abstract/contribution decision yet.

## 5. Next actions (ordered)

1. Consultation received and assessed. Next proposed task: corrected Gaussian/affine matched-moment theory, small curvature screen (even and odd nonlinearity plus direct moment gap), and scalar beta-I control. See [assessment](CONSULTATION_ASSESSMENT.md). No new experiment launched; no final method naming or AE contact authorized.
2. Decide defensible MRBI/RFI integration, or explicitly separate them if evidence demands. Design at most targeted, prespecified decisive experiments if warranted.
3. IGNN-Solver distinction and optional graph-domain evaluation. Official repository landrarwolf/IGNN-Solver; old dependency versions may conflict with local Python3.13. Avoid transductive leakage. No graph experiment done yet.
4. Address all reviewer comments explicitly, including corrected vector theory and full computational accounting. Check whether trained model inference adequately addresses R1; no training improvement claim.
5. Rebuild regular paper <=12 pages, with clean source/PDF, supplementary detail and point-by-point response. Manuscript and reviewer responses stay off GitHub unless owner explicitly changes instruction.

## 6. Execution environment and artifact recovery

Private repository `dvlahek/multiscale-residual-initialization`, main. Windows clone `E:\JOB\Develope\multiscale-residual-initialization\multiscale-residual-initialization`; sibling `../torchdeq-reference` pinned above. Local Python3.13.7, PyTorch2.13.0+cu130, RTX5070 Ti Laptop GPU 12GB, CUDA13.0. User runs GPU experiments locally and sends config/CSV/weights; never assume access to local disk. Checkpoints in Downloads mdeq_cifar.pth / mdeq_imagenet.pth; frozen hashes and cohort IDs in validation protocols. ImageNet val+devkit E:/datasets/imagenet. No Actions. Code and validation summaries in GitHub; raw artifacts local. Before reruns preserve output folders; verify hashes; no overlap of calibration/development/test IDs. Use frozen weights for independent confirmations, not repeated tuning on official test cohorts. Check current repository HEAD before any write.

Latest completed run: `python -m experiments.mdeq_mrbi_rf --device cuda --batch 8`, outputs/mdeq_mrbi_rf_dev, config.json, fit.csv, eval_8.csv, eval_32.csv, eval_256.csv, mrbi_rf.pt. Results recorded in linked validation note. No new run currently launched. Independent consultation has been supplied and reviewed; use the assessment for the next task.

## Latest work unit: reduction screen implemented

See [protocol](../validation/reduction_screen_protocol.md). Added paired affine/cubic diagnostics, MDEQ scalar feedback control and dense screening. Commands: python -m pytest tests/test_reduction_screen.py -q; python -m experiments.mdeq_reduction_screen --device cuda; python -m experiments.dense_reduction_screen. No results yet. Fixed-C loss gap only; operator-moment analysis deferred. Next: inspect both output directories and decide whether a dense matched-budget trial is justified.

## Latest results: reduction screen completed

See [results](../validation/reduction_screen_results.md). MDEQ scalar beta .554562; RFI 14.07% lower pooled residual at 10 calls on train-dev (504/512 wins), no accuracy/latency superiority; matched local stronger overall. Smooth breast cancer tanh loss-gap slope ~3.98, median absolute relative gap ~1.4%, p90 6.8–8.6%; MDEQ slopes ~1.9–2.3 at tested smaller scales despite larger even/odd indices and smaller relative gaps. MNIST radius2.8 calibration coverage 52/640, all maps fail gate, no screen. Next proposed: one matched-budget dense breast-cancer multi-vs-RMS trial, plus normal-equation/operator-gap diagnostic. No new code/run in this results work unit; no editorial contact. Preserve negative results and avoid treating fixed-C gaps as solver improvements.

## Latest work unit: dense MRBI reduction trial implemented

[Protocol](../validation/dense_mrbi_reduction_protocol.md). Same screened Gaussian 1.6 maps, new disjoint development inputs, matched 12-probe multi/RMS arms, paired normal-moment/operator diagnostics, actual hard-capped derivative-free hybr budgets 40/80/160, root bookkeeping. Primary80 gate >=2pp success and >=.05 log10 residual reduction vs RMS; no new tuning. Run python -m pytest tests/test_dense_mrbi_reduction.py -q and python -m experiments.dense_mrbi_reduction. Return outputs/dense_mrbi_reduction_dev. No execution observed; no manuscript/editor changes.

## Binding revision priority — existing manuscript, not a new paper

Owner explicitly directs us to avoid scope divergence and focus on acceptance of the existing TPAMI revision. Read [REVISION_SCOPE.md](REVISION_SCOPE.md) before proposing further work; it supersedes expansive exploratory plans above. Finish the already implemented dense trial, then reviewer closure and manuscript reconstruction. Additional experiments only when they address a concrete unresolved review objection or confirm a prespecified positive result. No new paper, no unsupported equivalence or superiority claims, no editorial contact without approval. Formal deadline remains 2027-01-30.

## Dense trial startup fix

User reported three original tests passed (2.95 s), then config serialization failed before numerical execution: NumPy int64 in excluded_previous_ids/reserve_ids. Convert both sets to sorted native int lists; add regression test. No split, model, solver, budget or gate changed. Rerun after pull; use a fresh output directory if needed. No numerical results yet.

## Latest results — dense trial complete, exploratory multiscale search closed

See [dense results](../validation/dense_mrbi_reduction_results.md). All 11,520 evaluation rows, five fits, 40 moment rows, 640 reference rows inspected directly; operator hash matches. Primary multi vs RMS at80: -0.3125pp success and -.044444 log10 residual gain, both fail. RFI at40 64.06% vs zero11.09%, learned2 47.34%, beta48.75% on development. Paired moment slopes ~3.54/3.85 but operator relative/absolute slopes ~2.51/2.36, so no numerical fourth-order operator claim. No further multiscale tuning or confirmation. Next: review-closure matrix, independent scalar baseline confirmation, check original cost-matched multistart evidence, resolve R1 training gap and compact theory/literature/12-page revision. No new experiment launched here.

## Current claim discipline

See [CLAIM_EVIDENCE.md](CLAIM_EVIDENCE.md) for positive results, claim limits and reviewer-driven priorities. Full MRBI-RF multi improves several baseline outcomes in dense development but does not beat RMS or nominal RFI at the tightest budget. Do not equate the extension with historical MRBI or claim multiscale-specific benefit. No new experiment initiated; next reviewer closure.

## Reviewer-directed validation implemented

[Protocol](../validation/reviewer_closure_protocol.md). Frozen scalar confirmation on fresh official CIFAR512 at positions5536:6048, no refit; direct historical v1/v1.1 base/hybrid vs per-input F-capped and F+J-capped multistart. Commands in protocol. Await two output directories. No new multiscale search; no numerical execution observed yet. User also requests independent Claude review of revised evidence/response coverage, supplied as local consultation package (not committed).
## Latest results — reviewer-directed tests completed

[Results](../validation/reviewer_closure_results.md): 40,704 rows directly inspected from novadva.zip. Frozen CIFAR512 scalar confirmation passes both primary contrasts: cross -12.78%, local -13.04% residual vs beta, Holm significant. Clean8 cross +4.49pp accuracy vs zero, secondary; no accuracy superiority vs learned or beta, all clean20 predictions identical. Historical v1/v1.1 base/hybrid lose aggregate success to matched-F and F+J multistart in Gaussian1.6/GOE1.0, complete cost audit; no general historical superiority. R2.3 representative direct test complete. Next reviewer closure matrix, theory and training-in-loop decision; await Claude analysis. No further multiscale or scalar tuning.

## Latest decision — second consultation and proposed experimental freeze

Read [SECOND_CONSULTATION_CLOSURE.md](SECOND_CONSULTATION_CLOSURE.md) first for current plan, superseding pending-test and exploratory proposals above. Both A/B completed; A passes both structured-vs-scalar comparisons; B favors multistart over historical MRBI. Recommend no further new experiments, narrow scope to frozen pretrained inference, two compact mathematical propositions, corrected original MRBI plus distinct RFI extension. Proposed revised title pending author approval. Next assemble verified total-cost tables and same-cohort budget curves, check original manuscript claims and primary literature, reconstruct 12-page regular paper and point-by-point response. No manuscript editing, editorial contact, or new experiment in this work unit.

## Author direction — MRBI framework with residual-feedback improvement

2026-12-03: Owner proposes presenting RFI as an improvement component within the MRBI research framework, rather than a replacement paper/method narrative. Adopt as manuscript framing, subject to precise claims: original/corrected online MRBI remains separately defined and audited; RFI is a distinct offline-calibrated two-map initialization extension motivated by residual observations. It is the zero-scale member of the new calibration family, not a limit of the original optimizer. Do not depict untested sequential MRBI+RFI execution, claim a combined algorithm was evaluated, or attribute RFI gains to multiscale probing. Positive results belong to evaluated RFI arms; negative scale and historical multistart findings remain visible. No new experiments. Proposed title still open. No advance editorial contact planned at present; manuscript category may need administrative clarification. No message sent. Next: manuscript/exhibit assembly and point-by-point response.

## Reviewer closure matrix

See [REVIEWER_CLOSURE_MATRIX.md](REVIEWER_CLOSURE_MATRIX.md) for original-state/reviewer/new-evidence comparison and evidence-readiness scores (not acceptance odds). Scientific evidence is largely available; original objective/multiscale contribution and novelty remain material risks. Next build manuscript and actual response. No new experiments or editor contact.

## Source-level MRBI–RFI continuity

See [MRBI_RFI_CONTINUITY.md](MRBI_RFI_CONTINUITY.md). Original Newton-correction motivation and original related-work compatibility with learned initializers, plus exact nesting in NEW residual-observation family, support extension framing, not algorithmic equivalence. Direct Gaussian1.6 weight-grid comparison exists, all five fits eligible: historical hybrid66.25%, static93.75%, feedback95%. No further runs, no fabricated combined method, no title approval or editorial contact. Continue actual manuscript.

## Stage 1 manuscript working copy delivered

Author supplied Article_text.zip, original main.tex 1191 lines, SHA256 e5123e361a62fa71f6c541829636ad18854b3718b512730bd58b3c5b977b028d; nested archive main.tex identical. Local-only TPAMI_revision_stage1.zip SHA256 c77188bb1413f6758afe868ada2be0294f4dfcaaf26e53e070f43a1b3dfdcc3e contains preserved original tex/bib, new methodology.tex (SHA256 79cc39556b09be06d7b2b7c0f7e75b922b1d503c45ffe5ac890149353e184173), integrated working main.tex with draft notice, original figures/appendix, working PDF and isolated methodology preview. Both compiled using pdflatex/bibtex8, final logs no undefined references/citations or overfull boxes; preview visually checked, 3 pages; integrated draft 14 pages before bios/photos, not submission-ready. Full-paper visual review not done. Original title, abstract, related work, experiments, results, discussion and conclusion intentionally retained for subsequent revision; still contain unsupported legacy claims. No manuscript text or correspondence committed. Stage1 includes historical MRBI objective and continuation-bug disclosure, vector Stein proof/sign and sigma_min counterexample, Newton-correction bridge and explicit distinct RFI fit/online procedure, affine matched-moment theorem with parameter ridge and branch projection, finite-sample and cost caveats. Stein 1981 and Bishop 1995 verified bibliographic details added; original bib accents normalized in working copy. Next: publication-ready cost and result exhibits from frozen cohorts, then replace historical Results/Protocol and correct claims, related work, abstract/title, 12-page limit including bios/photos, exact responses. No new experiments, no editor contact.

## Author requirement — cumulative blue revision marking

All added and changed material must appear blue in the annotated revision relative to the originally submitted manuscript; unchanged original sections remain black. Preserve this across all subsequent stages, not merely changes since the previous working version. TPAMI main PDF remains clean black text; annotated version is for Summary of Changes. Local-only TPAMI_revision_stage1_blue.zip SHA256 2d59dbdcc28d7c4de34b74c127d255a4b590aefe0b9fb617395b86cf3b7ca9f8 delivers shared main.tex (clean), main_marked.tex wrapper (blue), both 14-page PDFs, both 3-page methodology previews, original sources and figures. Entire replaced Methodology is blue as a block (including reused notation), added draft notice and new/edited bibliography records blue; original sections outside replacement black. Deleted material not displayed. No scientific changes since stage1; exact source equality after removing marking wrappers, clean/marked PDF text identical page by page, black/blue span verification, successful LaTeX/BibTeX builds, no unresolved refs or overfull boxes. Both versions still working drafts, not submission-ready. Continue exhibit assembly with cumulative markings. Manuscript remains local; no new experiments or editor contact.

## Stage 2 — evaluation, results and exhibits delivered locally

Local package TPAMI_revision_stage2_blue.zip SHA256 991f4f0a86512db0e587637acb79560c400ba160c87d50501b57c999acb3b88f, 35 files. Recomputed frozen CSV summaries and paired contrasts via build_exhibits.py (input hashes in exhibit_provenance.json, reset bootstrap seed42 per contrast; slight CI differences vs prior reports). Six tables: complete historical hybrid resource-envelope audit, all 12 weight-init conditions/fit coverage, equal-budget CIFAR/ImageNet, paired controls, offline cost, multiscale ablation. Same 1000-image CIFAR cohort budget curve, clean and blue variants. Replaced Evaluation and Results/Discussion in LaTeX. New publisher-verified citation: D. Vlahek, A hybrid gaussian-wavelet multiscale algorithm for zero localization in oscillatory functions, Numerical Algorithms, published 2026-09-04, DOI 10.1007/s11075-026-02484-8 (abstract and metadata only, full text not available here). Added careful scalar motivation and vector limitation; do not infer vector guarantees. User indicated this is the article; no separate new PDF visible at package creation. Both clean and marked compiled 10 pages, matching extracted text per page, cumulative blue sections/tables/figure, checked page thumbnails and detailed table page, no final unresolved citations or overfull boxes. No author warning resolved yet. Original title/abstract/introduction/most related work/conclusion intentionally provisional, retain outdated claims; must rewrite before submission. No author bios/photos yet. Next Stage3: verified literature, cohesive narrative and abstract/contributions/conclusion, title decision, bios/photos and exact response. No new experiments, no editor contact or manuscript committed.

## Binding writing style and revised Stage 2 copy

Read [WRITING_STYLE.md](WRITING_STYLE.md) before any manuscript or response editing. Author's 2023 TNNLS article is primary style model; no colon/semicolon/em-dash sentence connectors in new prose, standard terms, direct evidence-linked interpretation, cumulative blue. Local TPAMI_revision_stage2_author_style_blue.zip replaces earlier Stage 2 working copy. Clean/marked both 11 pages with matching text; equations and numeric tables unchanged. Next Stage 3 front matter, related work, conclusion and page reduction. No new experiments/editor contact.
