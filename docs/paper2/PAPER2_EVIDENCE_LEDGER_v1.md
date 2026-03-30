# Paper 2 Evidence Ledger v1

## Scope

This ledger maps Paper 2 manuscript-level claims to frozen release artifacts and to the type of support they currently have.

Support types:

- `engineering evidence`
- `synthetic evidence`
- `observational support`
- `editorial support`
- `not yet supported`

## Ledger

| Claim ID | Claim | Support type | Release artifacts | Caveat |
|---|---|---|---|---|
| P2-CLAIM-01 | Paper 2 has a deterministic, self-contained, revalidable governance release package. | engineering evidence | `paper2_release_manifest.json`, `paper2_release_checksums_sha256.txt`, `paper2_acceptance_input_manifest.json`, `paper2_acceptance_lineage_manifest.json` | release validity does not imply scientific approval or clinical validity |
| P2-CLAIM-02 | Paper 2 acceptance outputs preserve explicit governance states rather than collapsing failure modes. | engineering evidence | `paper2_acceptance_snapshot.json`, `paper2_acceptance_table.csv`, `paper2_threshold_note.md` | explicit states describe governance/evidence condition, not treatment benefit |
| P2-CLAIM-03 | Thresholds remain blocked or unapproved pending governance. | engineering evidence | `paper2_acceptance_snapshot.json`, `paper2_threshold_note.md` | a visible candidate or evaluable cell is not an approved threshold |
| P2-CLAIM-04 | AL/SE forecast and low-confidence outputs can be frozen and reported by regime, horizon, track, and device stratum. | observational support | `analysis_bundle/al_forecast_metrics.csv`, `analysis_bundle/se_forecast_metrics.csv`, `analysis_bundle/low_confidence_summary.csv`, `paper2_acceptance_table.csv` | these are frozen research summaries, not care-facing acceptance limits |
| P2-CLAIM-05 | Ranking stability is only interpreted as a model-conditioned evidence layer in replay-eligible windows. | observational support | `ranking_bundle/ranking_stability_table.csv`, `ranking_bundle/ranking_block_reasons.csv`, `ranking_bundle/paper2_ranking_report.md` | not causal, not clinically settled, and subject to confounding-sensitive caveats |
| P2-CLAIM-06 | Parameter recovery is evaluated through pilot-informed synthetic replay rather than real-patient latent truth. | synthetic evidence | `synthetic_recovery_bundle/replay_design_manifest.json`, `synthetic_recovery_bundle/synthetic_truth_manifest.json`, `synthetic_recovery_bundle/parameter_recovery_error.csv`, `synthetic_recovery_bundle/synthetic_recovery_results.csv`, `synthetic_recovery_bundle/paper2_recovery_report.md` | synthetic truth comes from the frozen model/priors and does not certify real-patient identifiability directly |
| P2-CLAIM-07 | Cross-bundle lineage and producer provenance are auditable. | engineering evidence | `paper2_acceptance_lineage_manifest.json`, bundle `artifact_bundle_provenance.json` files, `paper2_release_manifest.json` | local provenance is auditable but not cryptographically attested |
| P2-CLAIM-08 | same-device and harmonized-device evidence remain separated, and `primary_D` remains separated from `sensitivity_only`. | engineering evidence | `paper2_acceptance_table.csv`, `ranking_bundle/ranking_stability_table.csv`, `synthetic_recovery_bundle/parameter_recovery_error.csv` | separation supports auditability, not automatic sufficiency |
| P2-CLAIM-09 | `mixed_unharmonized` is excluded from fit-dependent evaluable claims. | engineering evidence | `paper2_acceptance_table.csv`, ranking and synthetic recovery block reasons | exclusion is a science-preserving safeguard, not a data-processing accident |
| P2-CLAIM-10 | Episode construction preserves start/stop, switching, washout, contamination, device-lineage, and cycloplegia provenance needed for conservative replay reporting. | engineering evidence | `paper2_acceptance_input_manifest.json`, `paper2_acceptance_lineage_manifest.json`, `paper2_acceptance_table.csv` | provenance preserves interpretability boundaries; it does not remove confounding |
| P2-CLAIM-11 | Blocked, empty, not-run, and insufficient-evidence states remain part of the reported empirical surface. | engineering evidence | `paper2_acceptance_snapshot.json`, `paper2_acceptance_table.csv`, `paper2_threshold_note.md` | visible blocked states are result semantics, not editorial clutter |
| P2-CLAIM-12 | Gray-zone or human-review outputs are retained as manuscript-level caution overlays rather than promoted into clean evaluable claims. | editorial support | `docs/paper2/PAPER2_REPORTING_CHECKLIST_v1.md`, `papers/paper2/manuscript/P2_MASTER.md`, `ranking_bundle/ranking_block_reasons.csv` | the overlay adds restraint; it does not upgrade support |
| P2-CLAIM-13 | STROBE and RECORD are the primary reporting frames, and TRIPOD/TRIPOD+AI are used only as partial lenses for outcome definition, applicability, and limitations. | editorial support | `docs/paper2/PAPER2_REPORTING_CHECKLIST_v1.md`, `docs/paper2/PAPER2_CLAIMS_BOUNDARY_v1.md`, `papers/paper2/manuscript/P2_MASTER.md` | reporting framing is not external certification |
| P2-CLAIM-14 | Paper 2 is clinically validated for care. | not yet supported | none in the canonical release package | must not be claimed |
| P2-CLAIM-15 | Paper 2 establishes therapeutic superiority or individualized causal treatment effects. | not yet supported | none in the canonical release package | must not be claimed |
| P2-CLAIM-16 | Paper 2 demonstrates external transportability to new sites/settings. | not yet supported | none in the canonical release package by default | transportability should not be claimed unless a separately frozen package is cited explicitly |

## Use Rule

Every substantive claim in the manuscript should map to one of the rows above.

If a proposed sentence maps only to `not yet supported`, it should be removed or rewritten as future work.

If a sentence is about reporting frame, gray-zone handling, or manuscript-facing non-use language rather than a frozen numerical artifact, it should map to `editorial support` and remain explicitly non-causal and non-care-facing.
