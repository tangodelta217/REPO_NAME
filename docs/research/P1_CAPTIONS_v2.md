# P1 Captions v2

## Purpose

These captions align the `P1_v2` figures and tables with the current governed repo state.

They are intended to replace ad hoc caption drift, not to upgrade Paper 1 into a validation paper.

## Figures

### Fig 1

- Caption: `Canonical deterministic backbone of Paper 1. The monthly eye-level state remains x_t = [L_t, C_t, N_t]^T, with axial length as the primary structural endpoint, SER/SE as the required secondary output, and a hard monotonicity guard on latent structural rollout.`
- Boundary check: `PASS only if the figure remains a model-definition figure and does not look like a performance result.`

### Fig 2

- Caption: `Observation, provenance, and control semantics in the current repo. Internal state is separated from visit-level observation, device and cycloplegia provenance stay explicit, site/device harmonization is policy-bound, and orthokeratology preserves a direct optical/corneal branch so refractive change is not automatically read as structural slowing.`
- Boundary check: `PASS only if provenance degradation still reads as degrade/block/review rather than silent correction.`

### Fig 3

- Caption: `Regime-dependent inferential boundary. Regimes A through D define the ceiling of structural interpretation under different observation surfaces, while set-valued inference, low-confidence outputs, and abstention remain valid and model-conditioned rather than causal.`
- Boundary check: `PASS only if the figure does not imply validation, therapeutic hierarchy, or care readiness.`

### Fig 4

- Caption: `Companion-artifact surface for Paper 1 v2. Claims, proofs, credibility, pilot boundary objects, and multimodal gate semantics are now anchored to explicit repo artifacts and machine-readable contracts rather than scattered prose.`
- Boundary check: `PASS only if the figure stays companion-facing and not result-like.`

## Tables

### Table 1

- Caption: `Truth hierarchy and claims boundary for Paper 1 v2, organized by established evidence, working hypothesis, design decision, and enforced no-claim.`
- Boundary check: `PASS only if the truth categories remain explicit and conservative.`

### Table 2

- Caption: `Limitations and falsifiers for the present formulation, stated as scope delimiters and failure modes rather than as empirical results.`
- Boundary check: `PASS only if the table remains non-promotional and non-empirical.`

### Table 3

- Caption: `Artifact-aware non-claim enforcement. Current release posture, context-of-use, pilot, and multimodal governance surfaces that keep Paper 1 outside clinical readiness, causal ranking, therapeutic superiority, and universal transportability claims.`
- Boundary check: `PASS only if blocked claims remain visibly blocked.`

## Language guardrails

Keep:

- `model-conditioned`
- `research-only`
- `bounded`
- `non-causal`
- `primary structural endpoint`
- `required secondary output`
- `provenance-aware`
- `set-valued`
- `abstention`

Avoid:

- `validated`
- `clinically ready`
- `best treatment`
- `causal benefit`
- `deployment-ready`
- `universally transportable`
- `multimodal validation`
