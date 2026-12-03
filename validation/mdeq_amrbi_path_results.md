# Equilibrium-path MRBI development results and geometry-extension decision

Directly audited uploaded config SHA-256 379c00e6032ac788e771131e818aa915f99289db55ff93e6919fead408a9da52, CSV 968c9fae5cead79b04360211d9f568c3401a6453dbacc42344a7a1015326c91a, path.pt 9bfa3a392ecd244dda4e323c3f2f779cc642feff31029273d0bc24f3fd345492. Weight hash equals configuration. Loaded with weights_only=True: 17 banks, each four matrices (57x32,89x64,153x128,281x256), 99,040 stored entries per operator, all finite, zero intercepts. All 10,752 CSV rows present, 128 per 21-method/4-condition cell, no missing values, nonfinite numeric fields, duplicate keys, budget/accounting errors or invalid accuracy/success flags. Fit and evaluation IDs match deterministic train permutation seed 41591 positions 128:384 and 11520:11648; disjoint. Frozen checkpoint/predictor/feedback/matched-local hashes reported in config, not independently rehashed in this upload. Refit and frozen RFI per-sample per-condition relative residuals exactly equal.

Calibration 253/256 valid, scale assignments 86/84/83; identical moment counts across scale banks. Actual shared reference/feedback/path calls 20,992/512/768 = 22,272 map-sample calls; 23.096425 seconds (excludes earlier predictor fitting). One path observation per candidate per valid image; multiscale assignment across examples, not multiple scales for each individual image.

Mean relative residual at exact total budget 10:

| Method | Clean | Noise | Contrast | Blur | Mean degraded |
|---|---:|---:|---:|---:|---:|
|zero|.120957224|.091405599|.268800893|.237898498|.199368330|
|learned2|.062252069|.058751266|.154724422|.177461763|.130312484|
|matched_local|.053978787|.050501056|.141826173|.146998622|.113108617|
|rfi|.054153811|.050353954|.144556542|.161900280|.118936925|
|endpoint .1|.054155007|.050353166|.144553018|.161899889|.118935358|
|half .01|.054168815|.050366237|.144605312|.161955694|.118975747|
|quarter .01|.054183365|.050377095|.144661521|.162014278|.119017631|
|multi .01|.054169046|.050366285|.144608380|.161958679|.118977781|
|multi .1|.054298775|.050481920|.145069800|.162466393|.119339371|
|multi 1|.055120766|.051366005|.147875349|.165498656|.121580003|
|multi 10|.056187299|.052563307|.151575831|.169333477|.124490872|

Primary degraded endpoint: best multiscale gamma .01 worsens RFI by .034351%, wins 14/128 by mean degraded residual per image, worsens strongest single-scale (endpoint .1) by .035669%; clean mean increase .028133%. Endpoint .1 improvement vs RFI .001318%, 76/128 wins, negligible and development-selected. Half .01 worsens .032641%; matched local reduces RFI residual 4.900335% (120/128 wins). All predictions identical between RFI and multi .01 across all four conditions. RFI improves zero degraded mean by 40.343120% and learned2 by 8.729447%. No statistical confirmation or latency claim from this development cohort. The primary prespecified >=1% improvement against RFI and strongest single scale fails.

## Decision
Close this geometry-extension search under the agreed stop rule. Isotropic, aligned, corruption, limited-calibration, online and path experiments do not establish multiscale-specific practical superiority. Clean noninferiority of the frozen aligned method and small empirical inverse-action improvement are valid but do not by themselves establish additional utility, since strongest single-scale controls match or outperform multiscale. Do not select a different gamma or endpoint after seeing held-out outcomes. Retain all results. The endpoint relation S_1=r for exact roots (S_1=r+F(z_ref) for approximate references) provides a common mathematical perspective, not proof that RFI implements historical Gaussian MRBI. The original Hadamard statistic estimates the smoothed Jacobian diagonal, not sigma_min. Original MRBI/hybrid must remain historically and methodologically distinct. RFI is an empirically supported learned extension of the broader solver-aware residual initialization research question, not a proven multiscale localization algorithm. Proposed manuscript revision: preserve initialization-as-inference-design framing, report original MRBI limitations and corrected math, present RFI separately as an amortized residual-conditioned alternative, disclose offline cost and negative ablations, use a title without unsupported multiscale performance claims unless clearly scoped to the comparative study. Discuss substantial method revision with editor as appropriate. Graph architecture validation and manuscript/response remain open; do not begin further geometry tuning. No raw artifacts committed.
