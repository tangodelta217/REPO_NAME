# Onset Module Scope

## Scope

This document freezes the scope of the onset / premyopia companion module.

It does not extend the canonical progression state:

- `x_t = [L_t, C_t, N_t]^T`

It does not redefine the fitter.
It does not create a new latent onset state.
It does not introduce a black-box predictor.

The onset module is a sibling layer that reads observed clinical history and returns:

- a risk tier;
- supporting evidence;
- missingness and provenance warnings.

## Source Of Truth

Read this module against:

- `spec/MATH_MODEL_v1.md`
- `spec/INFERENCE_SPEC_v1.md`
- `spec/POPULATION_LAYER_v1.md`
- `docs/adr/ADR-0001-primary-endpoint-axial-length.md`
- `docs/adr/ADR-0005-inference-tiering-by-data-regime.md`
- `src/myopia_twin/io/patient_loader.py`
- `src/myopia_twin/onset/features.py`
- `src/myopia_twin/onset/rules.py`
- `src/myopia_twin/onset/report.py`

## Truth Labels

### Evidence Established

- cycloplegic refraction and axial length are clinically informative and should not be collapsed into a single scalar;
- AL remains the structural primary endpoint of the repo;
- canonical cycloplegic refraction is preferable to noncycloplegic refraction for auditable interpretation;
- provenance and ortho-k contamination can block canonical interpretation of refractive data.

### Working Hypothesis

- onset or premyopia risk can be usefully stratified with a small interpretable rule set built from canonical cycloplegic refraction, current axial length, and prior axial-length change;
- deviation from the frozen emmetropic reference manifold is a useful audit anchor for this companion module.

### Design Decision

- the onset layer is kept outside the progression state and outside the constrained fitter;
- the rule engine uses only auditable features, not ML;
- the current rule uses three signals:
  - current cycloplegic refraction versus `SE_em(a)`;
  - current axial length versus `L_em(a)`;
  - prior observed AL change versus frozen emmetropic reference change over the same interval;
- the current risk-tier policy is:
  - `2/3` higher-risk signals -> `high`
  - `1/3` higher-risk signals -> `monitor`
  - `0/3` higher-risk signals -> `low`
- the operational onset boundary for "already myopic, so no longer an onset-risk target" is canonical cycloplegic refraction `<= 0.0 D`.

### Speculation

- that this initial rule set is the optimal onset classifier;
- that the frozen v1 references are transportable enough to support clinical deployment without recalibration;
- that the current rule thresholds are universal pediatric truths.

## Inputs Used Now

The module uses only data already available in the canonical patient record:

- current canonical cycloplegic refraction;
- current axial length;
- patient age at the evaluated visit;
- previous axial length when a prior AL visit exists;
- observational provenance and quality flags.

It does not currently use:

- the latent progression state;
- fitted child parameters;
- treatment-response parameters such as `xi`;
- multimodal OCT / choroid placeholders;
- black-box feature embeddings.

## Rule Semantics

### Signal 1: Refractive deviation

The module compares observed cycloplegic refraction against the frozen emmetropic reference `SE_em(a)`.

Interpretation:

- more myopic than reference -> supports higher onset risk;
- at or above reference -> supports lower onset risk.

### Signal 2: Structural deviation

The module compares observed axial length against the frozen emmetropic axial manifold `L_em(a)`.

Interpretation:

- above reference -> supports higher onset risk;
- at or below reference -> supports lower onset risk.

### Signal 3: Prior AL change

When a prior AL visit exists, the module compares observed AL change over that interval against the frozen emmetropic reference change over the same ages.

Interpretation:

- above reference change -> supports higher onset risk;
- at or below reference change -> supports lower onset risk.

### Blocking Conditions

The module blocks canonical onset assessment when the current visit cannot support the canonical pair, for example:

- noncanonical refraction;
- incomplete or absent cycloplegia;
- ortho-k optical contamination;
- unresolved ortho-k washout;
- current axial length missing;
- age unavailable, because reference comparison then cannot be closed.

### Low-Confidence Conditions

The module downgrades to `low_confidence` when the current snapshot is usable but support is incomplete, for example:

- no prior AL interval is available;
- mixed-device review is active;
- software changed since the previous visit;
- device harmonization warnings remain open.

## What Can Be Done With Current Data

With the current repo data model, the module can already:

- compute an auditable onset / premyopia companion report per eye;
- expose the exact features used to assign risk;
- separate blocked, low-confidence, and not-applicable cases;
- keep orthokeratology contamination and provenance issues visible instead of burying them in a generic score;
- support QA, demos, synthetic studies, and future adapter work for real cohorts.

## What Requires A Real Cohort

The following remain explicitly out of scope until real longitudinal data are available:

- calibration of thresholds or age-specific decision surfaces beyond the current repo-versioned rule;
- discrimination and calibration studies against true onset endpoints;
- transportability analysis across sites, devices, ethnic groups, and educational contexts;
- evaluation of whether parental history or environment should enter the rule formally;
- external validation and any care-facing performance claim.

## Boundary

This module must not be described as:

- a clinical onset validator;
- a causal predictor;
- an extension of the latent progression state;
- a replacement for the progression fitter;
- a black-box risk model.

Its correct label is:

- companion module;
- rule-based;
- audit-friendly;
- research-use only.
