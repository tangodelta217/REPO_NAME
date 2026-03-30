# P1 Software Companion Statement v1

## Purpose

Freeze one manuscript-ready `Paper 1` statement for:

- software companion;
- availability;
- reproducibility posture;
- non-claims.

This surface is editorial only.
It does not invent:

- DOI
- canonical public repository URL
- archive completion
- validated software status

## Evidence Established

- The governed software name is `Myopia Digital Twin`.
- The current public software version frozen in repo metadata is `0.1.0`.
- `CITATION.cff` and `codemeta.json` are synchronized.
- `archive_readiness_status_v1.json` currently reads `metadata_ready_not_archivable`.
- `public_release_candidate_status_v1.json` currently reads `release_candidate_blocked`.
- The repo root now contains an explicit `MIT` software license in `LICENSE`.
- The release scope remains `internal_research_v1_non_clinical`.
- `COU_CLINICAL_DECISION_SUPPORT` remains `blocked`.
- The multimodal translator gate is open only as `authorized_research_only`, with research-only and non-causal boundaries.

## Design Decision

- The canonical `P1_v2` wording should point to governed companion artifacts, not to an invented public archive route.
- The statement should say what accompanies the paper and what can already be cited, while keeping unresolved archive facts unresolved.
- The recommended manuscript block below is the preferred source for `P1_v2`.
- The current availability route for submission is a pre-submission holding statement, not a selected public-access route.

## Companion Artifacts Covered By The Statement

The statement refers to these repo-governed surfaces:

- `CITATION.cff`
- `codemeta.json`
- `docs/research/P1_ARTIFACT_PACK_v1.md`
- `release/p1_ancillary_pack/`
- `docs/implementation/CREDIBILITY_EVIDENCE_PACK_v1.md`
- `data/contracts/release_posture_status_v1.json`
- `data/contracts/archive_readiness_status_v1.json`
- `data/priors/frozen_population_v1_lineage.json`
- `data/priors/frozen_runtime_terms_v1_lineage.json`
- `docs/clinical/SITE_DEVICE_QUALIFICATION_v1.md`
- `docs/clinical/CANONICAL_PILOT_FREEZE_POLICY_v1.md`
- `docs/research/MULTIMODAL_TRANSLATOR_EVALUATION_PROTOCOL_v1.md`

## Recommended Manuscript Block

Copy-ready text for `P1_v2`:

> **Software companion, availability, and reproducibility.** This manuscript is accompanied by a governed research-software companion for *Myopia Digital Twin* (`version 0.1.0`). The companion materials include the software metadata surfaces (`CITATION.cff` and `codemeta.json`), the `P1 ancillary pack`, the credibility evidence pack, the current release-posture and context-of-use contracts, the frozen-prior lineage manifests, and the pilot/site/device and multimodal governance documents that bound interpretation. These materials are intended to make the scientific specification, reproducibility posture, and non-claim boundary auditable.
>
> This foundational manuscript does not report a new empirical dataset. Research materials associated with the manuscript are maintained as a governed companion surface in a version-controlled repository. The companion artifacts may already be cited as governed manuscript-supporting materials, and the software license is now explicitly frozen as MIT, but the repo does not yet freeze a canonical public repository URL or a DOI. The current archive-readiness status is `metadata_ready_not_archivable`, and the public software release-candidate status remains `release_candidate_blocked`. The final public URL, release tag, and access route will be supplied at submission after final author confirmation and are therefore not claimed in this manuscript.
>
> In this version, reproducibility means reproducible companion artifacts, synchronized metadata, machine-readable contracts, frozen prior lineage, governed schemas, and executable tests; it does not imply archive completion, validated software, clinical readiness, or universal transportability. The repo remains `internal_research_v1_non_clinical`. Clinical decision support remains blocked. Any multimodal translator surface referenced by this manuscript remains research-only and non-causal, and is bounded to restriction/canonicality hints rather than parameter inference, therapeutic ranking, or clinical recommendation.

## Recommended Pre-Submission Availability Block

Use this short form in submission disclosures when the exact access route is still pending:

> **Code and materials availability.** This foundational manuscript does not report a new empirical dataset. Research materials associated with the manuscript are maintained as a governed companion surface for *Myopia Digital Twin* (`version 0.1.0`) in a version-controlled repository. The software license is explicitly frozen as MIT, but the final public repository URL, release tag, and access route will be supplied at submission after final author confirmation; accordingly, this statement does not claim a DOI-backed archive, a frozen canonical public repository URL, or a completed public software release.

## Reading Notes For Editors

- Correct reading:
  - the paper can point to governed companion artifacts now;
  - the software title and version can be cited now through `CITATION.cff` and `codemeta.json`;
  - the companion surfaces are reproducible and auditable;
  - the exact public access route is not yet selected.
- Incorrect reading:
  - the software already has a DOI-backed public archive record;
  - the repo already has a fixed public repository URL;
  - the software is validated for clinical decision support;
  - the multimodal translator is validated or causal.

## Manuscript Language To Keep

- `governed research-software companion`
- `companion artifacts`
- `version-controlled repository`
- `final author confirmation at submission`
- `research-only`
- `non-causal`
- `internal_research_v1_non_clinical`
- `clinical decision support remains blocked`

## Manuscript Language To Avoid

- `validated software`
- `publicly archived software release`
- `DOI-backed companion`
- `clinically validated decision support`
- `validated multimodal translator`
