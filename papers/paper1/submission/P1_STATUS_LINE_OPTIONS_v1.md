# P1 Status Line Options v1

## Purpose

Record the manuscript-status line options for `P1_v2` without changing the manuscript source automatically.

## Evidence Established

- The active source line in `papers/paper1/p1_v2/P1_v2_main.tex` is:
  - `Manuscript status: final human review completed; bibliography hardened; submission-freeze candidate maintained; not yet for external submission pending final editorial submission assembly.`
- `docs/research/P1_V2_SUBMISSION_READINESS_CHECKLIST.md` now supports point1 human-review completion plus point2 bibliography hardening.
- `python papers/common/tools/preflight_submission_bundle.py p1` now passes while final editorial submission assembly remains out of scope.

## Working Hypothesis

- The active source line should reflect point1 closure, point2 bibliography hardening, and the remaining later editorial blocker at the same time.

## Design Decision

- Use a source line that states point1 closure explicitly.
- Keep final editorial submission assembly visible as the remaining blocker without implying external submission readiness.

## Speculation

- A later prompt may need a stronger line after human metadata closure, but that wording is conditional and not yet active.

## Recommended Options

### Option A — Active Now

- `status`: `recommended_keep`
- `text`: `Manuscript status: final human review completed; bibliography hardened; submission-freeze candidate maintained; not yet for external submission pending final editorial submission assembly.`
- `use_when`: point1 and point2 are closed but final editorial submission assembly remains open

### Option B — Conditional Future Option, Not Active

- `status`: `do_not_use_yet`
- `text`: `P1_v2 human-reviewed submission package; companion software archive/public-release facts remain unresolved`
- `use_when`: only after final editorial submission assembly is also closed

## Lines To Avoid Now

- `ready for external submission`
- `final submitted manuscript`
- `public release ready`
- `DOI-backed companion`
- `validated software`
- `clinical readiness`

## Current Recommendation

Keep the active point1+point2 source line unchanged.
