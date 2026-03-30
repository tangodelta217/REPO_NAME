from __future__ import annotations

from dataclasses import asdict
from typing import Literal

from myopia_twin.analysis.robust_ranking import RobustRankingResult, run_robust_counterfactual_ranking
from myopia_twin.counterfactual.runner import run_model_conditioned_counterfactuals
from myopia_twin.counterfactual.scenarios import (
    COUNTERFACTUAL_OUTPUT_RANKING_BASIS,
    default_counterfactual_scenarios,
    ranking_enabled_scenarios,
)
from myopia_twin.governance.release_gates import (
    can_emit_individual_ranking,
    determine_counterfactual_public_status,
)
from myopia_twin.inference.constrained_fit import ConstrainedFitResult
from myopia_twin.inference.set_valued import SetValuedFitResult
from myopia_twin.io.patient_loader import NormalizedEyeVisit
from myopia_twin.io.regime_classifier import EyeRegimeClassification
from myopia_twin.synthetic.cohort import population_with_beta_c_library
from myopia_twin.report.fit_report import (
    build_set_valued_fit_result,
    combined_low_confidence_reasons,
    explicit_non_identifiability_causes,
    set_valued_fit_summary,
)

CounterfactualOutputStatus = Literal["supported", "low_confidence", "unsupported_for_individual_fit", "data_quality_blocked"]


def _round_float(value: float | None) -> float | None:
    if value is None:
        return None
    return round(value, 6)


def _empty_robust_result(reasons: tuple[str, ...]) -> dict[str, object]:
    return {
        "status": "abstain",
        "reasons": list(reasons),
        "maximal_scenarios": [],
        "incomparable_pair_count": 0,
    }


def _observed_data(history: tuple[NormalizedEyeVisit, ...]) -> list[dict[str, object]]:
    return [
        {
            "visit_index": item.visit_index,
            "age_years": _round_float(item.age_years),
            "months_from_baseline": _round_float(item.months_from_baseline),
            "axial_length_mm": _round_float(item.axial_length_mm),
            "spherical_equivalent_D": _round_float(item.spherical_equivalent_cycloplegic_D),
            "keratometry_D": _round_float(item.keratometry_D),
            "treatment_class": item.treatment.treatment_class,
            "adherence_effective": _round_float(item.treatment.adherence_effective),
            "cycloplegia_status": item.observational_metadata.refraction_context.cycloplegia_status,
            "refraction_class": item.observational_metadata.refraction_context.refraction_class,
            "observational_quality_flags": list(item.observational_metadata.derived_quality_flags),
            "environment_context": item.environment_context.to_json_dict(),
        }
        for item in history
    ]


def _last_observed_environment_context(history: tuple[NormalizedEyeVisit, ...]) -> dict[str, object] | None:
    if not history:
        return None
    return history[-1].environment_context.to_json_dict()


def _child_parameter_entries(fit_result: ConstrainedFitResult | None) -> list[dict[str, object]]:
    if fit_result is None:
        return []
    params = fit_result.fitted_params
    return [
        {
            "name": "mu0_mm_per_month",
            "value": _round_float(params.mu0_mm_per_month),
            "unit": "mm/month",
            "status": "fitted",
        },
        {
            "name": "q_eff_per_month",
            "value": _round_float(params.q_eff_per_month),
            "unit": "1/month",
            "status": "fitted" if params.q_eff_estimated else "fixed",
        },
        {
            "name": "xi_mm_per_month",
            "value": _round_float(params.response_gain_mm_per_month),
            "unit": "mm/month",
            "status": "fitted" if params.response_gain_estimated else "fixed",
        },
    ]


def _frozen_population_entries(beta_c_library_key: str) -> list[dict[str, object]]:
    _, population = population_with_beta_c_library(beta_c_library_key)
    return [
        {
            "name": "beta_c_library_key",
            "value": beta_c_library_key,
            "status": "frozen_population",
            "unit": "label",
        },
        {
            "name": "beta_C",
            "value": list(population.beta_C_signature),
            "status": "frozen_population",
            "unit": "dimensionless",
            "interpretation_guardrail": "relative_signature_only_not_absolute_clinical_efficacy",
            "absolute_clinical_efficacy_claim": False,
        },
        {
            "name": "beta_N",
            "value": list(population.beta_N_signature),
            "status": "frozen_population",
            "unit": "dimensionless",
            "interpretation_guardrail": "direct_optical_channel_not_structural_efficacy",
            "absolute_clinical_efficacy_claim": False,
        },
    ]


