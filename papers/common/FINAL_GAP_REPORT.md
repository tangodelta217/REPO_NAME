# Final Gap Report

## Scope

This report summarizes the current repo-local technical-editorial state of `Paper 1` and `Paper 2`.
It is not an external submission-readiness declaration.
It distinguishes what is `READY`, what still `NEEDS_HUMAN_INPUT`, and what remains a `MISSING_ASSET`.

## Repo-Local Validation Performed

- synchronized package docs and source maps
- created repo-local statement stubs for data availability and PPI
- extended the common AI disclosure with current stub language
- checked main-text references to figures, tables, and the `P1` technical supplement
- scanned placeholders of type `TBD`, `TODO`, `Pending`, and `XXX`
- checked submission filename consistency under `papers/paper1/submission` and `papers/paper2/submission`
- ran overclaim grep on `validated`, `causal`, `superiority`, `best treatment`, `operational safety`, and `safe`
- ran local editorial preflight for `p1` and `p2`

## Word Counts

Method used:

- `P1` main text counted from `## 1. Introduction` to `## References`
- `P2` main text counted from `## Introduction` to `## References`
- abstract counts taken from the submission-ready abstract blocks

| paper | main text words | abstract words |
|---|---|---|
| `P1` | `3455` | `182` |
| `P2` | `2218` | `244` |

These counts are now reflected in the manuscript title pages.

## Internal Reference Audit

### Result

- `P1`: `READY`
  - active references to `Fig. 1-4`, `Tables 1-4`, and the `Technical Supplement` are now present in `papers/paper1/manuscript/P1_MASTER.md`
- `P2`: `READY`
  - active references to `Figure 2-5` and `Table 4` are now present in `papers/paper2/manuscript/P2_MASTER.md`

### Remaining caveat

- these are manuscript-level references only; exported assets still do not exist

## Placeholder Audit

Top placeholder-heavy files after this pass:

| hits | file | interpretation |
|---|---|---|
| `53` | `papers/common/SUBMISSION_MASTER_CHECKLIST.md` | mostly intentional checklist `TBD` states for unresolved human or asset blockers |
| `42` | `papers/common/AUTHORSHIP_AND_CREDIT.md` | expected human-metadata template |
| `22` | `papers/paper2/manuscript/P2_TITLE_PAGE.md` | mostly authorship/declaration fields awaiting human input |
| `15` | `papers/paper2/submission/P2_DISCLOSURES.md` | human declaration fields still open |
| `13` | `papers/paper1/manuscript/P1_TITLE_PAGE.md` | mostly authorship/declaration fields awaiting human input |

Interpretation:

- the remaining placeholders are concentrated in human-metadata docs, disclosures, title pages, response-to-reviewers seeds, and checklist templates
- no new `TBD`/`TODO` placeholders were introduced in the new statement stubs; those now use explicit `HUMAN_INPUT_REQUIRED` markers instead

## Submission Filename Consistency

### Result

- `READY`

### Notes

- top-level submission filenames under `papers/paper1/submission` consistently use the `P1_` prefix
- top-level submission filenames under `papers/paper2/submission` consistently use the `P2_` prefix
- no cross-paper prefix drift was found in those top-level submission directories

## Missing Assets

### Paper 1

- `main uploadable manuscript file`
- `Fig 1`
- `Fig 2`
- `Fig 3`
- `Fig 4`
- `Table 1`
- `Table 2`
- `Table 3`
- `Table 4`

### Paper 2

- `main uploadable manuscript file`
- `Figure 2`
- `Figure 3`
- `Figure 4`
- `Figure 5`
- `Table 4`

## Human Blockers

### Cross-paper

- final author list
- affiliations
- corresponding author details
- funding wording
- COI wording
- acknowledgements
- CRediT roles
- prior dissemination / preprint status
- final data-availability route
- final code-availability route
- final AI use yes/no confirmation
- final AI disclosure placement
- final PPI yes/no wording
- final journal-style reference pass

### Paper 1 specific

- confirm whether the technical supplement is uploaded externally or kept local only
- confirm whether highlights are required by the target workflow

### Paper 2 specific

- final BMJ article-type label
- final ethics / IRB / waiver / consent wording
- final governance wording
- confirm whether any supplementary upload route will be used

## Overclaim Grep Audit

### Interpretation rule

Most grep hits for `causal`, `superiority`, and related terms are negative boundary statements rather than overclaims.
They should remain visible.
Only the residual phrases below still deserve editorial caution.

