# P2 Claim To Source Map

## Purpose

Track the ceiling for Paper 2 manuscript claims against the frozen release package.

Status labels used here:

- `supported`: safe to retain with release-backed wording.
- `soften`: conceptually acceptable, but wording must stay cautious because support is partial or hypothesis-level.
- `insufficient support`: do not state as a manuscript claim.

| claim id | claim summary | claim type | primary support | boundary / caveat source | wording ceiling | status | action note |
|---|---|---|---|---|---|---|---|
| P2-MAP-01 | Paper 2 is a deterministic, auditable, release-backed empirical package. | `established evidence` | `docs/paper2/PAPER2_SCIENTIFIC_SIGNOFF_v1.md`, `docs/paper2/PAPER2_EVIDENCE_LEDGER_v1.md` | `docs/paper2/PAPER2_CLAIMS_BOUNDARY_v1.md` | `release-backed`, `auditable`, `research-only empirical package` | `supported` | keep |
| P2-MAP-02 | Governance states remain explicit rather than collapsed. | `established evidence` | `paper2_acceptance_snapshot.json`, `paper2_acceptance_table.csv`, `docs/paper2/PAPER2_EVIDENCE_LEDGER_v1.md` | `docs/paper2/PAPER2_REPORTING_CHECKLIST_v1.md` | `blocked`, `empty`, `not-run`, and `insufficient-evidence` remained visible | `supported` | keep |
| P2-MAP-03 | Thresholds remain blocked or unapproved pending governance. | `established evidence` | `paper2_threshold_note.md`, `docs/paper2/PAPER2_RELEASE_NOTE_v1.md` | `docs/paper2/PAPER2_CLAIMS_BOUNDARY_v1.md` | `blocked`, `unapproved pending governance` | `supported` | keep |
| P2-MAP-04 | AL remains the primary structural endpoint and SE remains a required secondary output in Paper 2 reporting. | `established evidence` | `spec/MATH_MODEL_v1.md`, `docs/adr/ADR-0001-primary-endpoint-axial-length.md`, `docs/paper2/PAPER2_SCIENTIFIC_SIGNOFF_v1.md` | `docs/paper2/PAPER2_REPORTING_CHECKLIST_v1.md` | `AL primary`, `SE secondary` | `supported` | keep |
| P2-MAP-05 | Treatment provenance gates replay eligibility and interpretability. | `design decision` | `docs/implementation/PAPER2_RANKING_EVIDENCE_PIPELINE_v1.md`, `treatment_provenance_manifest.json` | `docs/paper2/PAPER2_EVIDENCE_LEDGER_v1.md` | `provenance-aware replay eligibility` | `supported` | keep |
| P2-MAP-06 | Observed-treatment replay is a model-conditioned consistency audit under observational support. | `design decision` | `docs/implementation/PAPER2_RANKING_EVIDENCE_PIPELINE_v1.md`, `docs/paper2/PAPER2_CLAIMS_BOUNDARY_v1.md` | `docs/paper2/PAPER2_EVIDENCE_LEDGER_v1.md` | `model-conditioned replay`, `consistency audit`, `observational support` | `supported` | keep |
| P2-MAP-07 | Ranking stability is a model-conditioned evidence layer in replay-eligible windows. | `observational support` | `ranking_stability_table.csv`, `ranking_block_reasons.csv`, `paper2_ranking_report.md` | `docs/paper2/PAPER2_CLAIMS_BOUNDARY_v1.md` | `model-conditioned ranking stability output` | `supported` | keep |
| P2-MAP-08 | Forecast summaries and low-confidence outputs can be reported by frozen strata. | `observational support` | `analysis_bundle/al_forecast_metrics.csv`, `analysis_bundle/se_forecast_metrics.csv`, `analysis_bundle/low_confidence_summary.csv` | `docs/paper2/PAPER2_REPORTING_CHECKLIST_v1.md` | `frozen research summaries`, `low-confidence burden remained visible` | `supported` | keep |
| P2-MAP-09 | Synthetic recovery provides pilot-informed synthetic evidence under a design envelope. | `synthetic evidence` | `synthetic_recovery_bundle/parameter_recovery_error.csv`, `synthetic_recovery_bundle/synthetic_recovery_results.csv`, `paper2_recovery_report.md` | `docs/paper2/PAPER2_EVIDENCE_LEDGER_v1.md` | `pilot-informed synthetic replay`, `synthetic design envelope` | `supported` | keep |
| P2-MAP-10 | The frozen release package supports an internally coherent empirical manuscript freeze. | `working hypothesis` | `docs/paper2/PAPER2_SCIENTIFIC_SIGNOFF_v1.md`, `docs/paper2/PAPER2_REPORTING_CHECKLIST_v1.md` | `docs/paper2/PAPER2_EVIDENCE_LEDGER_v1.md` | `supports a conservative internal manuscript freeze` | `soften` | keep only as bounded framing, not as broad validation |
| P2-MAP-11 | Observed-treatment replay provides scientifically interpretable anchoring in a subset of windows. | `working hypothesis` | `docs/paper2/PAPER2_SCIENTIFIC_SIGNOFF_v1.md`, `paper2_ranking_report.md` | `ranking_block_reasons.csv`, `docs/paper2/PAPER2_CLAIMS_BOUNDARY_v1.md` | `may support`, `remains interpretable enough to remain visible` | `soften` | keep with caveats about provenance and confounding |
| P2-MAP-12 | Paper 2 is clinically validated for care. | `not permitted` | `none in frozen package` | `docs/paper2/PAPER2_CLAIMS_BOUNDARY_v1.md`, `docs/paper2/PAPER2_EVIDENCE_LEDGER_v1.md` | `must not be claimed` | `insufficient support` | remove |
| P2-MAP-13 | Observed-treatment replay estimates causal treatment effects. | `not permitted` | `none in frozen package` | `docs/implementation/PAPER2_RANKING_EVIDENCE_PIPELINE_v1.md`, `docs/paper2/PAPER2_CLAIMS_BOUNDARY_v1.md` | `must not be claimed` | `insufficient support` | remove |
| P2-MAP-14 | Ranking stability identifies the best treatment or absolute efficacy. | `not permitted` | `none in frozen package` | `docs/paper2/PAPER2_CLAIMS_BOUNDARY_v1.md`, `docs/paper2/PAPER2_EVIDENCE_LEDGER_v1.md` | `must not be claimed` | `insufficient support` | remove |
| P2-MAP-15 | The release establishes external transportability, clinical readiness, or routine-care generalization. | `not permitted` | `none in frozen package` | `docs/paper2/PAPER2_RELEASE_NOTE_v1.md`, `docs/paper2/PAPER2_CLAIMS_BOUNDARY_v1.md` | `must not be claimed` | `insufficient support` | remove |
| P2-MAP-16 | Thresholds are effectively approved because the package is frozen. | `not permitted` | `none in frozen package` | `paper2_threshold_note.md`, `docs/paper2/PAPER2_RELEASE_NOTE_v1.md` | `must not be claimed` | `insufficient support` | remove |

## Use rule

- If a sentence maps to `supported`, retain release-backed wording.
- If a sentence maps to `soften`, keep it as bounded interpretation or working hypothesis only.
- If a sentence maps to `insufficient support`, it does not belong in the manuscript.
- Do not use TRIPOD+AI or PROBAST+AI to upgrade unsupported claims.
