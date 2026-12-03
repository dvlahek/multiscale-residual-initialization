# Frozen A-MRBI stress and limited-calibration results

Uploaded ZIP SHA-256 f8955fab153f1fcd7ffa83cc6bf745fff47c72c3f450c471032fb49114627cdc. Direct CSV audit: 36,864 stress and 92,160 low-data rows, 512 per cell, no missing/nonfinite values, duplicates, map-count or prediction/success-flag errors. Cohort IDs agree with configs; stress and low-data test IDs disjoint. All four smaller fits executed; reference coverage 8/8,16/16,32/32,64/64. lowdata.pt hash matches config ac42113b86858c32557692359ca3f9e0ca00cb95a99092ef7debc3c50282786b. Original frozen artifacts were not supplied again. Geometry CSV 1,536 rows, eligible sample-condition pairs 205/256 per direction family (clean64, noise64, contrast50, blur27); diagnostic conclusions restricted to eligible references.

## Stress
Primary 10-call average over degraded conditions: zero .196524565, learned2 .128841941, matched_local .111682548, RFI .117260899, single .117310782, multi .117355635. Multi worsens vs RFI by .080791% (paired image bootstrap 10,000 resamples seed40323, 95% interval .076552–.085037% worsening; 32/512 wins; two-sided Wilcoxon p4.52e-81) and single by .038234% (interval .036015–.040417%; 21/512 wins; p3.19e-82). Neither primary superiority contrast passes in the desired direction. Matched local is better by a practically material margin (multi +5.079654%). Clean multi worsens .020719%, one-sided upper 95% bootstrap bound .025609% < predefined 1% margin: clean noninferiority passes, not exact equality. All 10-call predictions identical across RFI/single/multi on all four conditions. P95/p99 do not show consistent tail improvement: blur RFI .258301/.341543, multi .258636/.341932, matched local .226863/.291785; contrast RFI .236479/.304692, multi .236861/.304867; clean RFI .087779/.114414, multi .087734/.114551; noise RFI .069241/.075140, multi .069219/.075153. Synthetic corruptions, not CIFAR-10-C.

Geometry normalized inverse-action error, pooled eligible sample-condition pairs: aligned RFI .630821708, single .629835573, multi .629837400 (multi improves .156036% vs RFI, worse .000290% vs single); isotropic RFI .799368268, single .796514302, multi .796661086 (multi improves .338665% vs RFI, worse .018428% vs single). Small empirical inverse-action improvement, no multiscale-specific advantage, no full inverse/contraction certificate. Coverage selection matters.

## Low data
Mean degraded residual at 10 calls:
| calibration images | RFI | single | multi |
|---:|---:|---:|---:|
|8|.122082053|.121942647|.121997409|
|16|.117064543|.117061089|.117102423|
|32|.116401160|.116443942|.116477732|
|64|.116545921|.116590638|.116631120|
|256|.116846823|.116897639|.116943371|

Multi improves RFI at 8 by .069333% (95% paired bootstrap CI .058195–.080447%, 363/512 wins); single is still better. At 16/32/64/256 multi worsens RFI by .032358/.065784/.073103/.082628%. No practically material multiscale benefit. All-condition mean at 32 multi .101685 vs 256 RFI .101623, but 32 RFI .101629 already nearly identical. Clean at 32 multi .057305 vs 256 RFI .055953, so no claim of equal clean performance. Nested one-prefix learning curve only; no repeated calibration draws. Shared fit map-sample calls 840/1680/3360/6720; time 2.975/3.544/5.120/10.247s, includes shared reference/predictor/feedback/probes, not separate deployment timing.

Decision: offline aligned regularizer preserves RFI but fails primary robustness superiority and does not justify multiscale-specific claims. Keep negative outcomes. Do not select alternative gamma on these test cohorts.

## Final targeted path-secant development experiment
F=z-f(z), r=-F(z_hat), delta=z_ref-z_hat, S_a=[F(z_hat+a delta)-F(z_hat)]/a. For exact root S_1=r, for approximate reference S_1=r+F(z_ref). Evaluate actual endpoint; no pretending reference exact. For J_F Lipschitz L and exact root, ||r-S_a|| <= L(1-a)||delta||^2/2 (integrate J(z_hat+t delta) and J(z_hat+a t delta) on t in [0,1]). Thus ||Cr-delta|| <= ||CS_a-delta||+||C||L(1-a)||delta||^2/2. For approximate reference add ||C F(z_ref)||. This identity is standard integral calculus, not by itself a novel theorem or a guarantee of RFI improvement. Previous central secants do not instantiate this exact path construction.

Use same 256 calibration images and frozen one-call predictor, reference80 and relative residual <=1e-3. One-sided path probes at .25,.5,1. Every bank gets ONE path observation per valid image, same delta target and same operator capacity. Single-scale banks use a fixed scale; multi assigns one scale to each calibration image by a fixed balanced permutation independent of reference success. All three scales computed in shared fit, 3 actual additional map calls per batch image, one observation per candidate per valid image. This tests mixing scales across calibration instances, not all scales per instance. Normalized objective as before, gamma .01,.1,1,10, ridge .01. Endpoint control nearly duplicates feedback and is useful to isolate the effect of the additional penalty. No new backbone training or extra online evaluation.

New development cohort from CIFAR train positions 11520:11648, same deterministic train permutation, 21 methods x 4 conditions x 128 = 10,752 rows; exact budget10 only. Reuse synthetic corruptions as defined in stress protocol, not the previous test images. Primary mean degraded relative residual; select within families on development. Require multi >=1% reduction against RFI and strongest single-scale and <=1% clean mean worsening before new untouched test. Matched local is a strong additional control, report it transparently. No tuning on earlier official test results. If this path formulation does not provide materially useful benefit, close geometry extension experiments; separate RFI and corrected historical MRBI rather than claiming unsupported superiority. Code has not been run on the external checkpoint.

    python -m pytest tests/test_mdeq_amrbi_path.py -q
    python -m experiments.mdeq_amrbi_path --device cuda --batch 8

Return config.json, eval.csv, path.pt.