def _warning_block(
    *,
    classification: EyeRegimeClassification,
    fit_result: ConstrainedFitResult | None,
    set_valued_fit_result: SetValuedFitResult | None,
) -> dict[str, object]:
    provenance_warnings: list[str] = []
    if set_valued_fit_result is not None:
        provenance_warnings = list(set_valued_fit_result.provenance_warnings)
    elif fit_result is not None:
        provenance_warnings = list(fit_result.provenance_warnings)
    return {
        "identifiability_warnings": [] if fit_result is None else list(fit_result.identifiability_warnings),
        "provenance_warnings": provenance_warnings,
        "low_confidence_reasons": list(combined_low_confidence_reasons(classification, fit_result)),
        "non_identifiability_causes": explicit_non_identifiability_causes(classification, fit_result),
        "disclaimers": [
            "research_use_only_not_for_clinical_decision_making",
            "outputs_are_model_conditioned_not_causal_effect_estimates",
            "ranking_basis_is_axial_length_primary_with_SE_co_reported_only",
            "beta_C_is_a_relative_signature_not_absolute_clinical_efficacy",
            "orthokeratology_SE_can_include_a_direct_optical_or_corneal_component",
            "experimental_modalities_are_excluded_from_individualized_ranking_by_default",
        ],
    }


def determine_counterfactual_output_status(
    *,
    classification: EyeRegimeClassification,
    fit_result: ConstrainedFitResult | None,
    set_valued_fit_result: SetValuedFitResult | None,
    robust_ranking: RobustRankingResult | None,
) -> CounterfactualOutputStatus:
    reasons = set(getattr(classification, "confidence_flags", ()))
    if fit_result is not None:
        reasons.update(getattr(fit_result, "low_confidence_reasons", ()))
        reasons.update(getattr(fit_result, "provenance_warnings", ()))
    if set_valued_fit_result is not None:
        reasons.update(getattr(set_valued_fit_result, "low_confidence_reasons", ()))
        reasons.update(getattr(set_valued_fit_result, "provenance_warnings", ()))
    if classification.unsupported_reason is not None:
        reasons.add(classification.unsupported_reason)
    return determine_counterfactual_public_status(
        supported_for_individual_fit=classification.supported_for_individual_fit,
        regime=classification.regime,
        unsupported_reason=classification.unsupported_reason,
        fit_support_status=None if fit_result is None else fit_result.support_status,
        set_valued_support_status=(
            None if set_valued_fit_result is None else set_valued_fit_result.support_status
        ),
        robust_counterfactual_status=None if robust_ranking is None else robust_ranking.decision.status,
        has_best_child=bool(set_valued_fit_result is not None and set_valued_fit_result.best_child is not None),
        reasons=tuple(sorted(reasons)),
    )


