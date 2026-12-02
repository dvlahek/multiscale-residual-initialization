# External MDEQ reference

## Source and checkpoint

Use the authors' TorchDEQ implementation of MDEQ, pinned to commit `4f6bd5fa66dd991cad74fcc847c88061764cf8db` of https://github.com/locuslab/torchdeq. The MDEQ README provides a [checkpoint directory](https://drive.google.com/drive/folders/1vv9dkxO-wX4e47u8aQjC62wiYhEKSajA?usp=sharing) and reports approximately 95% CIFAR-10 top-1 accuracy. The specific checkpoint filename, architecture match and actual download have not yet been verified.

Do not modify the upstream architecture or weights. Record the checkpoint SHA-256, Git revision, software versions and baseline accuracy before any initializer comparison. Store the upstream checkout and checkpoint outside this repository.

## Windows baseline

From this repository root, clone the external source into a sibling directory:

```powershell
git clone https://github.com/locuslab/torchdeq.git ../torchdeq-reference
git -C ../torchdeq-reference checkout --detach 4f6bd5fa66dd991cad74fcc847c88061764cf8db
python -m pip install torchprofile yacs termcolor tensorboard pyyaml
$env:PYTHONPATH = (Resolve-Path ../torchdeq-reference).Path
Set-Location ../torchdeq-reference/deq-zoo/mdeq/mdeq_cifar
```

Download the official CIFAR-10 large checkpoint and use its actual local path. For the large architecture, the upstream run.sh specifies weight normalization, Broyden, 18 forward iterations, grad 5 and tau 0.7. Override only device count, loader workers and evaluation batch size for a single GPU. Use the small configuration and its original run_small.sh settings if the checkpoint is for the small architecture.

```powershell
python main.py --cfg ./configs/large.yaml --norm_type weight_norm --f_solver broyden --f_max_iter 18 --grad 5 --tau 0.7 --exp_id large_reference --eval --test_model $checkpoint GPUS "(0,)" WORKERS 0 TEST.BATCH_SIZE_PER_GPU 16
```

Set `$checkpoint` to the actual absolute checkpoint path first. The default eval_f_max_iter is zero (no subsequent evaluation sweep). Do not relax strict checkpoint loading to hide architecture or weight mismatches. CIFAR-10 is downloaded by the upstream evaluator with its original normalization. Additional dependency compatibility issues may arise on Python 3.13 and modern PyTorch; preserve the pinned source and record any compatibility patch separately.

## Next gate

Obtain a successful unmodified baseline run before integrating the initializer. This setup is source-verified but has not been executed with the external checkpoint. The eventual comparison must count the actual equilibrium-map calls, not just solver iteration labels, use identical frozen model parameters, include initialization and all solver operations in synchronized timings, and retain accuracy and residual metrics. Use a prespecified development subset before a final independent assessment. Do not select only favorable inputs or checkpoints.