### Residual watch phrases

| file | phrase | interpretation |
|---|---|---|
| `papers/paper2/manuscript/P2_MASTER.md` | `operationally safe reporting` | acceptable only if it continues to mean reporting restraint rather than patient-safety evidence |
| `papers/paper2/manuscript/P2_ABSTRACT.md` | `operationally safe reporting` | acceptable only if read as reporting discipline |
| `papers/paper2/manuscript/P2_MASTER.md` | `best treatment` | appears only in a negated caution line and should remain clearly negated |
| `papers/paper1/manuscript/P1_MASTER.md` | `causal`, `superiority` | appear as explicit non-claims, not as overclaims |
| `papers/paper1/manuscript/P1_ABSTRACT.md` | `causal`, `therapeutic ranking`, `clinically ready` | appear as explicit boundary language, not as positive claims |

## Editorial Preflight

Local command run:

- `python papers/common/tools/preflight_submission_bundle.py all`

Result:

- `P1`: `FAIL`
- `P2`: `FAIL`

Why:

- unresolved human metadata in title pages and disclosures
- missing exported figure/table assets
- unresolved availability wording
- unresolved AI yes/no route
- unresolved supplementary decision

The preflight failures are expected at this stage and reflect real packaging blockers, not code bugs.

## Final Checklist

| paper | package block | status | note |
|---|---|---|---|
| `P1` | main manuscript source | `READY` | manuscript, abstract, internal figure/table references, and supplement citation are present |
| `P1` | highlights file | `READY` | repo-local highlights now exist |
| `P1` | claim/source map | `READY` | synchronized to the current mathematical manuscript framing |
| `P1` | title-page counts | `READY` | abstract and main-text counts are now filled |
| `P1` | title-page human metadata | `NEEDS_HUMAN_INPUT` | authorship, affiliations, corresponding author, funding, COI |
| `P1` | data-availability stub | `READY` | repo-local stub exists |
| `P1` | final data/code wording | `NEEDS_HUMAN_INPUT` | repository, release tag, and access posture still open |
| `P1` | PPI stub | `READY` | repo-local stub exists |
| `P1` | final PPI wording | `NEEDS_HUMAN_INPUT` | yes/no statement still requires human confirmation |
| `P1` | AI disclosure stub | `READY` | common stub language exists |
| `P1` | final AI disclosure route | `NEEDS_HUMAN_INPUT` | use/no-use and placement still open |
| `P1` | technical supplement local artifact | `READY` | exists and is cited from main text |
| `P1` | technical supplement upload route | `NEEDS_HUMAN_INPUT` | external upload remains a human decision |
| `P1` | figure exports | `MISSING_ASSET` | `Fig 1-4` not exported |
| `P1` | table exports | `MISSING_ASSET` | `Table 1-4` not exported |
| `P2` | main manuscript source | `READY` | manuscript, abstract, and internal figure/table references are present |
| `P2` | research checklist | `READY` | repo-local checklist now exists |
| `P2` | evidence ledger | `READY` | synchronized to the current IMRAD/reporting framing |
| `P2` | title-page counts | `READY` | abstract and main-text counts are now filled |
| `P2` | title-page human metadata | `NEEDS_HUMAN_INPUT` | authorship, affiliations, corresponding author, funding, COI |
| `P2` | ethics/governance stub | `READY` | draft wording exists locally |
| `P2` | final ethics/governance wording | `NEEDS_HUMAN_INPUT` | institutionally accurate text is still required |
| `P2` | data-availability stub | `READY` | repo-local stub exists |
| `P2` | final data/code wording | `NEEDS_HUMAN_INPUT` | repository/archive route and release identifier still open |
| `P2` | PPI stub | `READY` | repo-local stub exists |
| `P2` | final PPI wording | `NEEDS_HUMAN_INPUT` | yes/no statement still requires human confirmation |
| `P2` | AI disclosure stub | `READY` | common stub language exists |
| `P2` | final AI disclosure route | `NEEDS_HUMAN_INPUT` | use/no-use and placement still open |
| `P2` | figure exports | `MISSING_ASSET` | `Figure 2-5` not exported |
| `P2` | table exports | `MISSING_ASSET` | `Table 4` not exported |

## Practical Conclusion

Repo-local packaging is materially cleaner than before this pass.
The remaining blockers are now concentrated in two categories only:

- human declarations and metadata
- missing exported visual assets

That is the correct remaining boundary for Codex CLI at this stage.
