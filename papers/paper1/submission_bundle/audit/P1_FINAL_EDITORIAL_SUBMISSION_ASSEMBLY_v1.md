# P1 Final Editorial Submission Assembly v1

## Purpose

Freeze the final editorial assembly decision for `P1` point 5.

Rule:

`main submission = target-neutral manuscript delivery`
`arXiv package = clean source bundle`
`ancillary = bounded companion pack`

## Evidence Established

- `P1_v2` is the active manuscript source and compiled manuscript surface.
- The arXiv-facing source package is already buildable from `scripts/build_p1_arxiv_package.py`.
- The ancillary companion pack is already buildable from `scripts/build_p1_ancillary_pack.py`.
- The target-neutral editorial bundle can be built reproducibly from `papers/common/tools/build_submission_bundle.py`.
- Archive/DOI/license/public repository URL facts remain unresolved and must stay outside any readiness overclaim.

## Working Hypothesis

- External submission does not require DOI/public-archive/public-software-release completion if the manuscript package itself is honest and the human declaration fields are handled explicitly.
- The cleanest editorial posture is to separate the uploadable manuscript package from the full source and from the ancillary companion pack instead of collapsing everything into one oversized folder.

## Design Decision

### Target-Neutral Submission Assembly

The frozen target-neutral submission bundle is:

- `papers/paper1/submission_bundle/`

Its intended contents are:

- the compiled `P1_v2_main.pdf`
- portal-facing editorial inputs
- package audit and assembly records
- the machine-readable submission-status contract
- the frozen manifests that point to the arXiv bundle and ancillary pack

It intentionally does not embed:

- the full TeX source tree
- the full ancillary contents
- repo-only planning notes
- build artifacts

### arXiv-Facing Source Package

The frozen arXiv-facing package is:

- `release/p1_v2_arxiv/`

Its intended contents are:

- `source_bundle/P1_v2_main.tex`
- the imported section files required to compile
- the mirrored ancillary references required by manuscript `\texttt{}` references
- no `.aux`, `.log`, `.out`, `.pdf`, `.pyc`, `.synctex.gz`, or `__pycache__`

### Ancillary Inclusion Rule

The frozen ancillary companion is:

- `release/p1_ancillary_pack/`

Ancillary is limited to:

- governed companion materials that support auditability, release-boundary honesty, prior lineage, multimodal boundary, and bounded pilot-policy semantics

Ancillary is not allowed to become:

- a duplicate of the full repository
- a container for historical editorial clutter
- a substitute for unresolved external publication facts

### Excluded Junk And Build Artifacts

The final package excludes:

- TeX build byproducts
- backup files
- local caches
- stale copies of older planning docs
- duplicated copies of the full arXiv source tree inside `submission_bundle`
- duplicated copies of the full ancillary contents inside `submission_bundle`

## Exact Outside-The-Package Statement

The following remain outside the frozen submission package by design:

- DOI/public archive completion work
- software-license freeze
- canonical public repository URL freeze
- public software release-candidate packet contents
- historical point-by-point editorial planning notes that are no longer part of the frozen delivery surface
- repo-only figure/table planning docs that do not correspond to active `P1_v2` upload assets

## Package Rationale

- The main submission package should be small, operable, and journal-neutral.
- The arXiv package should be a clean, compilable source tree.
- The ancillary pack should preserve claim-boundary auditability without overwhelming the main manuscript surface.
- `submission-ready package` is allowed to remain distinct from `public-release-ready software`.

## Result

Point 5 closes when these three surfaces are frozen together and remain synchronized:

- `papers/paper1/submission_bundle/`
- `release/p1_v2_arxiv/`
- `release/p1_ancillary_pack/`
