# P1 Claim-Artifact-Test Crosswalk v1

## Purpose

This document maps each major Paper 1 claim and no-claim to concrete repo artifacts, runtime enforcement surfaces, tests, and residual risks.

It is a rewrite aid, not a manuscript rewrite.

Canonical machine-readable companion:

- `data/contracts/p1_claim_crosswalk_v1.json`

Textual canon used here:

- `preprints/arxiv_p1/P1_ARXIV_MAIN.md`
- `docs/research/PAPER_1_THEORY.md`
- `docs/paper1/PAPER1_CLAIMS_LEDGER_v1.md`
- `docs/paper1/PAPER1_SOURCE_SPINE_v1.md`

## Truth Labels

### Evidence Established

- `P1_AL_PRIMARY_SER_SECONDARY`
- `P1_ORTHOK_DIRECT_OPTICAL_CHANNEL`

### Working Hypothesis

- `P1_LOW_DIMENSIONAL_MECHANISTIC_FORMULATION_UNDER_SPARSE_DATA`

### Design Decision

- `P1_CORE_DETERMINISTIC_THREE_STATE_SYSTEM`
- `P1_PROVENANCE_AWARE_OBSERVATION`
- `P1_SET_VALUED_INFERENCE_UNDER_NON_UNIQUENESS`
- `P1_ABSTENTION_WHEN_SUPPORT_IS_INADEQUATE`
- `P1_MULTIMODAL_AS_RESTRICTION_NOT_DYNAMICS`

### Speculation Not Allowed To Ship

- clinical readiness
- causal treatment ranking
- therapeutic superiority
- universal transportability

## Strong Claims

### `P1_AL_PRIMARY_SER_SECONDARY`

- `paper_section_or_table`: Abstract; Sections 1, 3, 4.1, 8
- `truth_status`: `established_evidence`
- `repo_artifacts`:
  - `preprints/arxiv_p1/P1_ARXIV_MAIN.md`
  - `docs/research/PAPER_1_THEORY.md`
  - `docs/implementation/COUNTERFACTUAL_OUTPUT_POLICY_v1.md`
  - `src/myopia_twin/reporting/output_contract.py`
- `runtime_enforcement`:
  - `src/myopia_twin/reporting/output_contract.py`
  - `src/myopia_twin/model/minimal.py`
- `supporting_tests`:
  - `tests/test_counterfactual_outputs.py`
  - `tests/test_minimal_model.py`
- `residual_risks`:
  - ranking-basis enforcement does not create external clinical superiority thresholds
  - editorial misuse could still collapse SER into AL if ortho-k guards are removed
- `manuscript_language_to_keep`:
  - AL is the primary structural endpoint
  - SER or SE is a required secondary output
  - SER is co-reported rather than used as the structural ranking basis
- `manuscript_language_to_avoid`:
  - SER is structurally interchangeable with AL
  - refractive change alone establishes structural slowing

### `P1_ORTHOK_DIRECT_OPTICAL_CHANNEL`

- `paper_section_or_table`: Abstract; Sections 3, 7.2, 8
- `truth_status`: `established_evidence`
- `repo_artifacts`:
  - `preprints/arxiv_p1/P1_ARXIV_MAIN.md`
  - `docs/research/PAPER_1_THEORY.md`
  - `docs/paper1/PAPER1_CLAIMS_LEDGER_v1.md`
  - `src/myopia_twin/model/minimal.py`
  - `src/myopia_twin/reporting/output_contract.py`
- `runtime_enforcement`:
  - `src/myopia_twin/model/minimal.py`
  - `src/myopia_twin/reporting/output_contract.py`
  - `src/myopia_twin/model/symbols.py`
- `supporting_tests`:
  - `tests/test_minimal_model.py`
  - `tests/test_counterfactual_outputs.py`
- `residual_risks`:
  - the repo enforces channel separation, not external transportability of `beta_N`
  - editorial shortcuts could still misread refractive shift as structural slowing
- `manuscript_language_to_keep`:
  - orthokeratology represented with a direct optical or corneal channel
  - refractive improvement under orthokeratology does not imply structural slowing by default
- `manuscript_language_to_avoid`:
  - orthokeratology refractive improvement proves structural efficacy
  - all ortho-k benefit is structural

## Design-Choice Claims With Runtime Enforcement

### `P1_CORE_DETERMINISTIC_THREE_STATE_SYSTEM`

- enforced in `src/myopia_twin/model/minimal.py`
- covered by `tests/test_minimal_model.py`
- keep: deterministic monthly state-space system; canonical eye-level state `x_t = [L_t, C_t, N_t]^T`
- avoid: clinically validated state decomposition; universal proof of true biology

### `P1_PROVENANCE_AWARE_OBSERVATION`

- enforced in `src/myopia_twin/model/provenance_observation.py`, `src/myopia_twin/io/qc_rules.py`, and the output contract
- covered by `tests/test_provenance_aware_observation.py`, `tests/test_observation_operator.py`, `tests/test_patient_loader.py`
- keep: provenance-aware observation layer; device context, cycloplegia, and contamination remain explicit
- avoid: all observations are silently harmonized or interchangeable