def build_counterfactual_output_contract(
    *,
    patient_id: str,
    eye: str,
    observed_history: tuple[NormalizedEyeVisit, ...],
    classification: EyeRegimeClassification,
    fit_result: ConstrainedFitResult | None,
    beta_c_library_key: str = "class_agnostic_default",
    horizon_months: int = 12,
    set_valued_fit_result: SetValuedFitResult | None = None,
    admissible_objective_gap_ratio: float = 0.05,
    include_experimental_modalities: bool = False,
) -> dict[str, object]:
    if fit_result is not None and set_valued_fit_result is None:
        set_valued_fit_result = build_set_valued_fit_result(
            observed_history,
            classification,
            beta_c_library_key=beta_c_library_key,
            objective_gap_ratio=admissible_objective_gap_ratio,
        )

    scenarios = default_counterfactual_scenarios(
        include_experimental=include_experimental_modalities,
    )
    robust_ranking = None
    scenario_rows: list[dict[str, object]] = []
    ranking_rows: list[dict[str, object]] = []
    ranking_preview: list[str] = []

    if (
        classification.supported_for_individual_fit
        and fit_result is not None
        and set_valued_fit_result is not None
        and set_valued_fit_result.best_last_state is not None
        and set_valued_fit_result.best_child is not None
    ):
        robust_ranking = run_robust_counterfactual_ranking(
            set_valued_fit_result,
            horizon_months=horizon_months,
        )
        results = run_model_conditioned_counterfactuals(
            initial_state=set_valued_fit_result.best_last_state,
            baseline_age_years=set_valued_fit_result.last_visit_age_years,
            child=set_valued_fit_result.best_child,
            population=set_valued_fit_result.population,
            horizon_months=horizon_months,
            keratometry_D=set_valued_fit_result.last_visit_keratometry_D,
            scenarios=scenarios,
        )
        for scenario in scenarios:
            item = results[scenario.name]
            scenario_rows.append(
                {
                    "scenario_name": scenario.name,
                    "description": scenario.description,
                    "ranking_enabled": scenario.ranking_enabled,
                    "experimental": scenario.experimental,
                    "modality_class": scenario.modality_class,
                    "predicted_structural_effect": asdict(item.predicted_structural_effect),
                    "predicted_direct_optical_effect": asdict(item.predicted_direct_optical_effect),
                    "combined_output_projection": asdict(item.combined_output_projection),
                }
            )
        rankable = ranking_enabled_scenarios(scenarios)
        point_order = sorted(
            (results[item.name] for item in rankable),
            key=lambda item: (
                item.combined_output_projection.final_axial_length_mm,
                item.combined_output_projection.final_spherical_equivalent_D,
                item.scenario.name,
            ),
        )
        ranking_preview = [item.scenario.name for item in point_order]
        ranking_rows = [
            {
                "scenario_name": item.scenario.name,
                "rank_by_axial_length": index,
                "final_axial_length_mm": _round_float(item.combined_output_projection.final_axial_length_mm),
                "co_reported_spherical_equivalent_D": _round_float(
                    item.combined_output_projection.final_spherical_equivalent_D
                ),
            }
            for index, item in enumerate(point_order, start=1)
        ]

    status = determine_counterfactual_output_status(
        classification=classification,
        fit_result=fit_result,
        set_valued_fit_result=set_valued_fit_result,
        robust_ranking=robust_ranking,
    )
    individualized_ranking_emitted = can_emit_individual_ranking(
        final_status=status,
        regime=classification.regime,
        fit_support_status=None if fit_result is None else fit_result.support_status,
        set_valued_support_status=(
            None if set_valued_fit_result is None else set_valued_fit_result.support_status
        ),
        robust_counterfactual_status=None if robust_ranking is None else robust_ranking.decision.status,
        ranking_basis=COUNTERFACTUAL_OUTPUT_RANKING_BASIS,
    )

    return {
        "contract_version": "counterfactual-output-contract-v1",
        "output_scope": "model_conditioned_non_causal",
        "patient_id": patient_id,
        "eye": eye,
        "regime_detected": classification.regime,
        "status": status,
        "unsupported_reason": classification.unsupported_reason,
        "source_fit_contract_version": None if fit_result is None else "fit-result-v1",
        "source_observed_environment_context": _last_observed_environment_context(observed_history),
        "fit_support_status": None if fit_result is None else fit_result.support_status,
        "set_valued_support_status": None if set_valued_fit_result is None else set_valued_fit_result.support_status,
        "observed_data": _observed_data(observed_history),
        "fitted_or_fixed_parameters": {
            "child_level": _child_parameter_entries(fit_result),
            "frozen_population": _frozen_population_entries(beta_c_library_key),
        },
        "counterfactual_scenarios": scenario_rows,
        "ranking": {
            "basis": COUNTERFACTUAL_OUTPUT_RANKING_BASIS,
            "co_reported_secondary_output": "spherical_equivalent_secondary",
            "individualized_ranking_emitted": individualized_ranking_emitted,
            "ordered_scenarios": ranking_preview if individualized_ranking_emitted else [],
            "preview_order_not_for_individual_ranking": [] if individualized_ranking_emitted else ranking_preview,
            "ranked_rows": ranking_rows if individualized_ranking_emitted else [],
            "robust_counterfactual_status": (
                "abstain" if robust_ranking is None else robust_ranking.decision.status
            ),
            "robust_counterfactual_reasons": (
                []
                if robust_ranking is None
                else list(robust_ranking.decision.reasons)
            ),
            "excluded_from_default_ranking": [
                item.name for item in scenarios if not item.ranking_enabled
            ],
        },
        "warnings_and_disclaimers": _warning_block(
            classification=classification,
            fit_result=fit_result,
            set_valued_fit_result=set_valued_fit_result,
        ),
        "fit_summary": (
            None
            if set_valued_fit_result is None
            else set_valued_fit_summary(
                set_valued_fit_result,
                objective_gap_ratio=admissible_objective_gap_ratio,
            )
        ),
        "traceability": {
            "observed_data": "src/myopia_twin/reporting/output_contract.py::_observed_data",
            "source_observed_environment_context": "src/myopia_twin/io/patient_loader.py::normalize_patient_payload",
            "counterfactual_runner": "src/myopia_twin/counterfactual/runner.py::run_model_conditioned_counterfactuals",
            "set_valued_basis": "src/myopia_twin/inference/feasible_set.py::fit_feasible_set",
            "robust_ranking": "src/myopia_twin/analysis/robust_ranking.py::run_robust_counterfactual_ranking",
            "warnings_and_disclaimers": "src/myopia_twin/reporting/output_contract.py::_warning_block",
            "markdown_renderer": "src/myopia_twin/reporting/render_markdown.py::render_counterfactual_output_markdown",
        },
    }
