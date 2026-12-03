# Multiscale Residual Initialization

Solver-aware initialization for nonlinear equilibrium models.

## Repository layout

- `original/code02/`: historical source snapshot.
- `mrbi/v1_1.py`: continuation-schedule correction to the original implementation.
- `mrbi/geometry.py`: antithetic residual statistics and factorized regularized correction.
- `theory/`: mathematical formulation and limitations.
- `tests/`: deterministic numerical and regression tests.

## Installation

Python 3.11 or newer is recommended. Create a virtual environment and install the dependencies:

```sh
python -m pip install -r requirements.txt
python -m pytest -q
```

The current tests verify the original source digest, continuation schedule, Gaussian integration-by-parts identities, a conditioning counterexample and agreement between dense and factorized local corrections.

## Experimental status

The geometric correction is a research prototype, not a validated replacement for the original detector. Historical experiment provenance and end-to-end computational comparisons remain open. See [residual geometry](theory/residual_geometry.md) for the formulation and [validation status](validation/status.md) for the experimental record.

## Temporary TPAMI revision handoff

For every article-related work session, begin with [MASTER_CHECKPOINT](working/MASTER_CHECKPOINT.md) and [WORK_LOG](working/WORK_LOG.md), then inspect the relevant validation evidence. Update the checkpoint and append a log entry after each substantive work unit; commit to main without Actions. These temporary records are intended for removal from the final publication release. They do not contain the manuscript or reviewer correspondence. The older experimental-status paragraph above describes the initial prototype; consult the checkpoint for current results.