### `P1_SET_VALUED_INFERENCE_UNDER_NON_UNIQUENESS`

- enforced in `src/myopia_twin/inference/set_valued.py` and surfaced in `src/myopia_twin/report/fit_report.py`
- covered by `tests/test_set_valued_inference.py` and `tests/test_low_confidence_flags.py`
- keep: feasible set of admissible trajectories and parameters; avoid forced point estimates under non-uniqueness
- avoid: unique child-level identification from sparse data

### `P1_ABSTENTION_WHEN_SUPPORT_IS_INADEQUATE`

- enforced in `src/myopia_twin/inference/abstention.py`, `src/myopia_twin/analysis/robust_ranking.py`, and `src/myopia_twin/reporting/output_contract.py`
- covered by `tests/test_robust_ranking.py`, `tests/test_report_low_confidence_semantics.py`, `tests/test_counterfactual_outputs.py`
- keep: may abstain when provenance, observability, or identifiability are insufficient
- avoid: the system always returns a clinically actionable winner

### `P1_MULTIMODAL_AS_RESTRICTION_NOT_DYNAMICS`

- enforced in `src/myopia_twin/multimodal/restriction.py`, `src/myopia_twin/multimodal/raw_translators.py`, and `src/myopia_twin/multimodal/translator_registry.py`
- covered by `tests/test_multimodal_restriction.py`, `tests/test_multimodal_raw_translators.py`, `tests/test_multimodal_translator_eval.py`
- keep: multimodal sidecars produce restriction or canonicality hints only; research-only and non-causal
- avoid: multimodal sidecars infer core parameters or replace the three-state dynamics

## Working-Hypothesis Claim

### `P1_LOW_DIMENSIONAL_MECHANISTIC_FORMULATION_UNDER_SPARSE_DATA`

- `truth_status`: `working_hypothesis`
- support comes from the existence of the formulation, the bounded inference stack, and the no-claim posture
- it is not upgraded by pilot mock surfaces, multimodal governance, or Paper 2 packaging
- keep:
  - mathematically explicit and empirically challengeable formulation
  - scientifically useful before clinical validation if falsifiable and auditable
- avoid:
  - already validated clinical model for sparse pediatric cohorts
  - externally established operating point across populations

## No-Claim Enforcement

### `P1_NO_CLINICAL_READINESS`

- anchored in `preprints/arxiv_p1/P1_ARXIV_MAIN.md`, `docs/research/PAPER_1_THEORY.md`, and `docs/paper1/PAPER1_RELEASE_CHECKLIST_v1.md`
- machine-readable enforcement lives in `data/contracts/context_of_use_registry_v1.json` and `data/contracts/release_posture_status_v1.json`
- supporting tests:
  - `tests/test_release_posture_status.py`
  - `tests/test_credibility_evidence_index.py`
  - `tests/test_public_release_candidate_packet.py`

### `P1_NO_CAUSAL_RANKING`

- anchored in `docs/implementation/COUNTERFACTUAL_OUTPUT_POLICY_v1.md` and `docs/paper1/PAPER1_SOURCE_SPINE_v1.md`
- runtime enforcement lives in `src/myopia_twin/reporting/output_contract.py` and `src/myopia_twin/governance/release_gates.py`
- supporting tests:
  - `tests/test_counterfactual_outputs.py`
  - `tests/test_report_low_confidence_semantics.py`
  - `tests/test_release_posture_status.py`

### `P1_NO_THERAPEUTIC_SUPERIORITY`

- anchored in `docs/paper1/PAPER1_CLAIMS_LEDGER_v1.md` and `docs/implementation/COUNTERFACTUAL_OUTPUT_POLICY_v1.md`
- runtime enforcement lives in `src/myopia_twin/reporting/output_contract.py`
- supporting tests:
  - `tests/test_counterfactual_outputs.py`
  - `tests/test_release_posture_status.py`

### `P1_NO_UNIVERSAL_TRANSPORTABILITY`

- anchored in the limitations sections of `preprints/arxiv_p1/P1_ARXIV_MAIN.md` and `docs/research/PAPER_1_THEORY.md`
- governance enforcement is indirect but real through:
  - `data/contracts/context_of_use_registry_v1.json`
  - `data/contracts/multimodal_translator_gate_status_v2.json`
  - `src/myopia_twin/onset/report.py`
- supporting tests:
  - `tests/test_release_posture_status.py`
  - `tests/test_multimodal_translator_gate_status.py`
  - `tests/test_multimodal_translator_eval.py`
- residual risk:
  - this is the weakest of the no-claims in runtime terms because it is enforced mostly via posture and bounded-evaluation semantics, not one dedicated transportability gate for Paper 1

## Rewrite Guidance

- Use `established_evidence` claims as the stable backbone of Abstract, Methods, and the model-definition sections.
- Use `design_choice` claims as explicit modeling choices with enforcement, not as external biological facts.
- Keep the sparse-data usefulness statement as `working_hypothesis`, not as closed validation.
- Treat the four no-claims as hard editorial boundaries tied to actual repo posture, tests, and contracts.

## Machine-Readable Companion

The canonical machine-readable source for this document is:

- `data/contracts/p1_claim_crosswalk_v1.json`
