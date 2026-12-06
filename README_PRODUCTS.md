# ogbn-products replication

This experimental branch adds a second graph without changing the existing
arxiv RFI implementation. It automatically downloads official OGB products data
and trains the required frozen implicit graph classifier. No TorchDEQ clone or
pretrained checkpoint is required. See [locked protocol](validation/ignn_products_protocol.md).

## Local Windows test (existing GPU Python)

From the repository root:

```powershell
python -m pip install -r requirements-products.txt
python -m pytest -q tests/test_ignn_products.py tests/test_ignn_rfi.py
python -m experiments.ignn_products --mode smoke --device cuda --out outputs/products_smoke_gpu
```

If no CUDA build is installed, use --device cpu for the last command. No real
dataset is downloaded by these tests. The smoke run trains a small synthetic
graph and records 48 evaluation rows. Use a fresh output directory for each run.

## DGX Spark

Use an existing working CUDA PyTorch environment or NVIDIA's Spark-supported
PyTorch container (e.g. nvcr.io/nvidia/pytorch:26.03-py3). The requirements do
not force an upgrade of a working PyTorch installation. Docker example from the
repository root (Linux):

```bash
docker run --rm -it --gpus all --ipc=host -v "$PWD:/workspace/mrbi" -w /workspace/mrbi nvcr.io/nvidia/pytorch:26.03-py3 bash
python -m pip install -r requirements-products.txt
python -m pytest -q tests/test_ignn_products.py tests/test_ignn_rfi.py
python -m experiments.ignn_products --mode smoke --device cuda --out outputs/products_spark_smoke
```

Run full-graph feasibility first. The official OGB dataset downloads automatically
to the dedicated cache. The trust flag enables OGB's legacy pickle loader and
must only be used with trusted official data. Do not use an untrusted cache.

```bash
python -u -m experiments.ignn_products --mode preflight --device cuda --trust-ogb-cache --out outputs/products_preflight
```

If the preflight succeeds and memory/runtime are feasible, run the three
locked full configurations sequentially:

```bash
bash scripts/run_products_full.sh
```

Each seed is a full 20-epoch model training followed by the frozen evaluation.
The timing of the full graph on Spark is not yet measured. Use the preflight
training.csv and eval.csv to estimate runtime rather than assuming it fits one
night. The three seeds require separate output directories and reuse the official
data cache. The runner stops at the first failure without deleting logs. Existing
complete outputs are not overwritten. A failed/interrupted output must be
preserved and moved to another directory before retrying the same seed. No
automated GPU tests or full data runs have been performed by the authoring
environment. The real data are subject to OGB/Amazon dataset terms.

Send the config.json, training.csv, calibration.csv, eval.csv files, and failure
details (if any) from all seed folders. Keep trained_model.pt and coefficients.pt
locally for exact replay. Dataset cache and checkpoints are not committed.
