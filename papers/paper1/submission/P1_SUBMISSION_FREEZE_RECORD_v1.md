# P1 Submission Freeze Record v1

## Purpose

Freeze the current `P1` submission posture as evidenced by the repo on `2026-03-30`.

## Freeze Status

- `paper_id`: `P1`
- `manuscript_id`: `P1_v2`
- `journal_target`: `Vision Research`
- `submission_freeze_status`: `candidate_frozen`
- `freeze_scope`: `point1_human_review_and_submission_freeze`
- `human_review_completed`: `true`
- `external_submission_ready`: `false`
- `reason_external_submission_not_ready`: `bibliography hardening and final editorial submission assembly remain outside point1 closeout`

## Evidence Established

- Active manuscript source:
  - `papers/paper1/p1_v2/P1_v2_main.tex`
- Current source status line:
  - `final human review completed; submission-freeze candidate created; not yet for external submission pending bibliography hardening and final editorial submission assembly`
- Compiled manuscript PDF exists:
  - `papers/paper1/p1_v2/P1_v2_main.pdf`
- ArXiv-style source bundle exists:
  - `release/p1_v2_arxiv/source_bundle/P1_v2_main.tex`
- Submission bundle can be assembled locally:
  - `python papers/common/tools/build_submission_bundle.py p1`
- Point1 submission preflight now passes:
  - `python papers/common/tools/preflight_submission_bundle.py p1`
  - exit code: `0`
- Public archive/release posture remains unresolved:
  - `archive_readiness_status_v1.json = metadata_ready_not_archivable`
  - `public_release_candidate_status_v1.json = release_candidate_blocked`

## Working Hypothesis

- The scientific manuscript is stable enough that the next move should be a human editorial/metadata closure pass rather than a new manuscript rewrite.
- Once the listed editorial blockers are closed, the existing manuscript source can likely be promoted without reopening the scientific core.

## Design Decision

- Freeze the manuscript as a `candidate_frozen` package after completion of point1 human review.
- Do not promote the package to `external_submission_ready` until bibliography hardening and final editorial submission assembly are completed.
- Keep software archive/public-release facts explicitly separate from manuscript readiness.

## Speculation

- A journal may still accept a manuscript submission before public software archive closure, but the current repo does not freeze that decision yet because the editorial package itself still has open blockers.

## Freeze Includes

- live manuscript source and status line
- manuscript-facing submission packet
- machine-readable manuscript submission status contract
- point1 closeout plan
- explicit preservation of out-of-scope later editorial blockers

## Out-of-Scope Blockers

- bibliography hardening
- final editorial submission assembly
- final exported figure files
- final exported table files
- final portal-ready upload asset set
- final submission-facing declaration values
- archive/public-release completion

## Open But Separate Public-Release Facts

- explicit software license not frozen in repo
- canonical public repository URL not frozen in repo
- DOI not assigned
- manual archive route not frozen
- archive completion not closed
- public software release candidate remains blocked

These facts must remain unresolved in manuscript language unless they are separately closed.

## Proposed Freeze VCS Targets

- `proposed_commit_message`: `P1: final human review packet and submission freeze candidate`
- `proposed_tag_name`: `p1-submission-freeze-candidate-v1`

## Recommended Current Reading

Point1 is closed: `P1` is now a `candidate_frozen` submission-freeze packet, while external submission remains blocked by later editorial assembly and bibliography hardening.
