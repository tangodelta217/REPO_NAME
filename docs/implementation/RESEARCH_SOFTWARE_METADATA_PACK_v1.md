# Research Software Metadata Pack v1

## Purpose

Provide one bounded metadata pack for research-software citation, discovery, and future archival preparation without changing the scientific core.

This pack does not invent:

- DOI
- repository URL
- archive identifier
- affiliation or ORCID not already present in the repo

## Evidence Established

- The canonical software name in repo prose is `Myopia Digital Twin`.
- The packaged software version is `0.1.0` in `pyproject.toml`.
- The repo root now contains an explicit `MIT` software license in `LICENSE`.
- The repo boundary remains `internal_research_v1_non_clinical`.
- The repo is explicitly research-only and not clinical decision support.
- Two human authors are already verifiable in the repo-local `Paper 1` preprint materials:
  - Carolina Picotti
  - Mariano Millañanco

## Design Decision

- The metadata pack for this repo version is:
  - `CITATION.cff`
  - `codemeta.json`
  - `LICENSE`
  - this document
- `src/myopia_twin.__version__` is normalized to `0.1.0` so runtime-imported package metadata does not drift from `pyproject.toml`.
- The pack is allowed to keep unresolved archive fields as explicit placeholders when the repo itself does not freeze them yet.

## Canonical Metadata Frozen Here

### Software identity

- canonical name: `Myopia Digital Twin`
- package/distribution name: `myopia-digital-twin`
- current version: `0.1.0`
- software class: research software / deterministic scientific modeling repo

### Short description

The software is a research-only deterministic digital twin for pediatric myopia progression with provenance-aware observation, set-valued inference, synthetic benchmarking, and governed release artifacts.

### Verified authors encoded

Verified in:

- `preprints/arxiv_p1/P1_ARXIV_MAIN.md`
- `preprints/arxiv_p1/P1_ARXIV_SUBMISSION_NOTES.md`

Encoded authors:

1. Carolina Picotti
2. Mariano Millañanco

No additional contributors are frozen in this pack because the repo does not currently expose a verified contributor registry with non-author roles.

### Keywords and domain tags

- pediatric myopia
- digital twin
- axial length
- state-space model
- set-valued inference
- counterfactual analysis
- provenance-aware observation
- research software

### Project and paper context

The software metadata points back to:

- `README.md` for software scope and operational entrypoints
- `docs/implementation/CREDIBILITY_EVIDENCE_PACK_v1.md` for allowed / partial / blocked contexts of use
- `docs/implementation/RELEASE_POSTURE_REBASELINE_v2.md` for current release posture
- `docs/research/PAPER_2_RELEASE_BUNDLE_SPEC_v1.md` for governed synthetic release bundles
- `preprints/arxiv_p1/P1_ARXIV_MAIN.md` for the current repo-local preprint reference

### Relationship to bundles, schemas, and docs

This metadata pack describes software that governs:

- canonical runtime and observation surfaces under `src/myopia_twin/`
- frozen priors and provenance under `data/priors/`
- schemas under `data/schemas/`
- release posture and credibility contracts under `data/contracts/`
- Paper 2 governed bundles under `src/myopia_twin/paper2/`

## Explicit Absences

### License

An explicit top-level `MIT` software license file is present in the repo root.

Correct reading:

- `CITATION.cff` and `codemeta.json` should encode the explicit `MIT` license
- do not infer reuse rights from repository visibility or manuscript plans

### Repository URL

The repo contains repeated human-input placeholders stating that final repository/archive route remains unresolved.

So this pack uses:

- `HUMAN_INPUT_REQUIRED_REPOSITORY_URL`

as an explicit placeholder rather than an invented public URL.

### DOI / archive identifier

No DOI, accession, or archival identifier is frozen in the repo.

So:

- no DOI is encoded
- `.zenodo.json` is intentionally not created in this pass

## DOI-Readiness Gaps Still Open

The following are still needed before archive-ready deposition metadata can be closed honestly:

1. canonical repository URL
2. release tag or externally cited version identifier if it will differ from package version
3. archive route and identifier if the citation path will be archive-backed
4. any additional validated author metadata such as ORCID, if humans want it exposed

## Validation Surface

This pack is checked by:

- `tests/test_research_software_metadata.py`
- `scripts/check_research_metadata.py`

The checks enforce:

- version consistency across `pyproject.toml`, `src/myopia_twin.__version__`, `CITATION.cff`, and `codemeta.json`
- explicit `MIT` license presence in `LICENSE`, `CITATION.cff`, and `codemeta.json`
- explicit placeholder handling for unresolved repository URL
- absence of invented DOI
- presence of core research-boundary wording

## Boundary

This metadata pack does not imply:

- public release already completed
- archive deposition already completed
- DOI already assigned
- clinical validation or deployment readiness
