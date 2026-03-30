# Paper 2 Scientific Sign-Off v1

## Scope

This document closes the internal scientific sign-off for the current Paper 2 manuscript/release freeze.

It is:

- science-preserving;
- governance-only;
- reporting-only;
- research-only;
- explicitly non-clinical.

It does not:

- change the mathematical model;
- change frozen priors;
- change thresholds or scoring;
- reopen architecture workstreams;
- convert Paper 2 into a clinically validated or care-deployable product.

## Alignment Note

This sign-off uses:

- TRIPOD+AI as the reporting lens for transparency, intended use, data provenance, outcome definition, performance presentation, and reproducibility;
- PROBAST+AI as the risk-of-bias and applicability lens for participants/data sources, predictors, outcomes, analysis, and overclaim control.

This is an internal alignment lens, not an external certificate of formal compliance.

Primary references:

1. Collins GS, et al. *TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods.* BMJ 2024;385:e078378. https://www.bmj.com/content/385/bmj-2023-078378
2. Moons KGM, et al. *PROBAST+AI: an updated quality, risk of bias, and applicability assessment tool for prediction models using regression or artificial intelligence methods.* BMJ 2025;388:e082505. https://www.bmj.com/content/388/bmj-2024-082505

## Sign-Off Decision

Paper 2 is signed off internally for:

- manuscript drafting against a frozen, auditable release package;
- governance reporting with explicit blocked, empty, and unapproved states;
- release-backed description of ranking evidence and synthetic recovery evidence under their current research-only caveats.

Paper 2 is not signed off for:

- threshold approval;
- clinical deployment;
- causal treatment-effect claims;
- prospective clinical validation claims;
- external generalizability claims beyond the release-backed evidence.

## Release Source Of Truth

The manuscript source of truth is the current valid Paper 2 release package, not loose intermediate outputs.

Minimum release artifacts to cite or derive editorial tables from:

- `paper2_acceptance_input_manifest.json`
- `paper2_acceptance_lineage_manifest.json`
- `paper2_release_manifest.json`
- `paper2_release_checksums_sha256.txt`
- `paper2_acceptance_snapshot.json`
- `paper2_acceptance_table.csv`
- `paper2_threshold_note.md`
- `analysis_bundle/`
- `ranking_bundle/`
- `synthetic_recovery_bundle/`

If a manuscript number or categorical verdict is not recoverable from the frozen release package, it should not be stated as a final Paper 2 result.

## Truth Hierarchy For The Manuscript

### Evidence Established

- axial length is the primary structural endpoint;
- spherical equivalent is a required secondary output;
- the Paper 2 governance stack is reproducible, versioned, and auditable at collection, lineage, bundle, artifact, and release level;
- `ranking_stability` remains model-conditioned and research-only;
- `parameter_recovery_error` is supported through pilot-informed synthetic replay rather than observed latent truth in real children;
- thresholds remain blocked or unapproved unless separately resolved by governance.

### Working Hypothesis

- the frozen Paper 2 release package is sufficient to support an internally coherent manuscript freeze;
- observed-treatment replay gives limited observational support for when ranking evidence is scientifically interpretable enough to remain visible;
- pilot-informed synthetic replay gives limited support for practical-identifiability discussion under realistic observability envelopes.

### Design Decision

- manuscript claims must be release-backed;
- same-device and harmonized-device strata remain separated in the paper narrative;
- `primary_D` and `sensitivity_only` remain separated in the paper narrative;
- `mixed_unharmonized` stays outside fit-dependent evaluable claims;
- the manuscript should prefer `evaluation`, `governance state`, `research-only evidence`, and `model-conditioned output` over language implying clinical validation.

### Speculation

- any claim that the model is clinically validated;
- any claim that ranking outputs establish therapeutic superiority or causal benefit;
- any claim that the current release proves transportability to new sites or care settings;
- any claim that blocked thresholds are merely awaiting clerical conversion from `null` to numbers.

## Editorial Operating Rules

- Use the release package as the manuscript freeze anchor.
- Use `paper2_acceptance_snapshot.json` and `paper2_acceptance_table.csv` for governance-status statements.
- Use `paper2_threshold_note.md` for unapproved/candidate wording, not as evidence of approval.
- Use ranking and synthetic recovery bundle outputs only with their existing caveats.
- If a stratum is blocked or empty in the release, keep it blocked or empty in the manuscript.
- Do not rewrite `blocked`, `empty`, `missing_artifact`, `not_run`, or `insufficient_evidence` as success language.

## Minimum Figure And Table Inventory

| Item | Status | Release-backed source | Editorial rule |
|---|---|---|---|
| Manuscript scope / intended-use table | curation only | this sign-off + `paper2_threshold_note.md` + release manifests | must keep research-only and non-clinical wording |
| Governance-status table by metric / regime / horizon / track / device | already materialized | `paper2_acceptance_table.csv` | may be reproduced directly or lightly reformatted |
| Acceptance-state summary figure | curation only | `paper2_acceptance_snapshot.json` | show blocked and empty states explicitly |
| AL / SE / low-confidence result tables | selection/curation only | `analysis_bundle/al_forecast_metrics.csv`, `analysis_bundle/se_forecast_metrics.csv`, `analysis_bundle/low_confidence_summary.csv` | do not convert release rows into approved thresholds |
| Ranking evidence table | already materialized | `ranking_bundle/ranking_stability_table.csv`, `ranking_bundle/ranking_block_reasons.csv`, `ranking_bundle/paper2_ranking_report.md` | must retain model-conditioned and confounding-sensitive wording |
| Synthetic recovery table | already materialized | `synthetic_recovery_bundle/parameter_recovery_error.csv`, `synthetic_recovery_bundle/recovery_block_reasons.csv`, `synthetic_recovery_bundle/paper2_recovery_report.md` | must state synthetic truth is not real-patient latent truth |
| Release reproducibility / provenance appendix table | already materialized | `paper2_acceptance_input_manifest.json`, `paper2_acceptance_lineage_manifest.json`, `paper2_release_manifest.json`, `paper2_release_checksums_sha256.txt` | should be cited if reproducibility claims are made |
| Transportability figure | do not promise yet | not part of the canonical release package by default | mention only if a separately frozen transportability package is explicitly included |

## Sign-Off Boundary

This sign-off closes internal editorial use of the current Paper 2 release.

It does not close:

- external peer-review positioning;
- clinical validation;
- threshold approval;
- prospective utility or care deployment;
- claims of therapeutic effectiveness.
