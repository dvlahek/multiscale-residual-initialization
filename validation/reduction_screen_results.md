# Reduction-screen results: matched-moment loss gaps and scalar control

Date 2026-12-03. Direct inspection of owner-supplied novi.zip (SHA-256 5c689ffb3de102bebe29b2e289d903544fa960b91c9a822c72a2ac39e56966b6), using Python/pandas. Both configs completed=true. MDEQ 9,216 evaluation rows, 128 per condition/method/budget, no duplicate keys or missing values, exact total and component budget sums, correct accuracy/success flags; evaluation IDs match config and disjoint from recorded fit IDs. Screen 3,072 rows, 2,280 eligible, 792 intentionally missing diagnostic fields for ineligible reference targets. Dense 2,480 rows, all breast cancer, no missing numeric values. No rehash of frozen original weights; hashes are recorded in config. No raw CSV committed. Unit-test execution not independently observed.

## Scalar control

Global fitted beta=.554561533825047, 253/256 valid, 21,504 sample-map calls, 25.3706223s shared calibration. Same frozen predictor and fixed05 solver for all controls. New train-development 128 images, not independent official test. Mean relative residual at total 10 calls:

| method | clean | noise | contrast | blur |
|---|---:|---:|---:|---:|
|zero|.122493|.092045|.270310|.238465|
|picard1|.075939|.059908|.242660|.235706|
|beta|.065114|.057606|.174348|.187137|
|learned2|.063537|.058618|.157031|.179797|
|feedback_cross|.056072|.051049|.145766|.163166|
|matched_local|.055936|.051511|.143021|.148040|

RFI vs beta, pooled equal condition/image weighting: mean residual reduction 13.788735%,14.074992%,7.114948% at 8/10/20; wins 510/512,504/512,471/512 sample-condition cells. At 10 condition-specific reductions clean13.8857%,noise11.3824%,contrast16.3939%,blur12.8093%. Image-cluster paired bootstrap (average four conditions per image; 10,000 resamples seed40327) 95% CI [13.457790,14.685815]% reduction, two-sided Wilcoxon on image-averaged values p=9.513e-23. Development-only inference, not confirmatory. RFI vs learned2 reductions9.43/9.35/4.10%; vs unit Picard31.42/32.26/17.94%; matched local wins pooled mean at every budget (RFI worse4.25/4.40/2.11%). At 10, scalar vs RFI accuracy mixed (noise64.84 vs62.50%, blur73.44 vs72.66%, contrast both92.19%, clean both100%). No accuracy superiority established. Single-pass batch timing at10 beta97.737ms, RFI98.360ms, learned2 95.733ms, local103.024ms. No timing superiority. Add scalar baseline in independent evaluation before final claims.

## MDEQ loss-gap screen

32 calibration images x four conditions x three direction families x two draws x four t. Reference eligibility clean32/32, noise32/32, contrast20/32, blur11/32; 95/128 image-condition pairs. Severe selection bias possible; especially blur results conditional on valid reference. Deduplicated shared sample-map calls reference10496, nominal256, probes24576, total35328 (in addition to scalar fit). Measured fixed-C loss, not independently fitted operator or solver difference.

At t=1, pooled eligible rows per family 190. Median even/odd indices, median absolute relative loss difference and p90:

| family | even | odd | median abs gap (%) | p90 (%) |
|---|---:|---:|---:|---:|
|gaussian|.243882|.224277|.2107|.3783|
|sphere|.242379|.224251|.2266|.3690|
|aligned|.434740|.437818|.6206|1.5652|

Mean signed relative mixture-minus-RMS gap gaussian -.2148%, sphere -.2219%, aligned +.2286%. Small fixed-C loss gap despite substantial measured nonlinearities. The suggested even-index .2 threshold would incorrectly prioritize MDEQ over smooth dense regimes for a large scale effect. At t=1 aligned p90 clean1.2863%, noise1.0032%, contrast2.2071%, blur2.2135%; gaussian medians .1717/.2894/.1463/.2060%. No universal near-affinity conclusion.

Median absolute unnormalized loss gap across t=.125,.25,.5,1:
gaussian .02046325,.06660122,.32212467,2.00052647;
sphere .02486360,.06428140,.35594726,2.09539266;
aligned .07355790,.30590653,1.75302910,4.27805264.
Descriptive log-log slope using first three t: gaussian1.9883,sphere1.9198,aligned2.2874; all four slopes2.2108,2.1660,2.0104. Does not verify fourth-order scaling at tested radii. Possible causes include nonsmooth activation boundaries (check actual architecture), finite perturbation scales, and numerical precision; cannot infer causality or asymptotic order. The smooth theorem is not a universal MDEQ theorem.

## Dense smooth tanh screen

Breast cancer Gaussian1.6: all five fit maps passed 80% coverage, valid624/640. Screen eligible 155/160 first-32 calibration positions, 2,480 rows across two families, two directions, four t. At t=1:

|family|median even|median odd|median abs relative gap (%)|p90 (%)|mean signed (%)|
|---|---:|---:|---:|---:|---:|
|gaussian|.096970|.032119|1.4277|8.6091|-.8834|
|sphere|.096665|.033184|1.4067|6.7892|-.5367|

Seed0 Gaussian median absolute gap5.5428%, p90 14.5343%; sphere3.9044%, p90 11.4036%. Other seeds vary. No evidence that gap implies improved solver or a particular sign in all samples.
Median absolute unnormalized loss gap for t=.125,.25,.5,1:
gaussian 1.111864e-5,1.767618e-4,.002760854,.037555998;
sphere 9.447258e-6,1.453356e-4,.002332677,.033359154.
Log-log slope first three points3.9780/3.9739; all four3.9131/3.9362. This is strong descriptive numerical consistency with smooth fourth-order matched-second-moment loss expansion on this tanh model class. Not an operator or convergence theorem, no independent test.

MNIST radius2.8: reference valid19,10,10,5,8 of128 across seeds; total52/640=8.125%, all five maps fail predefined 80% gate. No screen rows by design, not missing computations. Cannot judge multiscale effect there. Non-contractive root-reference failure must not be interpreted as proof of multiscale benefit or harm. No posthoc lowering of gate, no replacement of screened inputs. A separately specified reference protocol might be needed for multi-root cases, but avoid further open-ended experiment search.

## Decision and next step

The direct loss-gap screen (not even-index alone) identifies breast cancer Gaussian1.6 as a reasonable candidate for one targeted, independently specified dense development comparison of multi vs RMS with matched actual observations, scalar and nominal RFI controls, fixed ridge, total solver-call budget, root-distance/basin bookkeeping and coverage reporting. The smooth fourth-order result is promising; non-smooth MDEQ behavior must be discussed separately. Do not equate small curvature with small gap or infer improvement from loss-gap magnitude. The scalar control confirms structured RFI adds numerical benefit over a single coefficient in development, but matched local remains stronger on pooled degradations. Next proposed experiment: verify fitted normal-equation moment/operator differences and test downstream benefit in breast cancer (new map seeds and inputs for subsequent independent confirmation only if development passes). No new experiment implemented in this work unit; no literature novelty verification or editor contact.
