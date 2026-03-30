# P1 Figure/Table Plan v2

## Purpose

Freeze the `P1_v2` figure and table plan against current governed repo surfaces so Paper 1 can be refreshed without drifting into a results paper.

Builder:

- `scripts/generate_p1_figures.py`

Output directory:

- `figures/p1_v2/`

Inventory artifact:

- `figures/p1_v2/P1_v2_inventory.json`

## Scope boundary

This pass is:

- conceptual
- repo-anchored
- non-causal
- non-clinical
- non-validation

This pass is not:

- a new empirical analysis
- a benchmark or transportability report
- a pilot-results package
- a clinical-readiness uplift

## Ready assets

### Figures

| asset_id | role in P1_v2 | main anchor surfaces |
|---|---|---|
| `P1_v2_Fig01_Backbone_Model` | canonical deterministic three-state backbone and reading boundary | `spec/MATH_MODEL_v2.md`; `docs/research/P1_CLAIM_ARTIFACT_TEST_CROSSWALK_v1.md` |
| `P1_v2_Fig02_Observation_Provenance_Control` | observation/provenance/control semantics including harmonization, site-opening, freeze mock, and ortho-k separation | `docs/clinical/SITE_DEVICE_QUALIFICATION_v1.md`; `docs/clinical/CANONICAL_PILOT_FREEZE_POLICY_v1.md`; `docs/research/MULTIMODAL_RAW_TRANSLATORS_v1.md` |
| `P1_v2_Fig03_Regimes_And_Inferential_Boundary` | regimes `A/B/C/D`, support ceiling, abstention, and non-causal counterfactual boundary | `spec/INFERENCE_SPEC_v2.md`; `docs/research/P1_PROOF_APPENDIX_v1.md` |
| `P1_v2_Fig04_Companion_Artifact_Surface` | optional companion-artifact surface tying Paper 1 to credibility, pilot, and multimodal governance | `docs/research/P1_ARTIFACT_PACK_v1.md`; `docs/implementation/CREDIBILITY_EVIDENCE_PACK_v1.md`; `data/contracts/multimodal_translator_gate_status_v2.json` |

### Tables

| asset_id | role in P1_v2 | main anchor surfaces |
|---|---|---|
| `P1_v2_Table01_Truth_Hierarchy_Claims_Boundary` | explicit truth hierarchy and claim boundary from the governed crosswalk | `data/contracts/p1_claim_crosswalk_v1.json`; `docs/research/P1_CLAIM_ARTIFACT_TEST_CROSSWALK_v1.md` |
| `P1_v2_Table02_Limitations_And_Falsifiers` | manuscript-facing limitations and falsifiers with posture-aware residuals | `docs/research/P1_PROOF_APPENDIX_v1.md`; `data/contracts/release_posture_status_v1.json` |
| `P1_v2_Table03_Artifact_Aware_NonClaims_Enforcement` | no-claim enforcement through posture, context-of-use, and multimodal gate surfaces | `data/contracts/context_of_use_registry_v1.json`; `data/contracts/multimodal_translator_gate_status_v2.json`; `docs/implementation/CREDIBILITY_EVIDENCE_PACK_v1.md` |

## Pending items

These stay explicit rather than being silently dropped:

- `P1_v2_Fig00_Clinical_Problem_And_Scope`
  - reason: the earlier conceptual figure remains serviceable; this pass prioritized governed surfaces that were updated after the original arXiv package
- `P1_v2_Table04_Frozen_Operating_Point_Summary`
  - reason: the current pass avoids duplicating population-layer specification in manuscript table form until the Paper 1 layout decision is final

## Reading rules for captions and layout

- keep figures conceptual and governance-aware, not result-like
- do not show validation curves, MAE plots, or outcome comparisons
- use language consistent with `P1_CLAIM_ARTIFACT_TEST_CROSSWALK_v1.md`
- keep `clinical readiness`, `therapeutic superiority`, `causal effects`, and `validated multimodal use` out of captions
- if a figure mentions pilot or multimodal surfaces, label them as research-only and bounded

## Regeneration command

```bash
python scripts/generate_p1_figures.py
```

## Boundary

This plan does not rewrite the manuscript body.
It only gives `P1_v2` a reproducible, repo-anchored asset surface.
