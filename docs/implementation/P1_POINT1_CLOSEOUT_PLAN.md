# P1 Point 1 Closeout Plan

## Purpose

Close `P1` point 1 as a repo-traceable submission-freeze pass without overstating external-submission readiness.

## Current Status

- `point1_status`: `closed`
- `human_review_completed`: `true`
- `submission_freeze_status`: `candidate_frozen`
- `external_submission_ready`: `false`

## File Tree

```text
papers/paper1/
  p1_v2/
    P1_v2_main.tex
    P1_v2_main.pdf
    sections/
  submission/
    P1_FINAL_HUMAN_REVIEW_CHECKLIST_v1.md
    P1_MANUSCRIPT_CHANGELOG_vfinal.md
    P1_SUBMISSION_FREEZE_RECORD_v1.md
    P1_STATUS_LINE_OPTIONS_v1.md
    P1_PORTAL_UPLOAD_MAP.md
    P1_UPLOAD_ORDER_CHECKLIST.md
    P1_DISCLOSURES.md
  submission_bundle/
    MANIFEST.md
docs/research/
  P1_V2_SUBMISSION_READINESS_CHECKLIST.md
  P1_V2_FINAL_CHANGELOG.md
  P1_SOFTWARE_COMPANION_STATEMENT_v1.md
docs/implementation/
  CREDIBILITY_EVIDENCE_PACK_v1.md
  P1_POINT1_CLOSEOUT_PLAN.md
data/contracts/
  p1_claim_crosswalk_v1.json
  archive_readiness_status_v1.json
  public_release_candidate_status_v1.json
  p1_manuscript_submission_status_v1.json
release/
  p1_v2_arxiv/
```

## Evidence Established

- `P1_v2` already has a conservative manuscript-status line in source.
- `P1_v2_main.pdf` exists locally.
- `release/p1_v2_arxiv/` exists locally.
- `docs/research/P1_V2_SUBMISSION_READINESS_CHECKLIST.md` already freezes the state as `ready for final human review`.
- `python papers/common/tools/preflight_submission_bundle.py p1` still fails because editorial blockers remain open.
- `archive_readiness_status_v1.json` and `public_release_candidate_status_v1.json` remain blocked/unresolved and must stay unclaimed as closed facts.

## Working Hypothesis

- The shortest honest path to external submission is now editorial closure, not more manuscript rewriting.

## Design Decision

- Freeze the current state as `submission_freeze_candidate`.
- Separate `manuscript ready for final human review` from `external submission ready`.
- Treat software archive/public-release closure as a separate surface from manuscript submission closure.

## Speculation

- The eventual journal submission may proceed with unresolved public software archive facts if the availability wording stays honest, but that decision is human and venue specific.

## Closed In Point1

- live manuscript status line synchronized to point1 closeout
- final human review recorded as completed
- submission-freeze packet normalized and coherent
- machine-readable status contract normalized and coherent
- point1-vs-point2 boundary documented explicitly
- point1 submission preflight passing

## Remaining Blockers For Point2 Plus

- `bibliography_hardening_pending`
- `final_editorial_submission_assembly_pending`

## Conditions To Run Git Freeze

1. Point1 remains closed in the live manuscript source and packet.
2. `python papers/common/tools/preflight_submission_bundle.py p1` returns `0`.
3. `data/contracts/p1_manuscript_submission_status_v1.json` remains synchronized with the live manuscript status line.
4. `git rev-parse --show-toplevel` succeeds in the current working directory.
5. No contradictory point1-facing document still says `pending final human review`.

## Criterion To Move From `candidate_frozen` To `external_submission_ready`

Move to `external_submission_ready` only if all conditions below hold at the same time:

1. `python papers/common/tools/preflight_submission_bundle.py p1` exits with code `0`.
2. Bibliography hardening is complete.
3. Final editorial submission assembly is complete.
4. The final availability/code route is explicit and honest about any still-unresolved public archive facts.
5. Repo-visible final figure and table assets exist for the actual selected submission set.
6. The supplementary route is explicit as `yes` or `no`.
7. The portal-ready upload asset set exists and is frozen as the intended submission package.
8. `data/contracts/p1_manuscript_submission_status_v1.json` is updated in the same pass to `status = external_submission_ready` and `external_submission_ready = true`.

## Important Boundary

Passing the criterion above does not, by itself, imply:

- DOI assignment
- software-license freeze
- canonical public repository URL freeze
- archive completion
- validated software
- clinical readiness

Those remain separate facts and must stay separated from manuscript submission status.
