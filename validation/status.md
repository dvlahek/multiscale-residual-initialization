# Validation status

## Historical source

- The final archived implementation is preserved without modification.
- Aggregation of the archived external-validation summaries reproduces the principal reported means. The Hard cohort contains dimension 128 only.
- The eight-pair significance results for success match the four-dataset subset excluding Breast Cancer. The reason for that exclusion is unresolved.
- The available DEQ summaries do not fully reproduce the reported table.
- Full historical experiment reruns and provenance checks are pending. The other source and data files remain in the local archive.

## Continuation and residual geometry

- Version 1.1 changes the scale and iteration arguments of the continuation loop only.
- Eight local tests passed with Python, NumPy 2.3.5, SciPy 1.17.0 and pytest 9.0.2.
- The historical source, corrected implementation, geometry module and tests were checked against their Git blob identifiers.
- The factorized regularized correction solves the sampled linear model; it does not certify the full Jacobian or global convergence.

## Next experimental stage

Compare the original and corrected schedules, residual-only initialization, conditional random restart, single-scale geometry and multiscale geometry under matched total budgets. Record all residual calls, Jacobian operations, decompositions, solver attempts and wall-clock time. No empirical superiority claim is established at this stage.
