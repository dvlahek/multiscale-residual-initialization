# Batched geometric initializer

The PyTorch implementation operates on independent residual maps. The residual callback receives states with shape [batch, directions, dimension] and must preserve shape, device and dtype. During inference, model parameters and inputs must remain fixed; batch-dependent normalization and stochastic layers must not couple probe evaluations.

For each scale, evaluate paired probes, compute the factorized ridge correction, clip its Euclidean norm to a prescribed radius, and evaluate the proposed state. Accept only if the true residual norm decreases beyond a relative tolerance of eight machine epsilons. This is a residual safeguard, not a root convergence or task accuracy guarantee.

For L scales and k directions per scale, initialization costs exactly 1 + L(2k+1) residual states per sample in 1+2L batched calls, excluding downstream solving. QR, SVD, probe generation, synchronization and all other operations must also be included in end-to-end timing. The current implementation is inference-only and uses full probe batches, without chunking.

## Validation

Five CPU tests passed with PyTorch 2.10.0+cpu; five CUDA counterparts were skipped because no CUDA device was available in the test environment. CUDA execution and performance remain to be verified on the target hardware.

Run the suite using the installed CUDA build of PyTorch:

    python -m pytest -q

No tuning or comparative solver experiment has yet been performed.
