# P1 Status Line Options v1

## Purpose

Record the manuscript-status line options for `P1_v2` after point5 package freeze.

## Evidence Established

- The active source line in `papers/paper1/p1_v2/P1_v2_main.tex` is:
  - `Manuscript status: final human review completed; bibliography hardened; proof-status and repo-facing-language decisions frozen; submission package, arXiv source bundle, and ancillary selection frozen; not yet for external submission pending final human declaration and portal-entry confirmation.`
- Point5 closes the package assembly itself while preserving unresolved human declaration and portal-entry blockers.

## Working Hypothesis

- The status line should now communicate that the package is frozen while still stopping short of `external_submission_ready`.

## Design Decision

- Keep the active line aligned with point5 closure.
- Reserve any stronger line for a later human-input integration prompt only.

## Recommended Options

### Option A — Active Now

- `status`: `recommended_keep`
- `text`: `Manuscript status: final human review completed; bibliography hardened; proof-status and repo-facing-language decisions frozen; submission package, arXiv source bundle, and ancillary selection frozen; not yet for external submission pending final human declaration and portal-entry confirmation.`
- `use_when`: point5 package freeze is closed but final human declaration values and portal-entry confirmation remain open

### Option B — Conditional Future Option, Not Active

- `status`: `do_not_use_yet`
- `text`: `Manuscript status: external submission package finalized and human declarations confirmed; public archive and software release facts remain unresolved.`
- `use_when`: only after the human-input closure prompt resolves all remaining submission-side metadata

## Lines To Avoid Now

- `ready for external submission`
- `final submitted manuscript`
- `public release ready`
- `DOI-backed companion`
- `validated software`
- `clinical readiness`
