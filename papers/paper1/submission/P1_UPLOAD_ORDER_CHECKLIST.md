# P1 Upload Order Checklist

## Purpose

Operational checklist for moving the frozen `P1` package into an external portal without confusing that step with archive or public-release completion.

## Evidence Established

- The frozen manuscript asset is `papers/paper1/p1_v2/P1_v2_main.pdf`.
- The target-neutral editorial bundle is `papers/paper1/submission_bundle/`.
- The clean source bundle is `release/p1_v2_arxiv/`.
- The ancillary companion pack is `release/p1_ancillary_pack/`.

## Sequence

### 1. Confirm the frozen package

- [ ] Use `papers/paper1/submission_bundle/` as the target-neutral editorial package.
- [ ] Use `release/p1_v2_arxiv/` only for source-package delivery.
- [ ] Use `release/p1_ancillary_pack/` only if ancillary upload is explicitly allowed or requested.

### 2. Confirm the manuscript asset

- [ ] Main manuscript upload asset is `papers/paper1/p1_v2/P1_v2_main.pdf`.
- [ ] Appendix material remains embedded in the main manuscript asset.
- [ ] The frozen journal-upload figure assets are the four SVG files under `figures/p1_v2/`.
- [ ] Tables remain embedded in the manuscript unless a portal explicitly requires separate handling.

### 3. Confirm human-gated editorial fields

- [ ] Use `papers/paper1/submission/P1_HUMAN_SUBMISSION_DECISION_PACKET_v1.md` as the final human decision form.
- [ ] Corresponding-author signature is finalized.
- [ ] Funding wording is finalized.
- [ ] COI wording is finalized.
- [ ] AI-use route is finalized.
- [ ] Data/code availability route is finalized.
- [ ] Public repository URL disclosure decision is finalized.
- [ ] Release-tag disclosure decision is finalized.
- [ ] Any portal-only metadata field is confirmed manually rather than guessed.

### 4. Confirm portal-side upload choices

- [ ] Decide whether title page metadata is pasted directly or uploaded separately.
- [ ] Decide whether the cover letter is uploaded separately.
- [ ] Decide whether ancillary material is uploaded, linked, or omitted for this venue.
- [ ] Do not upload the arXiv source bundle where the portal expects only a manuscript PDF.

### 5. Final honesty checks

- [ ] Do not claim DOI assignment.
- [ ] Do not claim public archive completion.
- [ ] Do not claim frozen software license if none is frozen.
- [ ] Do not claim a canonical public repository URL if none is frozen.
- [ ] Do not reframe the paper as validation, clinical decision support, or causal treatment evidence.

## Stop Conditions

Stop and do not mark external submission ready if any of the following still holds:

- the corresponding-author signature is pending
- funding or COI wording is unresolved
- AI-use route is unresolved
- availability route is unresolved
- public repository URL disclosure is unresolved
- release-tag disclosure is unresolved
- the portal requests a field that is not yet human-confirmed
