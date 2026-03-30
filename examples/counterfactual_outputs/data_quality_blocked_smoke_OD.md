# Counterfactual Output

- patient_id: `smoke-abstain-noncanonical-001`
- eye: `OD`
- regime_detected: `D`
- status: `data_quality_blocked`
- output_scope: `model_conditioned_non_causal`

## Observed Data
- visit 0: age=8.9995 AL=23.2 SE=-0.7 K=43.0 treatment=observation
- visit 1: age=9.497799 AL=23.320041 SE=-0.850051 K=43.0 treatment=observation
- visit 2: age=10.001574 AL=23.424758 SE=-1.062291 K=43.0 treatment=atropine
- visit 3: age=10.497135 AL=23.513562 SE=-1.173777 K=43.0 treatment=atropine

## Fitted Or Fixed Parameters
- `beta_c_library_key` = class_agnostic_default (frozen_population)
- `beta_C` = [1.0, 1.0, 1.0, 1.0, 0.25] (frozen_population) [relative_signature_only_not_absolute_clinical_efficacy]
- `beta_N` = [0.0, 0.0, 0.0, -1.0, 0.0] (frozen_population) [direct_optical_channel_not_structural_efficacy]

## Counterfactual Scenarios

## Ranking
- basis: `axial_length_primary`
- individualized_ranking_emitted: `False`
- robust_counterfactual_status: `abstain`
- robust_counterfactual_reasons: none

## Warnings And Disclaimers
- identifiability_warnings: none
- provenance_warnings: none
- low_confidence_reasons: cycloplegia_incomplete, noncanonical_refraction
- non_identifiability_causes: cycloplegia_incomplete, noncanonical_refraction
- research_use_only_not_for_clinical_decision_making
- outputs_are_model_conditioned_not_causal_effect_estimates
- ranking_basis_is_axial_length_primary_with_SE_co_reported_only
- beta_C_is_a_relative_signature_not_absolute_clinical_efficacy
- orthokeratology_SE_can_include_a_direct_optical_or_corneal_component
- experimental_modalities_are_excluded_from_individualized_ranking_by_default
