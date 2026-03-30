# Paper 2 Claims Boundary v1

## Scope

This document fixes the editorial claims boundary for Paper 2.

It is:

- science-preserving;
- governance-only;
- reporting-only;
- research-only.

It does not change thresholds, model semantics, priors, or release contracts.

## Claims Permitted

| Claim type | Permitted claim | Minimum support | Example language |
|---|---|---|---|
| Governance reproducibility | A deterministic and auditable Paper 2 governance release package exists. | `paper2_release_manifest.json`, `paper2_release_checksums_sha256.txt`, collection and lineage manifests | “Paper 2 was frozen as a deterministic, self-contained governance release package.” |
| Acceptance semantics | The release preserves explicit governance states rather than silently collapsing them. | `paper2_acceptance_snapshot.json`, `paper2_acceptance_table.csv` | “Cells remained explicitly labeled as evaluable, blocked, empty, not run, or insufficiently evidenced.” |
| Threshold state | Thresholds remain unapproved pending governance. | `paper2_threshold_note.md`, `paper2_acceptance_snapshot.json` | “No numerical threshold was approved or automatically unlocked in this release.” |
| Forecast reporting | AL and SE forecast outputs can be reported as frozen research summaries under current strata. | `analysis_bundle/al_forecast_metrics.csv`, `analysis_bundle/se_forecast_metrics.csv` | “Forecast summaries were reported by regime, horizon, track, and device stratum within the frozen governance package.” |
| Low-confidence reporting | Low-confidence burden is part of the result, not optional metadata. | `analysis_bundle/low_confidence_summary.csv`, `paper2_acceptance_table.csv` | “Low-confidence burden remained visible in the frozen outputs.” |
| Ranking evidence | Ranking stability is a model-conditioned, replay-eligible evidence layer with explicit block reasons. | `ranking_bundle/ranking_stability_table.csv`, `ranking_bundle/ranking_block_reasons.csv`, `ranking_bundle/paper2_ranking_report.md` | “Ranking stability was evaluated as a model-conditioned consistency output, not as settled clinical efficacy.” |
| Synthetic recovery | Parameter recovery is supported through pilot-informed synthetic replay. | `synthetic_recovery_bundle/parameter_recovery_error.csv`, `synthetic_recovery_bundle/synthetic_recovery_results.csv`, `synthetic_recovery_bundle/paper2_recovery_report.md` | “Parameter recovery evidence came from pilot-informed synthetic replay rather than real-patient latent truth.” |
| Provenance / lineage | Cross-bundle coherence and release provenance were audited explicitly. | collection manifest, lineage manifest, bundle provenance sidecars, release manifest | “Cross-bundle provenance and run-family coherence were validated before release.” |

## Claims Not Permitted

| Claim type | Not permitted claim | Why it is prohibited |
|---|---|---|
| Clinical validation | “The Paper 2 model is clinically validated.” | The release is governance-only and research-only; no clinical validation-for-care claim is supported. |
| Clinical deployment | “The system is ready for clinical use.” | No deployment, clinical utility, implementation, or care-facing validation claim is supported. |
| Threshold approval | “The release establishes final Paper 2 thresholds.” | Thresholds remain blocked or unapproved pending governance. |
| Causal treatment effect | “Observed-treatment replay proves treatment efficacy.” | Ranking replay is observationally anchored but explicitly non-causal. |
| Therapeutic superiority | “The model identifies the best treatment.” | Ranking outputs are model-conditioned and not clinically settled comparative-effectiveness claims. |
| Real latent truth | “Recovery analysis recovered the true patient parameters.” | Synthetic recovery does not treat fitted real-patient parameters as truth. |
| External generalizability | “The model is generalizable to external sites/populations.” | External transportability is not established by the canonical release package. |
| Care validation language | “Validated for care” or “safe for clinical decision making.” | Explicitly prohibited by the governance package and threshold note wording. |

## Recommended Language

- use `research-only`, `governance-only`, `unapproved pending governance`, `model-conditioned`, `pilot-informed synthetic replay`, `observational support`, `release-backed`, and `auditable`;
- use `evaluation` or `frozen reporting layer` instead of `validated model`;
- use `ranking stability evidence layer` instead of `treatment ranking proof`;
- use `parameter recovery under a synthetic design envelope` instead of `true parameter recovery in clinical patients`;
- use `applicability remains limited` when discussing external use.

## Language To Avoid

- `clinically validated`
- `validated for care`
- `effective treatment ranking`
- `best treatment`
- `causal effect`
- `proves efficacy`
- `generalizable to routine care`
- `deployment-ready`
- `approved threshold`
- `paper passed`

## Frozen Replacements For Risky Phrasing

| Avoid | Use instead |
|---|---|
| “validated prediction model” | “evaluated research-only prediction package” |
| “treatment ranking” | “model-conditioned ranking stability output” |
| “parameter truth in pilot children” | “synthetic latent truth generated from the frozen model and priors” |
| “accepted threshold” | “candidate only pending governance” or “blocked threshold missing” |
| “works in clinics” | “not validated for care” |
| “real-world effectiveness” | “observational support with explicit confounding-sensitive caveats” |

## Boundary Reminder

If a sentence cannot be backed by the frozen release package plus the canonical science documents, it should either be rewritten with a caveat or removed.
