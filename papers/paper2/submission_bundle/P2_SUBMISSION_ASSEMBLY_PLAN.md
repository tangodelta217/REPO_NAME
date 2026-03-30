# P2 Submission Assembly Plan

## Purpose

Operational assembly plan for `Paper 2` figures and tables under the current `BMJ Open Ophthalmology` primary-target pass.

This file is editorial only.
It does not create new outputs, change manuscript claims, or alter the scientific boundary of `Paper 2`.

## Inputs used

- `papers/paper2/figures/P2_FIGURE_INVENTORY.md`
- `papers/paper2/figures/P2_TABLE_INVENTORY.md`
- `papers/paper2/figures/P2_CAPTIONS.md`
- `papers/paper2/submission/P2_JOURNAL_ADAPTATION.md`
- `papers/paper2/manuscript/P2_MASTER.md`
- `papers/common/FINAL_SUBMISSION_AUDIT.md`

## Assembly rules for this pass

- Keep `Paper 2` framed as `empirical / research-only / observational / model-conditioned`.
- Respect the current operational cap of `5 total figures/tables` in main text.
- Do not use supplementary material as an overflow path while the primary-target supplementary policy remains `not clearly specified`.
- Keep blocked, empty, not-run, and insufficient-evidence states visible.
- Do not let any visual imply causal inference, therapeutic superiority, threshold approval, or clinical readiness.
- Prefer the least redundant set that still sustains provenance, replay, governance visibility, ranking stability, and explicit limitations or non-claims.

## Proposed final main-text set

### Recommended final set under the current cap

1. `Figure 2` -> treatment provenance and episode construction
2. `Figure 3` -> observed-treatment replay windows and block reasons
3. `Figure 4` -> governance-state summary under frozen cohorts
4. `Figure 5` -> ranking stability as a model-conditioned evidence layer
5. `Table 4` -> known boundaries, exclusions, and non-claims

### Why this set is prioritized

- `Figure 2` carries the provenance gate that determines whether replay is interpretable at all.
- `Figure 3` carries replay-window logic and explicit block reasons without causal drift.
- `Figure 4` prevents the results surface from collapsing blocked or insufficient-evidence states into a cleaner but misleading narrative.
- `Figure 5` carries the bounded ranking layer while preserving explicit non-superiority language.
- `Table 4` keeps exclusions, non-claims, and main-text limitations visible even under the BMJ compression pressure.

This selection leaves no dedicated main-text slot for a general scope schematic or an evidence-layer summary table, because those are more recoverable from text than provenance, replay, governance, and non-claim boundaries are.

## Candidate map

| item | type | submission status | section served | claim served | source artifact | caption status | export still needed | human decision still needed | notes |
|---|---|---|---|---|---|---|---|---|---|
| `Figure 1` | `figure` | `main text backup` | `Introduction`; `Problem statement` | Release-backed package is auditable and manuscript-facing, not a care workflow. | `docs/paper2/PAPER2_SCIENTIFIC_SIGNOFF_v1.md`; `docs/implementation/PAPER2_RELEASE_PACKAGE_v1.md`; release manifests | `submission-ready caption present` | `yes` | `yes` | Useful orientation figure, but deprioritized under the cap because other items carry less recoverable boundary content. |
| `Figure 2` | `figure` | `main text priority` | `Why treatment provenance matters`; `Cohort freeze and episode construction` | Provenance determines replay eligibility and interpretability; it is a gate, not a confounding solution. | cohort-freeze artifacts; `docs/implementation/PAPER2_RANKING_EVIDENCE_PIPELINE_v1.md`; `treatment_provenance_manifest.json` | `submission-ready caption present` | `yes` | `yes` | High priority because provenance is upstream of every replay-qualified claim. |
| `Figure 3` | `figure` | `main text priority` | `Observed-treatment replay windows` | Replay windows and explicit block reasons are part of the empirical result surface, not preprocessing debris. | `observed_treatment_replay_windows.csv`; `ranking_block_reasons.csv` | `submission-ready caption present` | `yes` | `yes` | High priority because replay is central and must remain explicitly non-causal. |
| `Figure 4` | `figure` | `main text priority` | `Results under frozen cohorts`; `Sensitivity / robustness / known boundaries` | Governance states remain visible and should not be compressed into binary success language. | `paper2_acceptance_snapshot.json`; `paper2_acceptance_table.csv` | `submission-ready caption present` | `yes` | `yes` | High priority because blocked and insufficient-evidence states must stay visible in main text. |
| `Figure 5` | `figure` | `main text priority` | `Ranking stability methodology`; `Results under frozen cohorts` | Ranking stability is a bounded, model-conditioned evidence layer, not therapeutic superiority. | `ranking_stability_table.csv`; `ranking_block_reasons.csv`; `paper2_ranking_report.md` | `submission-ready caption present` | `yes` | `yes` | High priority because the ranking layer needs explicit visual caveats to avoid overclaim. |
| `Table 1` | `table` | `main text backup` | `Applicability and non-use`; `Discussion` | Intended use, intended non-use, and truth hierarchy remain explicit. | `docs/paper2/PAPER2_RELEASE_NOTE_v1.md`; `docs/paper2/PAPER2_CLAIMS_BOUNDARY_v1.md`; `docs/paper2/PAPER2_SCIENTIFIC_SIGNOFF_v1.md` | `submission-ready caption present` | `yes` | `yes` | Strong backup if a figure slot fails, but partly recoverable from manuscript prose and `Table 4`. |
| `Table 2` | `table` | `main text backup` | `Observed-treatment replay windows`; `Results under frozen cohorts` | Regime, horizon, track, device, and governance semantics are fixed and should not be over-read as equally supported. | `paper2_acceptance_table.csv`; `docs/paper2/PAPER2_REPORTING_CHECKLIST_v1.md` | `submission-ready caption present` | `yes` | `yes` | Best alternate if governance semantics need a tabular companion or if one figure cannot be exported cleanly. |
| `Table 3` | `table` | `optional if journal allows` | `Results under frozen cohorts`; `Sensitivity / robustness / known boundaries` | Evidence layers remain distinct across engineering, observational, and synthetic support. | `analysis_bundle/`; `ranking_bundle/`; `synthetic_recovery_bundle/`; `docs/paper2/PAPER2_EVIDENCE_LEDGER_v1.md` | `submission-ready caption present` | `yes` | `yes` | Valuable, but redundant under the current cap once Figures 3-5 and Table 4 are retained. |
| `Table 4` | `table` | `main text priority` | `Applicability and non-use`; `Limitations` | Non-claims, exclusions, blocked thresholds, and non-causal scope remain explicit in main text. | `docs/paper2/PAPER2_CLAIMS_BOUNDARY_v1.md`; `docs/paper2/PAPER2_REPORTING_CHECKLIST_v1.md`; `docs/paper2/PAPER2_RELEASE_NOTE_v1.md` | `submission-ready caption present` | `yes` | `yes` | High priority because it keeps the boundary visible under journal compression. |

