# P2 Figure/Table Selection

## Purpose

Selection checklist for `Paper 2` figure and table assembly under the current `BMJ Open Ophthalmology` pass.

This file enforces a clear split between:

- final main-text set
- alternates
- do not submit

## Final main-text set

| item | type | submission status | section served | claim served | source artifact | caption status | ready to export | ready to submit | export still needed | human decision still needed | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `Figure 2` | `figure` | `main text priority` | `Why treatment provenance matters`; `Cohort freeze and episode construction` | Provenance gates replay eligibility and interpretability. | cohort-freeze artifacts; `docs/implementation/PAPER2_RANKING_EVIDENCE_PIPELINE_v1.md`; `treatment_provenance_manifest.json` | `submission-ready caption present` | `no` | `no` | `yes` | `yes` | Keep provenance visibly non-causal. |
| `Figure 3` | `figure` | `main text priority` | `Observed-treatment replay windows` | Replay windows and explicit block reasons remain part of the result surface. | `observed_treatment_replay_windows.csv`; `ranking_block_reasons.csv` | `submission-ready caption present` | `no` | `no` | `yes` | `yes` | Must remain a consistency-audit figure, not causal evidence. |
| `Figure 4` | `figure` | `main text priority` | `Results under frozen cohorts`; `Sensitivity / robustness / known boundaries` | Governance-state visibility is itself a reported outcome layer. | `paper2_acceptance_snapshot.json`; `paper2_acceptance_table.csv` | `submission-ready caption present` | `no` | `no` | `yes` | `yes` | Do not compress to pass/fail language. |
| `Figure 5` | `figure` | `main text priority` | `Ranking stability methodology`; `Results under frozen cohorts` | Ranking stability is bounded, replay-qualified, and model-conditioned. | `ranking_stability_table.csv`; `ranking_block_reasons.csv`; `paper2_ranking_report.md` | `submission-ready caption present` | `no` | `no` | `yes` | `yes` | Never present as therapeutic superiority. |
| `Table 4` | `table` | `main text priority` | `Applicability and non-use`; `Limitations` | Non-claims, exclusions, and non-causal scope remain explicit in main text. | `docs/paper2/PAPER2_CLAIMS_BOUNDARY_v1.md`; `docs/paper2/PAPER2_REPORTING_CHECKLIST_v1.md`; `docs/paper2/PAPER2_RELEASE_NOTE_v1.md` | `submission-ready caption present` | `no` | `no` | `yes` | `yes` | Keep limitations and exclusions visible under compression. |

## Alternates

| item | type | submission status | section served | claim served | source artifact | caption status | ready to export | ready to submit | export still needed | human decision still needed | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `Table 2` | `table` | `main text backup` | `Observed-treatment replay windows`; `Results under frozen cohorts` | Analysis strata and governance-state semantics remain explicit. | `paper2_acceptance_table.csv`; `docs/paper2/PAPER2_REPORTING_CHECKLIST_v1.md` | `submission-ready caption present` | `no` | `no` | `yes` | `yes` | First alternate if a priority item cannot be assembled. |
| `Figure 1` | `figure` | `main text backup` | `Introduction`; `Problem statement` | The package is release-backed and auditable, not a care workflow. | `docs/paper2/PAPER2_SCIENTIFIC_SIGNOFF_v1.md`; `docs/implementation/PAPER2_RELEASE_PACKAGE_v1.md`; release manifests | `submission-ready caption present` | `no` | `no` | `yes` | `yes` | Orientation figure only; lower priority under the cap. |
| `Table 1` | `table` | `main text backup` | `Applicability and non-use`; `Discussion` | Intended use, intended non-use, and truth hierarchy remain explicit. | `docs/paper2/PAPER2_RELEASE_NOTE_v1.md`; `docs/paper2/PAPER2_CLAIMS_BOUNDARY_v1.md`; `docs/paper2/PAPER2_SCIENTIFIC_SIGNOFF_v1.md` | `submission-ready caption present` | `no` | `no` | `yes` | `yes` | Backup if boundary language needs a tabular anchor beyond `Table 4`. |
| `Table 3` | `table` | `optional if journal allows` | `Results under frozen cohorts`; `Sensitivity / robustness / known boundaries` | Evidence layers remain separated across support types. | `analysis_bundle/`; `ranking_bundle/`; `synthetic_recovery_bundle/`; `docs/paper2/PAPER2_EVIDENCE_LEDGER_v1.md` | `submission-ready caption present` | `no` | `no` | `yes` | `yes` | Useful but currently redundant under the cap. |

## Do not submit in the current pass

| item | type | submission status | ready to export | ready to submit | export still needed | human decision still needed | notes |
|---|---|---|---|---|---|---|---|
| `Synthetic recovery overview figure` | `optional` | `hold` | `no` | `no` | `yes` | `yes` | Do not let synthetic support displace provenance, replay, governance, or boundary visuals. |
| `Forecast plus low-confidence summary figure` | `optional` | `hold` | `no` | `no` | `yes` | `yes` | Valuable but lower priority than governance and ranking caveat visibility under the cap. |
| `Cohort flow and exclusion table` | `optional` | `hold` | `no` | `no` | `yes` | `yes` | Do not add unless directly copied from frozen manifests and a slot opens. |
| `Provenance completeness and replay-eligibility count table` | `optional` | `hold` | `no` | `no` | `yes` | `yes` | Do not derive new counts in this pass. |
| `Reproducibility and provenance appendix table` | `optional` | `hold` | `no` | `no` | `yes` | `yes` | Do not use supplement as an overflow path while supplementary policy remains unclear. |

## Selection rule

Do not change any `ready to export` or `ready to submit` field to `yes` until:

- the final asset exists in submission-ready form;
- the item still matches the current `P2_MASTER.md` section flow;
- the caption remains explicitly non-causal and non-promotional after layout;
- blocked and governance-state visibility remain intact;
- the total main-text count remains `<=5`.
