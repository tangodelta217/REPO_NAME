# Paper2 Data Freeze Policy v1

## Purpose

This document defines how pilot datasets are frozen for Paper 2 threshold-governance analysis.

The policy exists to ensure that threshold discussions are based on:

- versioned data;
- explicit adjudication;
- reproducible analysis populations;
- immutable provenance.

## Summary

No threshold candidate may be proposed from a moving dataset.

Every Paper 2 freeze must therefore lock:

- raw inputs;
- canonical transforms;
- adjudication status;
- analysis population manifests;
- bootstrap and profile-likelihood analysis settings;
- the explicit fact that acceptance thresholds remain `null` until later governance review.

## Truth Labels

### Evidence Established

- reproducible threshold governance requires immutable data cuts and auditable derivations;
- pilot data may evolve materially as horizons mature from 12 to 24 to 36 months;
- changing adjudication, device provenance, or ortho-k interpretation after looking at outcomes can bias threshold discussions.

### Working Hypothesis

- staged freezes let the project learn from the first cohort while preserving a clean path for later horizon-specific threshold proposals.

### Design Decision

- this repo uses horizon-aware freezes rather than one final monolithic freeze;
- each freeze must preserve both raw and canonical artifacts;
- candidate-threshold proposals are separate artifacts created after a freeze, never inside the freeze itself.

### Speculation

- revising data or adjudication after seeing metric distributions without declaring a new freeze version;
- treating exploratory reruns as if they were freeze-level evidence.

## Freeze Types

### Operational Freeze

Purpose:

- lock the first auditable bundle build;
- verify end-to-end ingestion, provenance, AE/deviation linkage, and adjudication workflow.

May support:

- site feasibility summaries;
- low-confidence operational denominator;
- descriptive regime mix.

Does not support:

- threshold candidate proposal for horizon-specific forecast metrics unless the horizon is actually evaluable and adjudicated.

### Horizon Freeze 12m

Purpose:

- lock all cases adjudicated for 12-month analysis.

May support candidate-threshold discussion for:

- `AL_forecast_MAE_mm`
- `SE_forecast_MAE_D`
- `low_confidence_rate`
- possibly `ranking_stability`, if the required D cases exist and are adjudicated.

### Horizon Freeze 24m

Purpose:

- extend the locked dataset to 24-month outcomes while preserving prior freeze traceability.

### Horizon Freeze 36m

Purpose:

- support the longest pre-specified horizon in the current plan;
- evaluate whether shorter-horizon candidate thresholds remain coherent.

## Freeze Readiness Checklist

Before a freeze is created, all of the following must be true.

### Data Integrity

- raw bundle is deidentified;
- no PHI is present in repo-facing artifacts;
- schema validation is complete for raw and canonical contracts;
- chronology and laterality conflicts are resolved or excluded.

### Provenance Integrity

- `patient_longitudinal.json` built from the frozen raw bundle;
- `qc_summary.json` built and archived;
- `blocked_cases.json` built and archived;
- `provenance_manifest.json` built and archived;
- device inventory and harmonization review archived.

### Adjudication Integrity

- case adjudication is complete for the freeze scope;
- unresolved cases are either blocked or excluded explicitly;
- same-device versus harmonized-device strata are assigned.

### Analysis Integrity

- regime `A/B/C/D` assigned;
- horizon eligibility assigned for `12/24/36m`;
- primary and sensitivity populations declared;
- bootstrap plan frozen;
- profile-likelihood plan frozen, even if some outputs remain pending generation.

## Required Freeze Artifacts

Each freeze must archive:

1. raw bundle manifest;
2. subject profiles;
3. raw visit files;
4. AE files;
5. deviation files;
6. device inventory files;
7. `patient_longitudinal.json`;
8. `qc_summary.json`;
9. `blocked_cases.json`;
10. `provenance_manifest.json`;
11. adjudication table;
12. analysis population table;
13. exclusion log;
14. bootstrap settings manifest;
15. profile-likelihood settings manifest;
16. analysis plan version and unlock matrix version.

## Freeze Naming

Recommended fields:

- freeze label;
- freeze date;
- horizon scope;
- site scope;
- bundle version;
- analysis plan version.

Example pattern:

- `paper2_pilot_freeze_<site_or_scope>_<horizon>_<YYYYMMDD>`

This document does not fix a mandatory filename beyond the recommendation above.

## Allowed Changes After Freeze

After a freeze is locked:

- no raw data edits are allowed in place;
- no adjudication changes are allowed in place;
- no denominator changes are allowed in place;
- no threshold proposal may cite the freeze if those changes occurred without issuing a new freeze.

Permitted actions:

- generation of derived tables and figures from the frozen artifacts;
- documented bugfix reruns that do not alter data content, provided the rerun is logged;
- creation of a new freeze version if the data or adjudication change.

## Bootstrap Policy

Bootstrap is part of the freeze-level analysis specification, not an ad hoc convenience step.

Each freeze must record:

- resampling unit:
  - patient
  - eye-series
  - or site-cluster if multi-site
- stratification preserved during resampling;
- random seed policy;
- which metrics use the bootstrap output.

This document does not fix the number of bootstrap replicates. That number must be frozen before the analysis run and archived in the bootstrap settings manifest.

## Profile Likelihood Policy

Each freeze must record:

- which parameters are profiled in each metric-specific analysis;
- which cases receive full profile-likelihood audit;
- how profile classes are reported:
  - `bounded`
  - `one_sided_flat`
  - `broadly_flat`
- whether prediction-profile or parameter-profile outputs are generated for the freeze.

If profile-likelihood tooling is not yet available for a given freeze, that limitation must be declared explicitly and the affected metric remains blocked for threshold proposal if the analysis plan requires the profile audit.

## Threshold Governance Boundary

Freezes may support:

- descriptive evidence;
- identifiability audit;
- empirical distributions;
- candidate-threshold proposal.

Freezes do not authorize:

- editing `config/paper2_acceptance_v1.json` numerical thresholds;
- changing `null` to a number;
- representing Paper 2 as scientifically accepted.

That requires:

- a separate governance review;
- synchronized update of the dossier, unlock matrix, and config;
- explicit resolution of the blocked state.

## Minimum Contents Of A Candidate-Threshold Proposal Note

Any note written after a freeze must state:

- freeze identifier;
- metric name;
- denominator used;
- regime and horizon strata;
- same-device versus harmonized-device behavior;
- ortho-k treatment of inclusion/exclusion;
- bootstrap stability summary;
- profile-likelihood summary;
- why the candidate remains unapproved pending governance.

## External References

1. Cochrane living review on myopia control in children. https://pubmed.ncbi.nlm.nih.gov/39945354/
2. IMI Clinical Myopia Control Trials and Instrumentation Report. https://myopiainstitute.org/imi-whitepaper/clinical-myopia-control-trials-and-instrumentation-report/
3. Kreutz C, et al. Likelihood based observability analysis and confidence intervals for predictions of dynamic models. https://pmc.ncbi.nlm.nih.gov/articles/PMC3490710/
4. Riley RD, et al. Evaluation of clinical prediction models, part 1: bootstrap for internal validation. https://pmc.ncbi.nlm.nih.gov/articles/PMC10772854/
