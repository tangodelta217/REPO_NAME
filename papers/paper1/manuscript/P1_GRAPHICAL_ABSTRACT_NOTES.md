# P1 Graphical Abstract Notes

## Status

- Required by target journal: `yes/no/TBD`
- Current status: `concept note only; no image production yet`

## Purpose

- Convey the clinical problem, the canonical deterministic model, and the inferential/counterfactual boundary in one conceptual frame.
- Reinforce that Paper 1 is foundational and specification-oriented.

## Allowed emphasis

- Pediatric axial myopia as a longitudinal structural problem.
- AL as primary structural endpoint and SE as required secondary output.
- Canonical state-space backbone `x_t = [L_t, C_t, N_t]^T`.
- Monthly eye-level deterministic rollout.
- Model-conditioned counterfactual semantics.
- Regimes A/B/C/D as inference boundary.

## Forbidden emphasis

- Clinical validation.
- Causal treatment effect.
- Clinical readiness or deployment.
- Absolute therapeutic efficacy.
- External normative population interpretation.

## Candidate conceptual layout

### Panel 1. Clinical problem

- Child with sparse longitudinal visits.
- Inputs: age, AL, SE, keratometry when available, treatment exposure, measurement context.
- Minimal label: `Sparse longitudinal pediatric myopia follow-up`.

### Panel 2. Canonical model

- Central box with `x_t = [L_t, C_t, N_t]^T`.
- Supporting labels:
  - `AL primary structural endpoint`
  - `SE secondary clinical output`
  - `mu_t slow parametric drive`
  - `beta_C relative structural signature`
  - `beta_N direct optical/corneal channel for ortho-k`

### Panel 3. Boundary of use

- Left side: `Inference boundary by Regime A/B/C/D`
- Right side: `Counterfactuals are model-conditioned`
- Footer strip:
  - `Not clinical validation`
  - `Not causal inference`
  - `Not therapeutic ranking`

## Wording notes

- Use minimal labels, not sentences.
- Avoid adjectives such as `predictive`, `validated`, `effective`, or `clinical-ready`.
- If a journal requires a subtitle, prefer `foundational specification` over `validation`.

## Production notes

- Follow `papers/common/FIGURE_STYLE_GUIDE.md`.
- Keep the figure conceptual rather than data-driven.
