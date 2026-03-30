# P1 v2 Submission Readiness Checklist

## Purpose

This checklist records repo-local readiness of `P1_v2` after the point1 final human review closeout, point2 bibliography hardening, point3 proof-status editorial freeze, and point4 repo-facing language cleanup.

It does not claim journal acceptance readiness, archive closure, or public software release.

## Status Legend

- `READY`
- `READY_WITH_HUMAN_REVIEW`
- `OUT_OF_SCOPE_FOR_THIS_PASS`

## Manuscript Core

| item | status | note |
|---|---|---|
| front matter aligned with current repo claim boundary | `READY` | title, abstract, contribution, and intro keep non-clinical / non-causal framing |
| deterministic three-state backbone preserved | `READY` | no scientific drift from canonical state-space text |
| provenance-aware observation wording aligned with runtime/policy | `READY` | same-device vs mixed-device and ortho-k washout semantics remain explicit |
| inferential boundary and abstention wording aligned with repo | `READY` | feasible set, profile classes, support semantics, and abstention remain visible |
| multimodal section remains bounded | `READY` | translators remain `research_only`, `non_causal`, summarized/raw-light only |
| discussion and limitations preserve blocked claims | `READY` | no clinical decision support, no validation, no public archive closure claims |
| main-text repo-facing language editorially cleaned | `READY` | scientific narrative no longer depends on JSON names, repository paths, or test inventories; audit detail is bounded to appendix/ancillary surfaces |

## Appendices And Back Matter

| item | status | note |
|---|---|---|
| proof appendix integrated | `READY` | `app:proofs` present and referenced |
| proof status editorial decision frozen | `READY` | Proposition 1/2/4 remain `proved`, Proposition 3/5 remain `proof sketch`, and Proposition 6 remains `operational conjecture` across manuscript and extended surfaces |
| artifact availability appendix integrated | `READY` | `app:artifacts` present and referenced |
| artifact availability appendix remains short and legible | `READY` | Appendix B now keeps bounded audit labels without duplicating repository-path inventories |
| compact claim-artifact crosswalk integrated | `READY` | `app:crosswalk` present and referenced |
| compact crosswalk no longer reads as repo inventory | `READY` | Appendix C now summarizes audit routes without raw test-file or path lists |
| references section bibliographically hardened | `READY` | live source now uses inline citations plus a formal external reference list with verified metadata only |
| figure/table numbering coherent in current source | `READY` | tables render sequentially in compiled manuscript; no unresolved appendix references |

## Availability / Release Boundary

| item | status | note |
|---|---|---|
| availability wording matches archive readiness | `READY` | `metadata_ready_not_archivable` preserved |
| availability wording matches public RC posture | `READY` | `release_candidate_blocked` preserved |
| clinical decision support remains blocked | `READY` | no care-facing or deployment wording introduced |
| multimodal translator remains non-validated | `READY` | no proof-of-value or clinical utility wording introduced |
| archive/public release facts remain unresolved | `READY` | no DOI, no canonical public repo URL, no explicit license invented |

## Compile / Packaging

| item | status | note |
|---|---|---|
| local two-pass LaTeX compile succeeds | `READY` | `pdflatex -interaction=nonstopmode -halt-on-error P1_v2_main.tex` |
| final PDF exists | `READY` | `papers/paper1/p1_v2/P1_v2_main.pdf` |
| final log has no `LaTeX Warning` entries | `READY` | checked after final two-pass compile |
| arXiv source package exists | `READY` | `release/p1_v2_arxiv/` generated in prior prompt |
| ancillary references remain resolvable | `READY` | manuscript-facing repo paths are mirrored under `source_bundle/anc/` |

## Point1 Closeout Status

| item | status | note |
|---|---|---|
| final human review of manuscript surface completed | `READY` | point1 closeout now freezes the live manuscript source as human-reviewed for the current repo scope |
| submission-freeze candidate created | `READY` | the packet closes point1 without claiming external submission readiness |
| bibliography hardening | `READY` | live manuscript bibliography now includes only explicitly cited external sources with verified metadata |
| proof-status editorial decision | `READY` | point3 closes with explicit proposition-by-proposition statuses and no theorem inflation |
| repo-facing language editorial cleanup | `READY` | point4 closes with paper-facing main text, bounded audit appendices, and explicit ancillary delegation |
| final editorial submission assembly | `OUT_OF_SCOPE_FOR_THIS_PASS` | portal-facing asset assembly remains a later step |
| archive/DOI/public software facts | `OUT_OF_SCOPE_FOR_THIS_PASS` | still blocked by external facts outside the manuscript-editing scope |

## Decision

`P1_v2` has completed point1 final human review, point2 bibliography hardening, point3 proof-status editorial freeze, and point4 repo-facing language cleanup, while final editorial submission assembly still remains outside this pass.
