# P2 Reference Gap Audit

## Scope

Conservative local-only audit of the `Paper 2` reference layer.

This audit:

- uses only metadata already present inside the repo;
- does not invent authors, titles, years, journals, DOIs, URLs, volumes, or pages;
- does not upgrade internal release artifacts into external validation references.

## Reference status table

| ref_id | reference as currently cited or planned for P2 | local status | local evidence source(s) | missing fields or decisions | notes |
|---|---|---|---|---|---|
| `P2-REF-01` | `Collins GS, et al. TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods. BMJ 2024;385:e078378.` | `complete locally` | `papers/paper2/manuscript/P2_MASTER.md`; `docs/paper2/PAPER2_SCIENTIFIC_SIGNOFF_v1.md` | `none required for a conservative journal-style pass` | URL also exists locally if later required by the final human pass. |
| `P2-REF-02` | `Moons KGM, et al. PROBAST+AI: an updated quality, risk of bias, and applicability assessment tool for prediction models using regression or artificial intelligence methods. BMJ 2025;388:e082505.` | `complete locally` | `papers/paper2/manuscript/P2_MASTER.md`; `docs/paper2/PAPER2_SCIENTIFIC_SIGNOFF_v1.md` | `none required for a conservative journal-style pass` | URL also exists locally if later required by the final human pass. |
| `P2-REF-03` | `docs/paper2/PAPER2_RELEASE_NOTE_v1.md` | `complete locally` | `papers/paper2/manuscript/P2_MASTER.md`; `docs/paper2/PAPER2_RELEASE_NOTE_v1.md` | `human decision on final citation form: bibliography entry, appendix artifact citation, or in-text internal artifact reference` | This is a closed internal release document, not an external methodological source. |
| `P2-REF-04` | `docs/paper2/PAPER2_CLAIMS_BOUNDARY_v1.md` | `complete locally` | `papers/paper2/manuscript/P2_MASTER.md`; `docs/paper2/PAPER2_CLAIMS_BOUNDARY_v1.md` | `human decision on final citation form` | Sensitive because it carries non-causal and non-clinical boundaries. |
| `P2-REF-05` | `docs/paper2/PAPER2_EVIDENCE_LEDGER_v1.md` | `complete locally` | `papers/paper2/manuscript/P2_MASTER.md`; `docs/paper2/PAPER2_EVIDENCE_LEDGER_v1.md` | `human decision on final citation form` | Sensitive because it governs what counts as supported versus unsupported evidence. |
| `P2-REF-06` | `docs/paper2/PAPER2_REPORTING_CHECKLIST_v1.md` | `complete locally` | `papers/paper2/manuscript/P2_MASTER.md`; `docs/paper2/PAPER2_REPORTING_CHECKLIST_v1.md` | `human decision on final citation form` | Sensitive because it frames applicability, blocked states, and reporting discipline. |
| `P2-REF-07` | `docs/paper2/PAPER2_SCIENTIFIC_SIGNOFF_v1.md` | `complete locally` | `papers/paper2/manuscript/P2_MASTER.md`; `docs/paper2/PAPER2_SCIENTIFIC_SIGNOFF_v1.md` | `human decision on final citation form` | Internal sign-off lens only; not an external certificate. |
| `P2-REF-08` | `paper2_acceptance_lineage_manifest.json` lineage-manifest family | `partially complete locally` | `docs/paper2/PAPER2_SCIENTIFIC_SIGNOFF_v1.md`; `docs/implementation/PAPER2_ACCEPTANCE_SNAPSHOT_PIPELINE_v1.md`; `docs/paper2/PAPER2_EVIDENCE_LEDGER_v1.md` | `actual frozen artifact path or archival location`; `human decision on whether cited directly or described generically in auditability text` | The artifact name is locally documented, but a final citation-ready instance is not carried in the `papers/` layer. |
| `P2-REF-09` | `artifact_bundle_provenance.json` provenance-sidecar family | `partially complete locally` | `docs/paper2/PAPER2_REPORTING_CHECKLIST_v1.md`; `docs/implementation/PAPER2_ACCEPTANCE_SNAPSHOT_PIPELINE_v1.md`; `docs/paper2/PAPER2_EVIDENCE_LEDGER_v1.md` | `bundle-specific instance choice`; `actual frozen artifact path or archival location`; `human decision on citation form` | Sensitive because provenance sidecars support auditability, not external validity or causal claims. |
| `P2-REF-10` | `ranking bundle` artifact family | `partially complete locally` | `papers/paper2/manuscript/P2_MASTER.md`; `docs/implementation/PAPER2_RANKING_EVIDENCE_PIPELINE_v1.md`; `src/myopia_twin/paper2/schemas/bundles/ranking_bundle_contract.schema.json` | `which concrete member artifacts are cited`; `actual frozen artifact path(s)`; `human decision on bibliography-versus-artifact-reference treatment` | The family is locally well defined, but not yet shaped as a single formal reference. |
| `P2-REF-11` | `synthetic recovery bundle` artifact family | `partially complete locally` | `papers/paper2/manuscript/P2_MASTER.md`; `docs/implementation/PAPER2_RELEASE_PACKAGE_v1.md`; `src/myopia_twin/paper2/schemas/bundles/synthetic_recovery_bundle_contract.schema.json` | `which concrete member artifacts are cited`; `actual frozen artifact path(s)`; `human decision on citation form` | Sensitive because synthetic evidence must remain distinct from observational support and from clinical validation. |

## Non-bibliography review notes

- `papers/paper2/manuscript/P2_ABSTRACT.md` contains no explicit bibliography entries.
- `papers/paper2/manuscript/P2_COVER_LETTER.md` contains no explicit bibliography entries.
- `P2_MASTER.md` currently mixes true external references and internal release-document anchors inside the `References` section; that distinction is now made explicit rather than hidden.

## Local-only conclusion

- `P2-REF-01` and `P2-REF-02` can be carried in a cleaner local form without invention.
- `P2-REF-03` through `P2-REF-07` are fully identifiable local internal documents, but still need a human decision on final journal-facing citation form.
- `P2-REF-08` through `P2-REF-11` remain artifact-family citations rather than final bibliographic items and therefore still require a human shaping pass.
