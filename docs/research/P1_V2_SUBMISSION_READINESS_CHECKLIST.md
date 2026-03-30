# P1 v2 Submission Readiness Checklist

## Purpose

This checklist records repo-local readiness of `P1_v2` after:

- point1 final human review closeout
- point2 bibliography hardening
- point3 proof-status editorial freeze
- point4 repo-facing language cleanup
- point5 final submission-package assembly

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
| main-text repo-facing language editorially cleaned | `READY` | scientific narrative no longer depends on JSON names, repository paths, or test inventories |

## Appendices And Back Matter

| item | status | note |
|---|---|---|
| proof appendix integrated | `READY` | `app:proofs` present and referenced |
| proof status editorial decision frozen | `READY` | Proposition 1/2/4 `proved`, Proposition 3/5 `proof sketch`, Proposition 6 `operational conjecture` |
| artifact availability appendix integrated | `READY` | `app:artifacts` present and referenced |
| artifact availability appendix remains short and legible | `READY` | bounded audit labels only |
| compact claim-artifact crosswalk integrated | `READY` | `app:crosswalk` present and referenced |
| compact crosswalk no longer reads as repo inventory | `READY` | full specificity delegated to ancillary |
| references section bibliographically hardened | `READY` | live source now uses verified external references only |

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
| arXiv source package exists and is clean | `READY` | `release/p1_v2_arxiv/` rebuilt without forbidden build artifacts |
| ancillary pack selection is frozen and manifest-driven | `READY` | `release/p1_ancillary_pack/` rebuilt from `data/contracts/p1_artifact_index_v1.json` |
| target-neutral submission bundle is frozen | `READY` | `papers/paper1/submission_bundle/` now contains the curated package rather than historical planning clutter |
| upload map and naming plan are operable | `READY` | current package no longer depends on stale `P1_MASTER.md` or planned figure exports |

## Point Closeout Status

| item | status | note |
|---|---|---|
| final human review of manuscript surface completed | `READY` | point1 closeout remains preserved |
| submission-freeze candidate created | `READY` | manuscript package remains frozen without claiming external submission readiness |
| bibliography hardening | `READY` | live manuscript bibliography is frozen |
| proof-status editorial decision | `READY` | point3 remains closed |
| repo-facing language editorial cleanup | `READY` | point4 remains closed |
| final editorial submission assembly | `READY` | point5 now freezes the target-neutral submission bundle, arXiv source bundle, and ancillary selection |
| external submission portal completion | `OUT_OF_SCOPE_FOR_THIS_PASS` | final human declaration fields and portal-entry confirmation still remain outside this pass |
| archive/DOI/public software facts | `OUT_OF_SCOPE_FOR_THIS_PASS` | still blocked by external facts outside the manuscript-packaging scope |

## Decision

`P1_v2` has completed points 1 through 5 inside the repo. The manuscript package, arXiv source bundle, and ancillary selection are now frozen. `external_submission_ready` still remains false because the package still requires final human declaration values, final corresponding-author signoff, and portal-entry confirmation.
