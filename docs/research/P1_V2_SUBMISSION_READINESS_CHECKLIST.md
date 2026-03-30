# P1 v2 Submission Readiness Checklist

## Purpose

This checklist records repo-local readiness of `P1_v2` after points 1 through 7.

It does not claim journal acceptance readiness, archive closure, or public software release.

## Status Legend

- `READY`
- `READY_WITH_HUMAN_REVIEW`
- `OUT_OF_SCOPE_FOR_THIS_PASS`

## Manuscript Core

| item | status | note |
|---|---|---|
| deterministic three-state backbone preserved | `READY` | no scientific drift from canonical state-space text |
| provenance-aware observation wording aligned with runtime/policy | `READY` | same-device vs mixed-device and ortho-k washout semantics remain explicit |
| inferential boundary and abstention wording aligned with repo | `READY` | feasible set, support semantics, and abstention remain visible |
| discussion and limitations preserve blocked claims | `READY` | no clinical decision support, no validation, no public archive closure claims |
| main-text repo-facing language editorially cleaned | `READY` | scientific readability no longer depends on internal path or contract naming |

## Figure / Table Surface

| item | status | note |
|---|---|---|
| figure set visually consistent | `READY` | `4` SVG journal-upload figures regenerated from one visual system |
| table set editorially separated by role | `READY` | truth hierarchy, falsifiers, and availability posture are now explicitly distinct |
| captions tightened | `READY` | captions are concise, publication-facing, and non-promotional |
| naming and inventories frozen | `READY` | upload names, inventories, and visual docs now agree on the active asset set |

## Compile / Packaging

| item | status | note |
|---|---|---|
| local two-pass LaTeX compile succeeds | `READY` | `pdflatex -interaction=nonstopmode -halt-on-error P1_v2_main.tex` |
| final PDF exists | `READY` | `papers/paper1/p1_v2/P1_v2_main.pdf` |
| no broken figure references in manuscript | `READY` | live manuscript compiles without unresolved figure references |
| arXiv source package exists and is clean | `READY` | `release/p1_v2_arxiv/` remains clean |
| ancillary pack selection is frozen and manifest-driven | `READY` | `release/p1_ancillary_pack/` remains frozen |
| target-neutral submission bundle is synchronized | `READY` | bundle now carries the frozen journal-upload figures and updated visual audit surfaces |

## Availability / Companion Wording

| item | status | note |
|---|---|---|
| manuscript availability wording synchronized | `READY` | main text and appendix now use one pre-submission holding wording family |
| disclosures and draft availability wording synchronized | `READY` | disclosures and draft now agree on the same frozen holding statement |
| human submission decision packet present | `READY` | final signoff/disclosure/availability decisions are now isolated in one human packet |
| external public-release facts remain unclaimed | `READY` | DOI, license, canonical public URL, and archive route still remain explicitly unresolved |

## Point Closeout Status

| item | status | note |
|---|---|---|
| point1 final human review closeout | `READY` | preserved |
| point2 bibliography hardening | `READY` | preserved |
| point3 proof-status editorial decision | `READY` | preserved |
| point4 repo-facing language cleanup | `READY` | preserved |
| point5 final submission-package assembly | `READY` | preserved |
| point6 publication-ready visuals | `READY` | figure/table visual freeze, captions, naming, and inventories are now closed |
| point7 availability and companion wording freeze | `READY` | one consistent wording family now governs manuscript, disclosures, and portal handoff surfaces |
| external submission portal completion | `OUT_OF_SCOPE_FOR_THIS_PASS` | final human declaration fields and portal-entry confirmation remain outside this pass |

## Decision

`P1_v2` has completed points 1 through 7 inside the repo. `external_submission_ready` still remains false because the remaining blockers are human-gated submission actions rather than scientific, packaging, visual, or availability-wording work.
