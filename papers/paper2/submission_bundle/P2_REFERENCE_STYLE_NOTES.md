# P2 Reference Style Notes

## Purpose

Minimal guide for the final human reference pass for `Paper 2` under the current `BMJ Open Ophthalmology` target.

This note is conservative by design.
It does not add new references or new metadata.

## What was cleaned locally in this pass

- The `References` section in `papers/paper2/manuscript/P2_MASTER.md` now distinguishes between:
  - external methodological framing sources with locally verified bibliographic metadata; and
  - internal release-backed documents or artifact families that govern the empirical manuscript boundary.
- `TRIPOD+AI` now appears in a locally verified normalized form.
- `PROBAST+AI` now appears in a locally verified normalized form.

## What is already sufficiently clean for a final human style pass

- The two external methodological references:
  - `TRIPOD+AI`
  - `PROBAST+AI`
- The list of internal closed Paper 2 documents that anchor manuscript claims:
  - `PAPER2_RELEASE_NOTE_v1.md`
  - `PAPER2_CLAIMS_BOUNDARY_v1.md`
  - `PAPER2_EVIDENCE_LEDGER_v1.md`
  - `PAPER2_REPORTING_CHECKLIST_v1.md`
  - `PAPER2_SCIENTIFIC_SIGNOFF_v1.md`

## What is not sufficiently clean yet

- The manuscript still refers to internal artifact families rather than finalized artifact-level citations for:
  - lineage manifests
  - provenance sidecars
  - ranking bundle
  - synthetic recovery bundle
- No DOI completion was attempted beyond locally explicit metadata already present in the repo.
- No URL insertion was attempted inside `P2_MASTER.md`.
- No final decision was made on whether internal docs and artifact families should appear as formal bibliography items, appendix artifact citations, or in-text release references.

## Human pass still required

- Decide the final citation shape for internal Paper 2 documents in the journal submission package.
- Decide whether artifact families remain named generically in prose or are replaced by specific frozen artifact references.
- If specific frozen artifact references are used, supply only the exact frozen artifact paths or archival identifiers already approved for the submission package.
- Apply the final BMJ-style reference formatting after those citation-shape decisions are made.

## Sensitive reference classes for claim control

- `TRIPOD+AI`
  - Sensitive because it can be overread as a compliance badge or as validation support.
  - Safe use: reporting lens and overclaim-control framing only.

- `PROBAST+AI`
  - Sensitive because it can be overread as formal proof of applicability or quality.
  - Safe use: limited applicability and overclaim-control framing only.

- Internal release docs and artifact families
  - Sensitive because they support `research-only`, `model-conditioned`, non-causal manuscript claims.
  - Unsafe use: presenting them as if they established external validity, comparative effectiveness, or clinical readiness.

- Ranking and replay artifacts
  - Sensitive because careless labeling could drift into causal or therapeutic-superiority framing.
  - Safe use: release-backed, bounded, model-conditioned evidence only.

## Journal-style caution notes

- Do not let bibliography cleanup strengthen the manuscript into causal, comparative-effectiveness, or clinical-readiness language.
- Do not convert internal release artifacts into quasi-external validation references.
- Keep blocked-state, governance, and non-claim boundaries visible even if the final reference style becomes more compact.
- Keep the reference pass subordinate to `papers/common/REFERENCE_POLICY.md`.
