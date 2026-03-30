# Counterfactual Output

- patient_id: `demo-clinical-001`
- eye: `OD`
- regime_detected: `D`
- status: `low_confidence`
- output_scope: `model_conditioned_non_causal`

## Observed Data
- visit 0: age=8.9995 AL=23.2 SE=-0.7 K=43.0 treatment=observation
- visit 1: age=9.497799 AL=23.320041 SE=-0.850051 K=43.0 treatment=observation
- visit 2: age=10.001574 AL=23.424758 SE=-1.062291 K=43.0 treatment=atropine
- visit 3: age=10.497135 AL=23.513562 SE=-1.173777 K=43.0 treatment=atropine

## Fitted Or Fixed Parameters
- `mu0_mm_per_month` = 0.01125 mm/month (fitted)
- `q_eff_per_month` = 0.02 1/month (fitted)
- `xi_mm_per_month` = 0.0 mm/month (fitted)
- `beta_c_library_key` = class_agnostic_default (frozen_population)
- `beta_C` = [1.0, 1.0, 1.0, 1.0, 0.25] (frozen_population) [relative_signature_only_not_absolute_clinical_efficacy]
- `beta_N` = [0.0, 0.0, 0.0, -1.0, 0.0] (frozen_population) [direct_optical_channel_not_structural_efficacy]

## Counterfactual Scenarios
- `no_treatment` ranking_enabled=True structural(AL=23.587756971522342, SE=-0.30611869068441067) direct_optical(dAL=0.0, dSE=0.0) combined(AL=23.587756971522342, SE=-0.30611869068441067)
- `environment` ranking_enabled=True structural(AL=23.587756971522342, SE=-0.30611869068441067) direct_optical(dAL=0.0, dSE=0.0) combined(AL=23.587756971522342, SE=-0.30611869068441067)
- `atropine` ranking_enabled=True structural(AL=23.587756971522342, SE=-0.30611869068441067) direct_optical(dAL=0.0, dSE=0.0) combined(AL=23.587756971522342, SE=-0.30611869068441067)
- `orthokeratology` ranking_enabled=True structural(AL=23.587756971522342, SE=-0.30611869068441067) direct_optical(dAL=0.0, dSE=-0.984112496639991) combined(AL=23.587756971522342, SE=-1.2902311873244017)

## Ranking
- basis: `axial_length_primary`
- individualized_ranking_emitted: `False`
- robust_counterfactual_status: `gray_zone`
- robust_counterfactual_reasons: flat_profile_xi, multiple_robustly_maximal_scenarios, set_valued_response_gain_interval_nontrivial
- preview_only_order: orthokeratology, atropine, environment, no_treatment

## Warnings And Disclaimers
- identifiability_warnings: flat_profile_xi
- provenance_warnings: none
- low_confidence_reasons: flat_profile_xi
- non_identifiability_causes: flat_profile_xi
- research_use_only_not_for_clinical_decision_making
- outputs_are_model_conditioned_not_causal_effect_estimates
- ranking_basis_is_axial_length_primary_with_SE_co_reported_only
- beta_C_is_a_relative_signature_not_absolute_clinical_efficacy
- orthokeratology_SE_can_include_a_direct_optical_or_corneal_component
- experimental_modalities_are_excluded_from_individualized_ranking_by_default
