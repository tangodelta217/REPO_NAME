# Multimodal Restriction v1

## Scope

This document freezes a multimodal layer for:

- feasible-set contraction;
- canonicality restriction;
- separate risk heads.

It does not redefine the core dynamics.
It does not add new latent states.
It does not turn multimodal findings into causal treatment claims.

The canonical state remains:

- `x_t = [L_t, C_t, N_t]^T`

## Source Of Truth

Read this layer against:

- `spec/MATH_MODEL_v1.md`
- `spec/INFERENCE_SPEC_v1.md`
- `spec/POPULATION_LAYER_v1.md`
- `docs/implementation/MULTIMODAL_INITIALIZATION_LAYER_v1.md`
- `src/myopia_twin/multimodal/schemas.py`
- `src/myopia_twin/multimodal/restriction.py`
- `src/myopia_twin/multimodal/risk_heads.py`

## Truth Hierarchy

### Evidence Established

- multimodal observations are not the latent state;
- AL remains the primary structural endpoint;
- auxiliary modalities can carry provenance and comparability information that matters for interpretation;
- posterior segment or choroidal sidecars do not by themselves redefine structural slowing or treatment effect.

### Working Hypothesis

- multimodal sidecars can be useful as restriction hints on already-derived feasible sets;
- multimodal sidecars can surface structural-risk heads that remain separate from the progression engine;
- useful multimodal value in v1 is more about restriction, review, and risk stratification than about replacing the core state-space model.

### Design Decision

- multimodal sidecars may only:
  - improve initialization elsewhere;
  - restrict canonicality;
  - contract feasible sets by intersecting explicit hints;
  - feed separate risk heads;
- contraction is only applied from explicit `restriction_hints`, never from hidden learned mappings;
- risk heads are rule-based and optional;
- risk heads must carry non-causal disclaimers.

### Speculation

- stable transport from raw OCT / fundus / contour measurements to `mu0`, `q_eff`, or `xi` across sites;
- clinical utility or external validity of the current rule-based heads without a real cohort;
- any interpretation of sidecar-derived contraction as proof of mechanism or treatment benefit.

## Allowed Inputs

The v1 layer supports sidecars for:

- choroidal thickness / CVI;
- posterior ocular contour;
- fundus / posterior segment markers.

Each sidecar may carry:

- raw or semi-raw values;
- categorical interpretation fields;
- acquisition quality;
- provenance completeness;
- optional explicit `restriction_hints`.

## Allowed Outputs

This layer may output:

- `contraction_metadata`;
- contracted feasible boxes;
- `canonicality_status` as `unchanged`, `review_required`, or `restricted`;
- optional multimodal risk heads.

It may not output:

- new latent states;
- new dynamics;
- causal claims;
- treatment ranking by itself.

## Restriction Semantics

### Feasible-Set Contraction

The restriction engine receives an existing `FeasibleBoxes` object and a multimodal sidecar bundle.

It may contract the feasible set only by intersecting:

- `mu0_mm_per_month`
- `q_eff_per_month`
- `response_gain_mm_per_month`

with explicit sidecar hints already expressed in the same parameter space.

Interpretation:

- contraction is a software-level narrowing of an already-existing admissible set;
- it is not a claim that the sidecar has identified the true latent parameter;
- a conflicting hint may block the multimodal restriction result by emptying the intersection.

### Canonicality Restriction

Posterior contour or fundus sidecars may elevate:

- `review_required`
- `restricted`

when structural claims should not be emitted cleanly without human review.

This is a governance action, not a new biological state.

## Risk Heads

The risk-head layer is separate from the restriction layer and may emit:

- a choroid/CVI head;
- a posterior contour head;
- a fundus/posterior-segment head.

The heads are:

- rule-based;
- optional;
- non-causal;
- non-therapeutic.

They do not replace the onset module, the progression fitter, or the counterfactual engine.

## Current Value With Repo Data

With the current repo, this layer can already:

- attach auditable multimodal sidecars to a fit or analysis result;
- contract a feasible set when an explicit sidecar hint is available;
- keep posterior-segment concerns visible as canonicality restrictions;
- generate separate risk heads for QA, research summaries, and future cohort adapters.

## What Still Requires A Real Cohort

The following remain open until real longitudinal multimodal data exist:

- calibration of sidecar-to-parameter restriction hints;
- site, device, and protocol transportability;
- evaluation of whether contraction improves fit honesty or forecast usefulness in real children;
- external validation of the risk heads;
- any care-facing or causal interpretation.

## Boundary

This layer must not be described as:

- a multimodal dynamic model;
- a multimodal causal estimator;
- a replacement for `x_t = [L_t, C_t, N_t]^T`;
- a clinically validated multimodal predictor.

The correct label is:

- auxiliary restriction and risk layer;
- rule-based;
- provenance-aware;
- research-use only.
