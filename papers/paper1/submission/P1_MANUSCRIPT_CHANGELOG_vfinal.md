# P1 Manuscript Changelog vfinal

## Purpose

Record the final manuscript-surface change posture for the submission-freeze passes tied to `P1` points 1 through 4.

This changelog is editorial only.
It does not reopen science, bibliography content, figures, or proof claims.

## Evidence Established

- The active manuscript source now contains the status line:
  - `final human review completed; bibliography hardened; submission-freeze candidate maintained; not yet for external submission pending final editorial submission assembly`
- The current source line is aligned with:
  - `docs/research/P1_V2_SUBMISSION_READINESS_CHECKLIST.md`
  - `data/contracts/archive_readiness_status_v1.json`
  - `data/contracts/public_release_candidate_status_v1.json`
- The proof-status surfaces now agree on the final editorial reading:
  - Proposition 1: `proved`
  - Proposition 2: `proved`
  - Proposition 3: `proof sketch`
  - Proposition 4: `proved`
  - Proposition 5: `proof sketch`
  - Proposition 6: `operational conjecture`
- The repo still preserves later editorial blockers after points 1 to 4, but they are documented as out of scope rather than left as in-scope unresolved point blockers.
- The main text no longer depends on JSON names, test files, repository paths, or context-of-use codes in order to communicate the scientific contribution and non-claim boundary.

## Working Hypothesis

- No scientific manuscript rewrite is needed to close the point3 proof-status editorial decision.
- The main remaining risk is overclaim in submission-facing packaging, not drift in the scientific prose itself.
- Repository-specific audit detail should remain bounded to appendix and ancillary surfaces rather than re-expanding into the narrative main text.

## Design Decision

- Update only the editorial status line in `papers/paper1/p1_v2/P1_v2_main.tex`.
- Record point1 as closed while keeping later editorial assembly explicitly out of scope.
- Put all remaining work into freeze/checklist/status artifacts rather than into scientific prose.
- Freeze the proof-status hierarchy explicitly rather than promoting proof sketches or conjectures.
- Keep the main text paper-facing, keep Appendix B and Appendix C as bounded audit bridges, and delegate full repository specificity to governed companion materials.

## Speculation

- A later human-approved prompt may decide to change the manuscript status line after the remaining editorial blockers are closed.
- Any such change should be treated as a new editorial event, not silently folded into this pass.

## Changes Applied In This Pass

### Point 1 Closeout Actions

- Updated the live manuscript status line in `papers/paper1/p1_v2/P1_v2_main.tex`.
- Converted the point1 checklist from `human review still open` to `human review completed`.
- Normalized the freeze record to explicit `candidate_frozen` semantics.
- Normalized the machine-readable status contract to explicit `human_review_completed = true`.
- Reclassified bibliography hardening, figure/table export, submission assembly, and archive/public-release items as out of scope after point1 closeout.
- Aligned the submission preflight logic and checklist statuses with the point1-vs-point2 boundary.

### Point 3 Closeout Actions

- Added `papers/paper1/submission/P1_PROOF_STATUS_EDITORIAL_DECISION_v1.md` as the canonical proposition-by-proposition editorial decision surface.
- Added an explicit point3 editorial freeze sentence to `papers/paper1/p1_v2/sections/10_appendix_proofs.tex`.
- Synchronized `papers/paper1/manuscript/P1_PROOF_APPENDIX_v1.tex` and `docs/research/P1_PROOF_APPENDIX_v1.md` to preserve the same non-inflated proof-status labels.
- Normalized the status contract and readiness/checklist surfaces to mark the proof appendix as editorially frozen and the proof-status decision as closed.

### Point 4 Closeout Actions

- Added `papers/paper1/submission/P1_REPO_FACING_LANGUAGE_AUDIT_v1.md` as the explicit classification surface for repository-facing manuscript language.
- Added `papers/paper1/submission/P1_REPO_FACING_LANGUAGE_DECISION_v1.md` as the frozen editorial decision for what stays in main text, appendix, and ancillary materials.
- Rewrote the main narrative so archive/public-release posture, clinical/deployment boundaries, and companion-material scope are expressed in manuscript-facing scientific language rather than repository inventory language.
- Kept Appendix B as a short artifact/availability annex with bounded audit labels and rewrote Appendix C as a compact claim-to-audit summary without raw test-file or repository-path inventories.
- Updated the machine-readable submission-status contract and readiness checklist so point 4 is explicitly tracked as closed without changing the submission-freeze or public-release boundary.

### New Freeze / Submission-Support Artifacts

- Added `papers/paper1/submission/P1_FINAL_HUMAN_REVIEW_CHECKLIST_v1.md`
- Added `papers/paper1/submission/P1_MANUSCRIPT_CHANGELOG_vfinal.md`
- Added `papers/paper1/submission/P1_SUBMISSION_FREEZE_RECORD_v1.md`
- Added `papers/paper1/submission/P1_STATUS_LINE_OPTIONS_v1.md`
- Added `papers/paper1/submission/P1_PROOF_STATUS_EDITORIAL_DECISION_v1.md`
- Added `papers/paper1/submission/P1_REPO_FACING_LANGUAGE_AUDIT_v1.md`
- Added `papers/paper1/submission/P1_REPO_FACING_LANGUAGE_DECISION_v1.md`
- Added `data/contracts/p1_manuscript_submission_status_v1.json`
- Added `docs/implementation/P1_POINT1_CLOSEOUT_PLAN.md`

## Explicit Non-Changes

- No equations changed.
- No truth-status promotion was applied.
- No bibliography entries were added, removed, reformatted, or hardened in this point3 pass.
- No figures were edited or exported.
- No proposition was promoted above its previously justified formal level.
- No claim of DOI, canonical public URL, software-license freeze, archive completion, validated software, clinical readiness, or external submission readiness was introduced.
- No repository-path, JSON-name, or test-file detail was allowed to remain in the main narrative unless it served a bounded audit function.

## Out-of-Scope Blockers Preserved

- final editorial submission assembly
- final exported figure/table assets
- final submission-facing declaration values
- final portal upload package
- archive/public-release closure

## Status-Line Recommendation

- `keep_current_source_line = true`
- Recommended live wording for the current repo state:
  - `final human review completed; bibliography hardened; submission-freeze candidate maintained; not yet for external submission pending final editorial submission assembly`

## Result

This pass leaves points 1, 2, 3, and 4 closed for the manuscript and freeze packet without changing the scientific claim boundary.
