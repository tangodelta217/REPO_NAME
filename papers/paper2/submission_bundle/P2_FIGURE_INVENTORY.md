# P2 Figure Inventory

## Scope

Minimum viable figure set for Paper 2.

Only include figures that are already materialized in the frozen release package or that can be curated directly from closed artifacts without recalculation.
For the `BMJ Open Ophthalmology` primary target, final main-text selection must stay within the journal cap of `5 total figures/tables` across figures and tables combined.

| figure id | status | working title | source basis | manuscript function | boundary note |
|---|---|---|---|---|---|
| Figure 1 | `curation from closed artifacts` | Study scope and frozen release flow | `docs/paper2/PAPER2_SCIENTIFIC_SIGNOFF_v1.md`, `docs/implementation/PAPER2_RELEASE_PACKAGE_v1.md`, release manifests | Orient the reader to the release-backed empirical package and its audit trail. | Do not render as clinical workflow or deployment pipeline. |
| Figure 2 | `curation from closed artifacts` | Treatment provenance and episode construction | cohort-freeze artifacts, `docs/implementation/PAPER2_RANKING_EVIDENCE_PIPELINE_v1.md`, `treatment_provenance_manifest.json` | Show how provenance becomes replay eligibility metadata. | Provenance is a gate, not a confounding solution. |
| Figure 3 | `existing output plus light reformat if needed` | Observed-treatment replay windows and block reasons | `observed_treatment_replay_windows.csv`, `ranking_block_reasons.csv` | Make deterministic replay windows and explicit block reasons visible. | Do not collapse blocked windows into null or failure-only displays. |
| Figure 4 | `curation from closed artifacts` | Governance-state summary under frozen cohorts | `paper2_acceptance_snapshot.json`, `paper2_acceptance_table.csv` | Show evaluable, blocked, empty, not-run, and insufficient-evidence states. | Keep governance-state semantics intact; not a pass/fail figure. |
| Figure 5 | `existing output plus light reformat if needed` | Ranking stability as model-conditioned evidence | `ranking_stability_table.csv`, `ranking_block_reasons.csv`, `paper2_ranking_report.md` | Show ranking stability only within replay-eligible, caveated windows. | Do not imply therapeutic superiority or clinical efficacy. |

## Optional only if already present cleanly in the release

- Synthetic recovery overview figure from `synthetic_recovery_results.csv` and `paper2_recovery_report.md`.
- Forecast plus low-confidence summary figure curated from `al_forecast_metrics.csv`, `se_forecast_metrics.csv`, and `low_confidence_summary.csv`.

## Do not promise

- transportability figure unless a separately frozen transportability package is included;
- external-validation figure;
- threshold-approval figure.
