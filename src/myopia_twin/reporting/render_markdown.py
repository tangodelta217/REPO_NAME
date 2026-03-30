from __future__ import annotations


def render_counterfactual_output_markdown(payload: dict[str, object]) -> str:
    ranking = payload["ranking"]
    warnings = payload["warnings_and_disclaimers"]
    lines = [
        "# Counterfactual Output",
        "",
        f"- patient_id: `{payload['patient_id']}`",
        f"- eye: `{payload['eye']}`",
        f"- regime_detected: `{payload['regime_detected']}`",
        f"- status: `{payload['status']}`",
        f"- fit_support_status: `{payload['fit_support_status']}`",
        f"- set_valued_support_status: `{payload['set_valued_support_status']}`",
        f"- output_scope: `{payload['output_scope']}`",
        "",
        "## Observed Data",
    ]
    for item in payload["observed_data"]:
        lines.append(
            f"- visit {item['visit_index']}: age={item['age_years']} AL={item['axial_length_mm']} SE={item['spherical_equivalent_D']} K={item['keratometry_D']} treatment={item['treatment_class']}"
        )
    lines.extend(["", "## Fitted Or Fixed Parameters"])
    for item in payload["fitted_or_fixed_parameters"]["child_level"]:
        lines.append(
            f"- `{item['name']}` = {item['value']} {item['unit']} ({item['status']})"
        )
    for item in payload["fitted_or_fixed_parameters"]["frozen_population"]:
        guardrail = item.get("interpretation_guardrail")
        suffix = f" [{guardrail}]" if guardrail else ""
        lines.append(
            f"- `{item['name']}` = {item['value']} ({item['status']}){suffix}"
        )
    lines.extend(["", "## Counterfactual Scenarios"])
    for item in payload["counterfactual_scenarios"]:
        structural = item["predicted_structural_effect"]
        direct = item["predicted_direct_optical_effect"]
        combined = item["combined_output_projection"]
        lines.append(
            f"- `{item['scenario_name']}` ranking_enabled={item['ranking_enabled']} structural(AL={structural['final_axial_length_mm']}, SE={structural['final_spherical_equivalent_D']}) direct_optical(dAL={direct['delta_vs_no_treatment_axial_length_mm']}, dSE={direct['delta_vs_no_treatment_spherical_equivalent_D']}) combined(AL={combined['final_axial_length_mm']}, SE={combined['final_spherical_equivalent_D']})"
        )
    lines.extend(
        [
            "",
            "## Ranking",
            f"- basis: `{ranking['basis']}`",
            f"- individualized_ranking_emitted: `{ranking['individualized_ranking_emitted']}`",
            f"- robust_counterfactual_status: `{ranking['robust_counterfactual_status']}`",
            f"- robust_counterfactual_reasons: {', '.join(ranking['robust_counterfactual_reasons']) or 'none'}",
        ]
    )
    if ranking["ordered_scenarios"]:
        lines.append(f"- ordered_scenarios: {', '.join(ranking['ordered_scenarios'])}")
    if ranking["preview_order_not_for_individual_ranking"]:
        lines.append(
            f"- preview_only_order: {', '.join(ranking['preview_order_not_for_individual_ranking'])}"
        )
    if ranking["excluded_from_default_ranking"]:
        lines.append(
            f"- excluded_from_default_ranking: {', '.join(ranking['excluded_from_default_ranking'])}"
        )
    lines.extend(
        [
            "",
            "## Warnings And Disclaimers",
            f"- identifiability_warnings: {', '.join(warnings['identifiability_warnings']) or 'none'}",
            f"- provenance_warnings: {', '.join(warnings['provenance_warnings']) or 'none'}",
            f"- low_confidence_reasons: {', '.join(warnings['low_confidence_reasons']) or 'none'}",
            f"- non_identifiability_causes: {', '.join(warnings['non_identifiability_causes']) or 'none'}",
        ]
    )
    for item in warnings["disclaimers"]:
        lines.append(f"- {item}")
    return "\n".join(lines) + "\n"
