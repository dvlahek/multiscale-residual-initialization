# Frozen hypersolver comparison: independent CIFAR-10 test

CSV SHA-256 d36eb7bc42d4139ed80e5f29fdd242842cf9c75fd42445e4c1243b42ef71d8d2. 36,000 complete finite rows, no duplicate sample/method/budget keys; 1,000 observations per cell and 125 batches of eight. No total or component budget errors, incorrect final-check counts, accuracy or success flag errors. Labels and batch membership consistent by sample. Test IDs match configuration and exact torch.randperm(10000, seed 97153)[1512:2512]. Zero overlap with all three preceding test cohorts. Fit IDs match original training permutation [128:384], seed 41591; train and test IDs belong to different splits. Configuration reports no fitting. All five previously supplied coefficient/controller artifacts match recorded hashes; backbone checkpoint hash is recorded in configuration, not independently rehashed here. 

## Prespecified primary endpoint

At 10 total map calls including initialization and final residual evaluation, mean relative residual. Paired bootstrap over 1,000 images with 10,000 resamples, NumPy RNG seed 42, iterate budgets in order 8,10,14,20, draw image indices then batch indices per budget and reuse within each budget. Reduction = 100*(1-mean(candidate)/mean(control)).

| Comparator | Reduction (%) | 95% CI | Paired wins | Wilcoxon p |
| --- | ---: | ---: | ---: | ---: |
| HyperDEQ adapted, 4000 steps | 34.118973 | [32.404037,35.794205] | 938 | 2.992754e-157 |
| Conv initializer, 4000 steps, same Anderson05 | 22.164217 | [21.504214,22.835333] | 977 | 1.491922e-163 |

Both prespecified contrasts pass Holm adjustment (adjusted p approximately 2.993e-157 and 2.984e-163, respectively). This establishes lower fixed-budget residual compared with these particular frozen paper-inspired adaptations, not superiority over the original published HyperDEQ implementation.

## All cells

Method order: zero, learned2, matched_local, feedback_cross, conv_initializer, hyperdeq_adapted, feedback_hyper, conv_pilot, hyper_pilot.

| NFE | Mean relative residuals | Top-1 (%) |
| --- | --- | --- |
| 8 | .261716,.125272,.110334,.110583,.149067,.151389,.190629,.151864,.148417 | 92.4,93.1,94.3,94.4,94.2,94.4,94.4,93.8,94.8 |
| 10 | .124291,.064273,.056626,.056821,.073001,.086248,.109103,.074584,.087766 | 94.3,94.6,95.3,95.2,94.7,95.0,94.8,94.8,95.1 |
| 14 | .032075,.018137,.016091,.016099,.020144,.030063,.035749,.020549,.034321 | 95.0,95.0,95.0,95.0,94.8,94.7,94.7,94.8,94.7 |
| 20 | .005481,.003457,.003146,.003153,.003786,.011151,.013455,.003839,.015238 | 94.8,94.8,94.8,94.8,94.9,94.9,94.9,94.9,94.9 |

Cross vs stronger controller residual reductions at 8,10,14,20: 26.9543,34.1190,46.4482,71.7266%; bootstrap CIs [25.7368,28.1107], [32.4040,35.7942], [43.4632,49.2998], [67.8444,75.0962]; paired wins 920,938,973,999. Cross vs pilot 25.4920,35.2585,53.0923,79.3092%; cross vs learned2 11.7259,11.5952,11.2368,8.8016%. At 10, cross vs matched_local reduction -0.34418%, CI [-0.55749,-0.12809], 458 wins, Wilcoxon p=.0013773 (secondary, unadjusted). Local is slightly better; no evidence of cross-scale superiority. Combining feedback with the learned controller trained on convolutional starts worsens residual in all four cells; does not establish failure of joint training.

At 10, cross top-1 95.2% vs strong 95.0%, 7 gains/5 losses, exact McNemar p=.7744; vs conv 94.7%, 6 gains/1 loss, p=.125. At 8 cross 94.4% vs zero 92.4%, 33 gains/13 losses, p=.004534, and learned2 93.1%, 16 gains/3 losses, p=.004425 (secondary unadjusted); no accuracy superiority over HyperDEQ. At 20, relative tolerance 1e-3 successes: cross 54/1000, matched 51, learned2 33, conv 29, strong 1, pilot 0, zero 2. No cell below 20 reaches tolerance on any image.

Batch-deduplicated mean latency at 10: cross 125.368 ms, strong 116.130 ms, conv 115.076 ms, learned2 117.899 ms, matched 113.144 ms, zero 120.446 ms. Paired batch bootstrap for cross vs strong time reduction -7.9545%, CI [-24.1816,7.2148]; vs conv -8.9432%, CI [-24.9790,3.0935]. Single-pass times are secondary and noisy. No demonstrated runtime superiority over stronger controls. Offline stronger fit cost 340,992 sample-map calls, 1163.675 s, pilot 102,912 and 411.378 s. Do not equate map calls with FLOPs or wall time, or ignore fitting overhead for residual-feedback coefficients.

## Decision

Close the resource-limited HyperDEQ adaptation phase. Primary residual contrasts independently confirmed, but the original method's fidelity and novelty relative to learned solvers remain to be addressed explicitly in manuscript. No further tuning on this test cohort. Cross-scale-specific claim fails. Prioritize direct weight-initialization comparison requested by R2.5 and a distinct IGNN architecture experiment, plus corrected theory and manuscript restructuring. Raw CSV/weights not committed.