## Alternates if one main-text slot fails

1. `Table 2`
2. `Figure 1`
3. `Table 1`
4. `Table 3`

Use this order only if a currently prioritized main-text item cannot be assembled cleanly from closed artifacts.
Do not use the alternates to strengthen claims; use them only to preserve interpretive discipline if a higher-priority item fails.

## Hold and optional items from the current inventory

### Optional only if a journal-compliant slot opens later

- Synthetic recovery overview figure from `synthetic_recovery_results.csv` and `paper2_recovery_report.md`
  - Status: `hold`
  - Claim served: synthetic recovery remains synthetic and separate from observational evidence
  - Export still needed: `yes`
  - Human decision still needed: `yes`
  - Note: do not use this to crowd out provenance, replay, governance, or non-claim material.

- Forecast plus low-confidence summary figure from `al_forecast_metrics.csv`, `se_forecast_metrics.csv`, and `low_confidence_summary.csv`
  - Status: `hold`
  - Claim served: frozen forecast summaries and low-confidence burden remain visible
  - Export still needed: `yes`
  - Human decision still needed: `yes`
  - Note: useful only if a later editorial pass deliberately reallocates space; not prioritized under the current cap.

- Cohort flow and exclusion table
  - Status: `hold`
  - Export still needed: `yes`
  - Human decision still needed: `yes`
  - Note: only if it can be curated directly from frozen manifests without recalculation.

- Provenance completeness and replay-eligibility count table
  - Status: `hold`
  - Export still needed: `yes`
  - Human decision still needed: `yes`
  - Note: only if copied directly from released outputs; do not derive new counts in this pass.

- Reproducibility and provenance appendix table
  - Status: `hold`
  - Export still needed: `yes`
  - Human decision still needed: `yes`
  - Note: not compatible with the current `do not use supplement as overflow` rule.

## Current do-not-use rule

- Do not commit any supplementary spillover set in this pass.
- Do not replace `Figure 4` or `Table 4` with cleaner but less boundary-carrying visuals.
- Do not drop blocked-state visibility in order to free space for synthetic or forecast summaries.

## Assembly dependencies still open

- Final export files do not yet exist for the recommended main-text set.
- Final main-text filenames remain open.
- Final layout choices remain open.
- Final alternates-to-use decision remains open only if a priority item fails assembly.
- Human confirmation is still needed for the actual `5-item` lock and for the non-use of supplementary overflow.

## Submission-facing reminder

Under the current BMJ operational cap, the assembly target is a disciplined `5-item` main-text set.
This plan should make the paper harder, not easier, to misread as causal, comparative-effectiveness, or near-clinical.
