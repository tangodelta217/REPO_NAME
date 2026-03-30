# P1 Availability Statement Variants

## Purpose

Provide copy-ready `Paper 1` wording variants for:

- current submission freeze before human route confirmation;
- arXiv preprint;
- journal submission without public DOI yet;
- companion release note.

These variants stay inside the current governed repo posture.
They do not invent:

- DOI
- public repository URL
- software license
- public archive completion

## Fixed Facts Across All Variants

Use these facts consistently:

- software name: `Myopia Digital Twin`
- current version: `0.1.0`
- archive-readiness status: `metadata_ready_not_archivable`
- public release-candidate status: `release_candidate_blocked`
- release scope: `internal_research_v1_non_clinical`
- `clinical decision support` remains `blocked`
- multimodal translators remain `research-only` and `non-causal`

## Current Frozen Variant For The Submission Freeze

Use this now, before the authors confirm the final public URL, release tag, and access route:

> **Code and materials availability.** This foundational manuscript does not report a new empirical dataset. Research materials associated with the manuscript are maintained as a governed companion surface for *Myopia Digital Twin* (`version 0.1.0`) in a version-controlled repository. The software license is explicitly frozen as MIT, but the final public repository URL, release tag, and access route will be supplied at submission after final author confirmation; accordingly, this statement does not claim a DOI-backed archive, a frozen canonical public repository URL, or a completed public software release. Clinical decision support remains blocked, and any multimodal translator surface remains research-only and non-causal.

## Recommended Variant For arXiv Preprint

Use when the manuscript ships with ancillary or companion files but no DOI-backed public software release:

> **Software companion and availability.** This preprint is accompanied by a governed research-software companion for *Myopia Digital Twin* (`version 0.1.0`). The companion materials include the software metadata surfaces (`CITATION.cff` and `codemeta.json`), the `Paper 1` ancillary pack, the credibility evidence pack, the release-posture and context-of-use contracts, the frozen-prior lineage manifests, and the pilot/site/device and multimodal governance surfaces that bound interpretation. This manuscript does not report a new empirical dataset. The companion materials may be cited as manuscript-supporting research artifacts, and the software license is explicitly frozen as MIT, but the repo does not yet freeze a canonical public repository URL or a DOI. The current archive-readiness status is `metadata_ready_not_archivable`. The repo remains `internal_research_v1_non_clinical`; clinical decision support remains blocked; and any multimodal translator surface remains research-only and non-causal.

## Recommended Variant For Journal Submission Without Public DOI Yet

Use when the submission needs a concise availability paragraph before a final archive route exists:

> **Code and materials availability.** This foundational manuscript does not report a new empirical dataset. Research materials associated with the manuscript are maintained as a governed companion surface for *Myopia Digital Twin* (`version 0.1.0`), including synchronized software metadata, the `Paper 1` ancillary pack, credibility and release-posture artifacts, frozen-prior lineage manifests, and the policy documents that constrain pilot, site/device, and multimodal interpretation. These materials are reproducible and citable within the manuscript package, and the software license is explicitly frozen as MIT, but the repo does not yet freeze a canonical public repository URL or a DOI; accordingly, the current archive-readiness status is `metadata_ready_not_archivable`, and the public software release-candidate status remains `release_candidate_blocked`. The repo remains `internal_research_v1_non_clinical`; clinical decision support remains blocked; and multimodal translator surfaces remain research-only and non-causal.

## Recommended Variant For Companion Release Note

Use when describing the manuscript companion pack itself rather than the main manuscript text:

> **Companion release note.** This companion pack accompanies `Paper 1` as a governed research-only artifact surface for *Myopia Digital Twin* (`version 0.1.0`). It includes software metadata (`CITATION.cff`, `codemeta.json`), the `Paper 1` ancillary pack, credibility and release-posture materials, frozen-prior lineage manifests, and the policy surfaces that bound pilot, site/device, and multimodal interpretation. The pack is reproducible and citable as companion material, and the software license is explicitly frozen as MIT, but it is not a DOI-backed software archive release because the repo does not yet freeze a canonical public repository URL or a DOI. The current public software release-candidate status remains `release_candidate_blocked`. Clinical decision support remains blocked, and any multimodal translator surface remains research-only and non-causal.

## Short Editorial Notes

- Prefer the arXiv variant when the manuscript package itself carries the companion files.
- Prefer the current frozen variant when exact public-link and release-tag fields still require final author confirmation.
- Prefer the journal variant after a human has confirmed the final route but before any DOI-backed public archive exists.
- Prefer the companion release-note variant for release manifests, cover letters, or package summaries.

## Do Not Say

- `validated software`
- `public repository at [invented URL]`
- `licensed under [invented license]`
- `software DOI [invented DOI]`
- `clinical decision support`
- `validated multimodal translator`
