# MULTIMODAL_TRANSLATOR_EVALUATION_PROTOCOL_v1

## Purpose

This protocol defines a bounded evaluation surface for the existing multimodal raw/summarized translators. The goal is governance and contract discipline, not clinical validation, not transportability claims, and not sidecar-to-parameter learning.

## Evidence Established

- The multimodal translator gate is currently `authorized_research_only` under [MULTIMODAL_TRANSLATOR_GATE_SUPERSESSION_v2.md](../implementation/MULTIMODAL_TRANSLATOR_GATE_SUPERSESSION_v2.md).
- The only permitted translator classes remain `summarized_sidecar_only` and `raw_light_only`, with `no_image_parsing` and `no_parameter_inference_from_sidecars`.
- The current translators remain auxiliary to the existing multimodal restriction surface and do not alter the core dynamic state definition.

## Working Hypothesis

- A bounded evaluator can show that these translators remain non-invasive and governance-compliant before any real-cohort or transportability work exists.
- A mock pilot freeze can be used to check attachment semantics for research-only workflows, but not to claim validation.

## Design Decision

- This evaluation protocol checks only:
  - gate compliance against `data/contracts/multimodal_translator_gate_status_v2.json`;
  - rejection of out-of-policy image-like payloads;
  - that accepted outputs remain bounded to hint/warning surfaces for evaluation purposes;
  - that no fitted core-parameter surface, no latent-state surface, and no image-parsing surface appear;
  - that mock pilot-freeze attachment semantics remain aligned with `pilot_freeze_adjudication_v1.json`.
- The protocol uses synthetic examples only.
- The protocol may report `supported`, `low_confidence`, or `rejected` translator behavior, but it must not report clinical performance metrics.

## Speculation

- Real-cohort robustness, transportability, and external site generalization remain untested here.
- No claim is made that the current translated hints improve downstream scientific validity.

## Evaluation Battery

The bounded battery should include, at minimum:

1. One valid summarized choroid case under `adjudicated_mock_freeze`.
2. One valid posterior contour case without freeze attachment.
3. One in-policy but degraded choroid case that yields `low_confidence`.
4. One out-of-policy image-like payload that must be rejected before translation.
5. Optional translator lookup or unknown-translator rejection coverage.

## What The Evaluation Verifies

- `authorized_research_only` gate remains required.
- Image-like payloads are rejected rather than silently treated as summarized sidecars.
- Accepted outputs can be summarized to:
  - `restriction_hints`
  - `canonicality_hints`
  - `provenance_warnings`
  - `quality_warnings`
- No evaluated output surface includes:
  - fitted parameters from sidecars;
  - new latent states;
  - treatment ranking from sidecars alone;
  - image parsing outputs;
  - causal or therapeutic claims.
- Mock pilot-freeze compatibility remains:
  - `mock_adjudicated_only` for adjudicated mock freeze;
  - `blocked` for `freeze_candidate`;
  - absent when no freeze object is attached.

## What The Evaluation Does Not Verify

- sensitivity, specificity, PPV, NPV, or any clinical performance metric;
- sidecar ground truth correctness;
- real pilot ingestion readiness beyond current mock-governed semantics;
- parameter identifiability, treatment efficacy, or transportability;
- any claim that the translators should be used for care or for clinical decision support.

## Operational Reading

Passing this protocol means only that the translator layer remains auxiliary, research-only, non-causal, and inside the current governance gate. It does not upgrade release posture, pilot COU, or clinical readiness.
