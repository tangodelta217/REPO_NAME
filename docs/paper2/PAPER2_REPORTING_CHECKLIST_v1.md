# Paper 2 Reporting Checklist v1

## Scope

This is the internal reporting checklist for the Paper 2 manuscript freeze.

It is aligned to:

- TRIPOD+AI for transparent reporting of prediction model development/evaluation studies;
- PROBAST+AI for structured discussion of quality, risk of bias, applicability, and overclaim.

This checklist is an internal editorial tool. It is not a claim of external certification.

## Status Legend

- `covered`: already supported by the frozen release package and current repo canon
- `partial`: partially supported, but still needs manuscript curation or synthesis
- `not_covered_yet`: not supported strongly enough for a final manuscript claim
- `out_of_scope`: should not be positioned as a Paper 2 deliverable

## Checklist

| Area | Item | Status | Current support | Editorial action |
|---|---|---|---|---|
| Reporting | Title/abstract state research-only, deterministic, non-clinical scope | covered | sign-off docs, `paper2_threshold_note.md`, release manifests | keep language frozen |
| Reporting | Intended use and intended non-use are explicit | covered | `paper2_threshold_note.md`, release docs, claims boundary | do not soften into care-facing wording |
| Reporting | AL primary endpoint and SE secondary output are explicit | covered | canonical specs/ADRs, pilot analysis plan, threshold dossier | cite canon directly in manuscript methods |
| Reporting | Model unit, strata, and operating constraints are explicit | covered | `paper2_acceptance_table.csv`, pilot analysis plan, acceptance docs | retain regime/horizon/track/device separation |
| Reporting | Thresholds are described as blocked/unapproved rather than absent by accident | covered | `paper2_acceptance_snapshot.json`, `paper2_threshold_note.md` | keep governance wording visible |
| Reporting | Release package and versioned contracts are described | covered | collection manifest, lineage manifest, release manifest, checksums, schema inventory | include reproducibility appendix or supplement |
| Validation / evaluation | Frozen forecast summaries are available by stratum | covered | `analysis_bundle/al_forecast_metrics.csv`, `analysis_bundle/se_forecast_metrics.csv` | present as frozen summaries, not as approved acceptance limits |
| Validation / evaluation | Low-confidence outputs remain visible | covered | `analysis_bundle/low_confidence_summary.csv`, snapshot/table | do not move low-confidence to supplement-only metadata |
| Validation / evaluation | Ranking evidence remains model-conditioned with explicit blocked windows | covered | `ranking_bundle/ranking_stability_table.csv`, `ranking_bundle/ranking_block_reasons.csv`, ranking report | preserve confounding-sensitive and prior-dominance caveats |
| Validation / evaluation | Parameter recovery is explicitly synthetic | covered | `synthetic_recovery_bundle/parameter_recovery_error.csv`, `synthetic_recovery_bundle/synthetic_recovery_results.csv`, recovery report | state synthetic design envelope in methods and discussion |
| Validation / evaluation | Cross-bundle provenance and run-family coherence are explicit | covered | collection manifest, lineage manifest, bundle provenance, release manifest | cite in reproducibility / auditability section |
| Limitations | Blocked and empty cells are reported, not hidden | covered | `paper2_acceptance_snapshot.json`, `paper2_acceptance_table.csv` | keep a limitations sentence tied to blocked/empty cells |
| Limitations | Model-conditioned nature of ranking is explicit | covered | ranking report, claims boundary | keep in results and discussion |
| Limitations | Synthetic recovery is not presented as real-patient truth recovery | covered | recovery report, claims boundary | keep in abstract and discussion if recovery is mentioned |
| Applicability / bias | Participant/data-source flow for the underlying freeze is publication-ready | partial | freeze manifests, adjudication table, analysis population table, exclusion log | curate a manuscript-ready flow diagram/table from frozen artifacts |
| Applicability / bias | Missingness, adjudication, washout, contamination, and provenance exclusions are publication-ready | partial | freeze tables and bundle reports exist | compress into one auditable methods/results summary |
| Applicability / bias | PROBAST+AI-style applicability discussion across participants, predictors, outcomes, analysis is explicit in manuscript text | partial | materials exist across docs, but not yet condensed into manuscript language | draft a dedicated discussion subsection |
| Applicability / bias | Transportability to new sites/settings is demonstrated in the canonical release package | not_covered_yet | no canonical transportability package is part of the release by default | do not claim external transportability |
| Applicability / bias | Fairness across protected attributes is evaluated | not_covered_yet | not frozen in the canonical release package | mention only as future work if needed |
| Applicability / bias | Prospective external clinical evaluation exists | not_covered_yet | not present in the release | do not claim it |
| Reproducibility | Release package is self-contained and checksum-backed | covered | `paper2_release_manifest.json`, `paper2_release_checksums_sha256.txt`, copied schemas | cite in supplement if reproducibility is claimed |
| Reproducibility | Schema inventory and provenance sidecars are available | covered | release `schemas/`, `artifact_bundle_provenance.json` in bundles | include one concise auditability paragraph |
| Overclaim control | Manuscript avoids care, efficacy, and causal language | covered | claims boundary + threshold note wording | final language pass before submission |
| Out of scope | Clinical deployment / workflow integration / post-deployment monitoring | out_of_scope | not a Paper 2 release deliverable | do not position as near-term result |
| Out of scope | Therapeutic superiority or individualized causal effect claims | out_of_scope | incompatible with current evidence boundary | do not state or imply |
| Out of scope | Final threshold approval for care-facing gating | out_of_scope | thresholds remain unapproved | keep blocked/unapproved wording |

## Editorial Exit Criteria

Paper 2 can be considered editorially ready for internal manuscript freeze when:

- all `covered` items remain true in the cited release package;
- all `partial` items are either curated into manuscript text/tables or explicitly deferred;
- all `not_covered_yet` items are kept out of claims;
- all `out_of_scope` items remain outside the paper boundary.
