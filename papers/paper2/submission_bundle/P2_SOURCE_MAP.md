# P2 Source Map

## Purpose

Map each major manuscript section to the artifacts that control wording, evidence type, and claim scope.

Use this file before adding or softening any sentence in `P2_MASTER.md`.

| manuscript section | manuscript anchor | primary release-backed source | boundary source | external framing source | support note |
|---|---|---|---|---|---|
| Title and Abstract | `papers/paper2/manuscript/P2_MASTER.md` | `docs/paper2/PAPER2_SCIENTIFIC_SIGNOFF_v1.md`, `docs/paper2/PAPER2_RELEASE_NOTE_v1.md` | `docs/paper2/PAPER2_CLAIMS_BOUNDARY_v1.md` | `papers/common/REFERENCE_POLICY.md` | sufficient for conservative empirical framing |
| Introduction | `papers/paper2/manuscript/P2_MASTER.md` | `docs/paper2/PAPER2_RELEASE_NOTE_v1.md`, `docs/paper2/PAPER2_EVIDENCE_LEDGER_v1.md` | `docs/paper2/PAPER2_CLAIMS_BOUNDARY_v1.md` | `TRIPOD+AI / PROBAST+AI via sign-off only` | use as framing lens only, not certification |
| Problem statement | `papers/paper2/manuscript/P2_MASTER.md` | `docs/paper2/PAPER2_SCIENTIFIC_SIGNOFF_v1.md` | `docs/paper2/PAPER2_CLAIMS_BOUNDARY_v1.md` | `papers/common/REFERENCE_POLICY.md` | center release-backed reporting problem, not clinical use |
| Why treatment provenance matters | `papers/paper2/manuscript/P2_MASTER.md` | `docs/implementation/PAPER2_RANKING_EVIDENCE_PIPELINE_v1.md`, `treatment_provenance_manifest.json` | `docs/paper2/PAPER2_EVIDENCE_LEDGER_v1.md` | `papers/common/REFERENCE_POLICY.md` | sufficient with non-causal wording |
| Cohort freeze and episode construction | `papers/paper2/manuscript/P2_MASTER.md` | cohort-freeze artifacts, `docs/implementation/PAPER2_RELEASE_PACKAGE_v1.md` | `docs/paper2/PAPER2_SCIENTIFIC_SIGNOFF_v1.md` | `papers/common/REFERENCE_POLICY.md` | use only frozen-cohort language recoverable from closed package |
| Observed-treatment replay windows | `papers/paper2/manuscript/P2_MASTER.md` | `observed_treatment_replay_windows.csv`, `docs/implementation/PAPER2_RANKING_EVIDENCE_PIPELINE_v1.md` | `docs/paper2/PAPER2_CLAIMS_BOUNDARY_v1.md` | `papers/common/REFERENCE_POLICY.md` | replay is consistency audit, not treatment-effect estimate |
| Ranking stability methodology | `papers/paper2/manuscript/P2_MASTER.md` | `ranking_stability_table.csv`, `ranking_block_reasons.csv`, `paper2_ranking_report.md` | `docs/paper2/PAPER2_EVIDENCE_LEDGER_v1.md` | `papers/common/REFERENCE_POLICY.md` | keep model-conditioned wording and caveats explicit |
| Results under frozen cohorts | `papers/paper2/manuscript/P2_MASTER.md` | `paper2_acceptance_snapshot.json`, `paper2_acceptance_table.csv`, `analysis_bundle/`, `ranking_bundle/`, `synthetic_recovery_bundle/` | `docs/paper2/PAPER2_REPORTING_CHECKLIST_v1.md` | `none required` | sufficient if all reported numbers remain release-backed |
| Sensitivity / robustness / known boundaries | `papers/paper2/manuscript/P2_MASTER.md` | `docs/paper2/PAPER2_REPORTING_CHECKLIST_v1.md` | `docs/paper2/PAPER2_CLAIMS_BOUNDARY_v1.md` | `PROBAST+AI via sign-off only` | applicability lens only; no badge-style use |
| Discussion | `papers/paper2/manuscript/P2_MASTER.md` | `docs/paper2/PAPER2_SCIENTIFIC_SIGNOFF_v1.md`, `docs/paper2/PAPER2_RELEASE_NOTE_v1.md` | `docs/paper2/PAPER2_EVIDENCE_LEDGER_v1.md` | `TRIPOD+AI / PROBAST+AI via sign-off only` | discussion must not outrun the ledger |
| Applicability and non-use | `papers/paper2/manuscript/P2_MASTER.md` | `docs/paper2/PAPER2_CLAIMS_BOUNDARY_v1.md`, `docs/paper2/PAPER2_RELEASE_NOTE_v1.md` | `docs/paper2/PAPER2_REPORTING_CHECKLIST_v1.md` | `papers/common/REFERENCE_POLICY.md` | keep non-clinical, non-causal, non-generalizing language explicit |
| Limitations | `papers/paper2/manuscript/P2_MASTER.md` | `docs/paper2/PAPER2_REPORTING_CHECKLIST_v1.md`, `docs/paper2/PAPER2_EVIDENCE_LEDGER_v1.md` | `docs/paper2/PAPER2_CLAIMS_BOUNDARY_v1.md` | `PROBAST+AI via sign-off only` | blocked thresholds, observational caveats, and transportability limits should stay central |
| References | `papers/paper2/manuscript/P2_MASTER.md` | `papers/common/REFERENCE_POLICY.md` | `docs/paper2/PAPER2_SCIENTIFIC_SIGNOFF_v1.md` | `public primary and methodological sources only` | do not cite guidance as if it validated the model |
