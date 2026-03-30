# P1 Artifact Pack v1

## Purpose

This document freezes one reproducible companion-artifact pack for Paper 1 so the repo can ship an arXiv-ready ancillary bundle instead of a "no ancillary files" posture.

The machine-readable companion is:

- `data/contracts/p1_artifact_index_v1.json`

The builder is:

- `scripts/build_p1_ancillary_pack.py`

This pack is:

- research-only
- non-clinical
- non-causal
- companion-material only

It does not invent:

- DOI
- software license
- canonical public repository URL
- clinical readiness
- validated multimodal claims

## Evidence Established

- The repo already has a frozen Paper 1 backbone under `docs/research/PAPER_1_THEORY.md` and `docs/paper1/`.
- Release posture, context-of-use, credibility, prior lineage, pilot/site policy, and multimodal gate surfaces are already machine-readable.
- Paper 2 bundle governance and RO-Crate profile are already frozen as research-artifact packaging surfaces.
- Software metadata is already synchronized, but still explicitly unresolved for DOI/license/repository URL.

## Working Hypothesis

- A Paper 1 companion pack should include the claim/boundary/governance surfaces that let a reader audit the manuscript framing without forcing them to reconstruct repo posture manually.
- A bounded companion pack should include policy and governance surfaces that constrain claims, even if the manuscript itself is theoretical.

## Design Decision

- The canonical companion pack is a copied ancillary bundle built from `data/contracts/p1_artifact_index_v1.json`.
- Included artifacts are copied verbatim into `release/p1_ancillary_pack/contents/` by default.
- Excluded artifacts are recorded explicitly in the index with reasons.
- The pack includes governance and policy references from Paper 2 only where they constrain public claims or packaging discipline. It does not include full Paper 2 output bundles.
- The pack keeps the bounded pilot-policy surfaces that matter for measurement and freeze semantics, while operational site-opening packets remain repo-only.
- The absence of `docs/research/P1_*` files beyond `PAPER_1_THEORY.md` is explicit; the operative Paper 1 freeze surfaces live under `docs/paper1/` and `preprints/arxiv_p1/`.

## What Enters The Pack

At minimum, the pack includes or copies:

- Paper 1 manuscript backbone and claim boundary surfaces
- software metadata pack
- credibility evidence pack
- release posture and context-of-use registry
- prior lineage manifests
- Paper 2 bundle contract and RO-Crate profile
- pilot/site/device policies relevant to measurement and boundary semantics
- multimodal gate v2 and multimodal translator evaluation protocol
- release-check scripts that support reproducibility of repo posture

Concretely, the bounded pilot-policy inclusion is:

- `SITE_DEVICE_QUALIFICATION`
- `CANONICAL_PILOT_FREEZE_POLICY`

## What Stays Out

The index excludes, with explicit reasons:

- the main manuscript source itself when it is a primary submission asset rather than ancillary
- historical Paper 1 internal audits and freeze-gap notes that are no longer needed as companion reader material
- public software release-candidate packet artifacts, because those belong to software-release packaging rather than Paper 1 companion scope
- operational pilot starter/opening packets that do not add manuscript-facing claim-boundary value once the retained pilot-policy surfaces are present
- legacy rc1 manifests
- full Paper 2 result bundles or benchmark outputs, because Paper 1 only needs the governance/packaging contract surface

## Boundary

This pack does not imply:

- DOI or archive completion
- open-source licensing already settled
- clinical validation
- clinical decision support
- validated multimodal sidecar use
- that Paper 2 artifacts are evidence for Paper 1 scientific claims
