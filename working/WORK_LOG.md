# Temporary TPAMI working log

Append entries in chronological order. Each entry: date, relevant source HEAD/commits, work performed, evidence, decision, next action, limitations. The [master checkpoint](MASTER_CHECKPOINT.md) is the authoritative current handoff; validation documents retain detailed numerical evidence. Do not include private correspondence, manuscript text, credentials or raw weights. This log is for continuity across chats, not a publication artifact.

## 2026-12-03 — Initial consolidated handoff

- Source HEAD: `484d15aa70060a9677c0ad8e2ea19cbc42c15a09`. This entry consolidates the preceding revision work rather than pretending that every prior conversation was logged contemporaneously.
- Original MRBI archived; continuation defect and Hadamard/conditioning mismatch identified; v1.1 and corrected geometry separated from historical source. Matched-budget and full-cost tests expose original overhead.
- Frozen trained DEQ/MDEQ evaluations, learned RFI, matched spatial controls, time-to-target, HyperDEQ paper-inspired comparison and weight-initialization sensitivity completed; details indexed in master checkpoint.
- Multiple geometry-integration variants tested: isotropic/ aligned secant regularization, online refinement, corruptions and limited calibration, path secants, actual residual observation augmentation. All negative findings preserved; none establishes multiscale-specific practical benefit. Clean noninferiority is supported.
- Latest MRBI-RF commit `a411b18` implementation, `484d15a` results. Primary 8-image aligned multi failed; exploratory isotropic augmentation helps nominal RFI modestly but single-scale and matched-local controls are stronger.
- Independent consultation brief and verbatim reviews prepared separately for Claude, with original manuscript supplied by owner. No Claude answer available yet. No further geometry search authorized at this point.
- Owner requests persistent checkpoint updates after every article-relevant conversation/work unit, so a new TPAML chat can resume using GitHub. Added this handoff system and README pointer. No automation/Actions or deletion performed.
- Next: read Claude recommendation once provided; assess novelty and rigorous integration; then graph-domain/response/manuscript work. Source and validation files, not chat recollection, govern exact numbers.
