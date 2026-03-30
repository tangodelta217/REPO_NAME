# P2 Table Inventory

## Scope

Minimum viable table set for Paper 2.

Prefer tables where the release already exposes auditable categorical states, existing summaries, or fixed manuscript boundary language.
For the `BMJ Open Ophthalmology` primary target, final main-text selection must stay within the journal cap of `5 total figures/tables` across figures and tables combined.

| table id | status | working title | source basis | manuscript function | boundary note |
|---|---|---|---|---|---|
| Table 1 | `curation from closed artifacts` | Intended use, intended non-use, and truth hierarchy | `docs/paper2/PAPER2_RELEASE_NOTE_v1.md`, `docs/paper2/PAPER2_CLAIMS_BOUNDARY_v1.md`, `docs/paper2/PAPER2_SCIENTIFIC_SIGNOFF_v1.md` | Fix scope before methods and results. | Keep research-only and non-causal wording explicit. |
| Table 2 | `existing output plus light reformat if needed` | Analysis strata and governance-state semantics | `paper2_acceptance_table.csv`, `docs/paper2/PAPER2_REPORTING_CHECKLIST_v1.md` | Define regime, horizon, track, device, and visible governance states. | Do not imply that all strata are equally supported. |
| Table 3 | `curation from closed artifacts` | Frozen empirical outputs by evidence layer | `analysis_bundle/`, `ranking_bundle/`, `synthetic_recovery_bundle/`, `docs/paper2/PAPER2_EVIDENCE_LEDGER_v1.md` | Separate engineering evidence, observational support, and synthetic evidence. | Do not merge support types into one performance claim. |
| Table 4 | `curation from closed artifacts` | Known boundaries, exclusions, and non-claims | `docs/paper2/PAPER2_CLAIMS_BOUNDARY_v1.md`, `docs/paper2/PAPER2_REPORTING_CHECKLIST_v1.md`, `docs/paper2/PAPER2_RELEASE_NOTE_v1.md` | Keep thresholds, exclusions, and non-causal scope visible. | Non-claims should stay in main text, not in footnotes only. |

## Optional only if journal fit requires it

- Cohort flow and exclusion table if it can be curated directly from frozen cohort manifests and exclusion logs.
- Provenance completeness and replay-eligibility count table if those counts are copied directly from released outputs.
- Reproducibility and provenance appendix table if reproducibility claims are foregrounded in the target journal.
