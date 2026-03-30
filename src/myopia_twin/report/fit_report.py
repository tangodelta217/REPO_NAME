from __future__ import annotations

from dataclasses import asdict

from myopia_twin.inference.constrained_fit import ConstrainedFitResult, ConstrainedFitVisit
from myopia_twin.inference.set_valued import SetValuedFitResult, fit_admissible_set
from myopia_twin.io.field_aliases import deprecated_aliases
from myopia_twin.io.patient_loader import NormalizedEyeVisit
from myopia_twin.io.regime_classifier import EyeRegimeClassification
from myopia_twin.governance.release_gates import determine_fit_public_status
from myopia_twin.model.minimal import (
    ChildParams,
    ControlVector,
    MinimalState,
    PopulationParams,
    canonical_step,
    initialize_state,
    observe_spherical_equivalent,
)
from myopia_twin.model.symbols import interval_month_start_ages, resolve_keratometry_D
from myopia_twin.synthetic.cohort import population_with_beta_c_library, treatment_to_control_vector

def _round_float(value: float | None) -> float | None:
    if value is None:
        return None
    return round(value, 6)


def _fit_support_dict(classification: EyeRegimeClassification) -> dict[str, object] | None:
    support = classification.fit_support_preview
    if support is None:
        return None
    return {
        "adherence_informative": support.adherence_informative,
        "has_orthokeratology": support.has_orthokeratology,
        "q_eff_supported": support.q_eff_supported,
        "regime": support.regime,
        "treatment_variation_informative": support.treatment_variation_informative,
        "visit_count": support.visit_count,
        "xi_supported": support.xi_supported,
    }


def _observed_data(history: tuple[NormalizedEyeVisit, ...]) -> list[dict[str, object]]:
    return [
        {
            "adherence_effective": _round_float(item.treatment.adherence_effective),
            "age_years": _round_float(item.age_years),
            "axial_length_mm": _round_float(item.axial_length_mm),
            "cycloplegia_status": item.observational_metadata.refraction_context.cycloplegia_status,
            "cycloplegia_flag": item.cycloplegia_flag,
            "environment_context": item.environment_context.to_json_dict(),
            "keratometry_D": _round_float(item.keratometry_D),
            "months_from_baseline": _round_float(item.months_from_baseline),
            "observational_quality_flags": list(item.observational_metadata.derived_quality_flags),
            "refraction_class": item.observational_metadata.refraction_context.refraction_class,
            "source_visit_index": item.source_visit_index,
            "spherical_equivalent_D": _round_float(item.spherical_equivalent_cycloplegic_D),
            "treatment_class": item.treatment.treatment_class,
            "visit_date": item.visit_date.isoformat(),
            "visit_index": item.visit_index,
        }
        for item in history
    ]


def _parameter_entry(
    name: str,
    value: object,
    unit: str,
    status_reason: str,
    source_module: str,
) -> dict[str, object]:
    payload_value = value
    if isinstance(value, float):
        payload_value = _round_float(value)
    if isinstance(value, tuple):
        payload_value = [_round_float(item) if isinstance(item, float) else item for item in value]
    entry = {
        "deprecated_aliases": list(deprecated_aliases("parameter_names", name)),
        "name": name,
        "source_module": source_module,
        "status_reason": status_reason,
        "unit": unit,
        "value": payload_value,
    }
    if not entry["deprecated_aliases"]:
        entry.pop("deprecated_aliases")
    return entry


def _fixed_population_entries(
    population: PopulationParams,
    beta_c_library_key: str,
) -> list[dict[str, object]]:
    return [
        _parameter_entry(
            "beta_c_library_key",
            beta_c_library_key,
            "label",
            "frozen_population_operating_point",
            "src/myopia_twin/population/frozen.py",
        ),
        _parameter_entry(
            "gamma_L_D_per_mm",
            population.gamma_L_D_per_mm,
            "D/mm",
            "frozen_population_operating_point",
            "src/myopia_twin/population/frozen.py",
        ),
        _parameter_entry(
            "rho_C",
            population.rho_C,
            "dimensionless",
            "frozen_population_operating_point",
            "src/myopia_twin/population/frozen.py",
        ),
        _parameter_entry(
            "rho_N",
            population.rho_N,
            "dimensionless",
            "frozen_population_operating_point",
            "src/myopia_twin/population/frozen.py",
        ),
        _parameter_entry(
            "lambda_mu_per_year",
            population.lambda_mu_per_year,
            "1/year",
            "frozen_population_operating_point",
            "src/myopia_twin/population/frozen.py",
        ),
        _parameter_entry(
            "kappa_N",
            population.optical_nuisance_scale_D,
            "D",
            "frozen_population_operating_point",
            "src/myopia_twin/population/frozen.py",
        ),
        _parameter_entry(
            "beta_C",
            population.beta_C_signature,
            "dimensionless",
            "frozen_population_operating_point",
            "src/myopia_twin/population/frozen.py",
        ),
        _parameter_entry(
            "beta_N",
            population.beta_N_signature,
            "dimensionless",
            "frozen_population_operating_point",
            "src/myopia_twin/population/frozen.py",
        ),
    ]


def _fixed_child_entries(
    result: ConstrainedFitResult,
) -> list[dict[str, object]]:
    entries: list[dict[str, object]] = []
    if not result.fitted_params.q_eff_estimated:
        entries.append(
            _parameter_entry(
                "q_eff_per_month",
                result.fitted_params.q_eff_per_month,
                "1/month",
                "fixed_due_to_regime_support_limits",
                "src/myopia_twin/inference/constrained_fit.py",
            )
        )
    if not result.fitted_params.response_gain_estimated:
        entries.append(
            _parameter_entry(
                "xi",
                result.fitted_params.response_gain_mm_per_month,
                "mm/month",
                "fixed_due_to_regime_support_limits",
                "src/myopia_twin/inference/constrained_fit.py",
            )
        )
    return entries


def explicit_non_identifiability_causes(
    classification: EyeRegimeClassification,
    fit_result: ConstrainedFitResult | None,
) -> list[str]:
    causes: list[str] = []
    if classification.unsupported_reason is not None:
        causes.append(classification.unsupported_reason)
    causes.extend(combined_low_confidence_reasons(classification, fit_result))
    if fit_result is not None:
        causes.extend(fit_result.identifiability_warnings)
    return sorted(set(causes))


def combined_low_confidence_reasons(
    classification: EyeRegimeClassification,
    fit_result: ConstrainedFitResult | None,
) -> tuple[str, ...]:
    if fit_result is None:
        return tuple(sorted(set(classification.confidence_flags)))
    return tuple(sorted(set(classification.confidence_flags).union(fit_result.low_confidence_reasons)))


def determine_fit_report_status(
    *,
    classification: EyeRegimeClassification,
    fit_result: ConstrainedFitResult | None,
    set_valued_fit_result: SetValuedFitResult | None,
) -> str:
    reasons = set(combined_low_confidence_reasons(classification, fit_result))
    if fit_result is not None:
        reasons.update(fit_result.provenance_warnings)
    if set_valued_fit_result is not None:
        reasons.update(set_valued_fit_result.provenance_warnings)
        reasons.update(set_valued_fit_result.low_confidence_reasons)
    if classification.unsupported_reason is not None:
        reasons.add(classification.unsupported_reason)
    return determine_fit_public_status(
        supported_for_individual_fit=classification.supported_for_individual_fit,
        regime=classification.regime,
        unsupported_reason=classification.unsupported_reason,
        fit_support_status=None if fit_result is None else fit_result.support_status,
        set_valued_support_status=(
            None if set_valued_fit_result is None else set_valued_fit_result.support_status
        ),
        reasons=tuple(sorted(reasons)),
    )


def _forecast_dict(result: ConstrainedFitResult | None) -> dict[str, object] | None:
    if result is None:
        return None
    return {
        "month_12": asdict(result.forecast_12_24_36m.month_12),
        "month_24": asdict(result.forecast_12_24_36m.month_24),
        "month_36": asdict(result.forecast_12_24_36m.month_36),
    }


def _fit_quality_dict(result: ConstrainedFitResult | None) -> dict[str, object] | None:
    if result is None:
        return None
    return asdict(result.fit_quality)


def _fit_disclaimers() -> list[str]:
    return [
        "research_use_only_not_for_clinical_decision_making",
        "population_layer_is_a_frozen_operating_point_not_an_external_normative_reference",
        "beta_C_is_relative_and_must_not_be_interpreted_as_absolute_clinical_efficacy",
        "orthokeratology_refractive_signal_can_include_a_direct_optical_channel",
        "warnings_and_low_confidence_reasons_are_part_of_the_result",
    ]


def _traceability() -> dict[str, str]:
    return {
        "observed_data_used": "src/myopia_twin/io/patient_loader.py::NormalizedPatientRecord.eye_history",
        "regime_detected": "src/myopia_twin/io/regime_classifier.py::classify_patient_regimes",
        "parameter_status": "src/myopia_twin/report/fit_report.py::build_fit_report",
        "fit_quality": "src/myopia_twin/inference/constrained_fit.py::fit_constrained_eye",
        "set_valued_fit_summary": "src/myopia_twin/inference/set_valued.py::fit_admissible_set",
        "identifiability_warnings": "src/myopia_twin/inference/confidence.py::identifiability_warnings",
        "low_confidence_reasons": "src/myopia_twin/report/fit_report.py::combined_low_confidence_reasons",
        "forecast_12_24_36m": "src/myopia_twin/inference/constrained_fit.py::fit_constrained_eye",
        "non_identifiability_causes": "src/myopia_twin/report/fit_report.py::explicit_non_identifiability_causes",
    }


def build_fitted_child_params(
    observed_visits: tuple[ConstrainedFitVisit, ...],
    fit_result: ConstrainedFitResult,
) -> ChildParams:
    return ChildParams(
        mu0_mm_per_month=fit_result.fitted_params.mu0_mm_per_month,
        q_eff_per_month=fit_result.fitted_params.q_eff_per_month,
        response_gain_mm_per_month=fit_result.fitted_params.response_gain_mm_per_month,
        age0_years=observed_visits[0].age_years,
    )


def build_set_valued_fit_result(
    observed_history: tuple[NormalizedEyeVisit, ...],
    classification: EyeRegimeClassification,
    *,
    beta_c_library_key: str = "class_agnostic_default",
    coarse_grid_points: int = 9,
    refine_grid_points: int = 7,
    objective_gap_ratio: float = 0.05,
) -> SetValuedFitResult | None:
    if not classification.supported_for_individual_fit or classification.regime not in {"C", "D"}:
        return None
    visits = tuple(
        item.to_constrained_fit_visit(include_observation_provenance=True)
        for item in observed_history
    )
    return fit_admissible_set(
        regime=classification.regime,
        visits=visits,
        beta_c_library_key=beta_c_library_key,
        coarse_grid_points=coarse_grid_points,
        refine_grid_points=refine_grid_points,
        objective_gap_ratio=objective_gap_ratio,
    )


def _interval_dict(interval: object | None) -> dict[str, object] | None:
    if interval is None:
        return None
    return {
        "lower": _round_float(interval.lower),
        "upper": _round_float(interval.upper),
        "width": _round_float(interval.width),
    }


def set_valued_fit_summary(
    result: SetValuedFitResult | None,
    *,
    objective_gap_ratio: float,
) -> dict[str, object] | None:
    if result is None:
        return None
    return {
        "objective_gap_ratio": _round_float(objective_gap_ratio),
        "best_objective_value": _round_float(result.best_objective_value),
        "admissible_member_count": len(result.admissible_members),
        "admissible_theta": {
            "mu0_mm_per_month": _interval_dict(result.admissible_theta.mu0_mm_per_month),
            "q_eff_per_month": _interval_dict(result.admissible_theta.q_eff_per_month),
            "response_gain_mm_per_month": _interval_dict(result.admissible_theta.response_gain_mm_per_month),
        },
        "profile_diagnostics": {
            "q_eff_profile_gap_ratio": _round_float(result.profile_diagnostics.q_eff_profile_gap_ratio),
            "response_gain_profile_gap_ratio": _round_float(
                result.profile_diagnostics.response_gain_profile_gap_ratio
            ),
        },
        "low_confidence_reasons": list(result.low_confidence_reasons),
        "last_visit_age_years": _round_float(result.last_visit_age_years),
        "last_visit_keratometry_D": _round_float(result.last_visit_keratometry_D),
    }


def admissible_set_audit_fieldnames() -> list[str]:
    return [
        "patient_id",
        "eye",
        "regime",
        "admissible_member_index",
        "admissible_member_count",
        "objective_value",
        "relative_objective_gap",
        "mu0_mm_per_month",
        "q_eff_per_month",
        "response_gain_mm_per_month",
        "horizon_months",
        "axial_length_mm",
        "spherical_equivalent_D",
        "inhibition_mm_per_month",
        "refractive_offset_D",
    ]


def admissible_set_audit_rows(
    *,
    patient_id: str,
    eye: str,
    result: SetValuedFitResult | None,
) -> tuple[dict[str, object], ...]:
    if result is None:
        return ()

    rows: list[dict[str, object]] = []
    member_count = len(result.admissible_members)
    for member_index, member in enumerate(result.admissible_members, start=1):
        rows.append(
            {
                "patient_id": patient_id,
                "eye": eye,
                "regime": result.regime,
                "admissible_member_index": member_index,
                "admissible_member_count": member_count,
                "objective_value": _round_float(member.objective_value),
                "relative_objective_gap": _round_float(member.relative_objective_gap),
                "mu0_mm_per_month": _round_float(member.child.mu0_mm_per_month),
                "q_eff_per_month": _round_float(member.child.q_eff_per_month),
                "response_gain_mm_per_month": _round_float(member.child.response_gain_mm_per_month),
                "horizon_months": 0,
                "axial_length_mm": _round_float(member.last_state.axial_length_mm),
                "spherical_equivalent_D": _round_float(
                    observe_spherical_equivalent(member.last_state, result.population)
                ),
                "inhibition_mm_per_month": _round_float(member.last_state.inhibition_mm_per_month),
                "refractive_offset_D": _round_float(member.last_state.refractive_offset_D),
            }
        )
        for forecast in (
            member.forecast_12_24_36m.month_12,
            member.forecast_12_24_36m.month_24,
            member.forecast_12_24_36m.month_36,
        ):
            rows.append(
                {
                    "patient_id": patient_id,
                    "eye": eye,
                    "regime": result.regime,
                    "admissible_member_index": member_index,
                    "admissible_member_count": member_count,
                    "objective_value": _round_float(member.objective_value),
                    "relative_objective_gap": _round_float(member.relative_objective_gap),
                    "mu0_mm_per_month": _round_float(member.child.mu0_mm_per_month),
                    "q_eff_per_month": _round_float(member.child.q_eff_per_month),
                    "response_gain_mm_per_month": _round_float(member.child.response_gain_mm_per_month),
                    "horizon_months": forecast.horizon_months,
                    "axial_length_mm": _round_float(forecast.axial_length_mm),
                    "spherical_equivalent_D": _round_float(forecast.spherical_equivalent_D),
                    "inhibition_mm_per_month": None,
                    "refractive_offset_D": None,
                }
            )
    return tuple(rows)


def _control_for_visit(
    visit: ConstrainedFitVisit,
    regime: str,
    adherence_informative: bool,
) -> ControlVector:
    if regime == "C":
        return ControlVector()
    adherence = visit.adherence_effective
    if adherence is None:
        adherence = 1.0
    if not adherence_informative and visit.treatment_class != "observation":
        adherence = 1.0
    return treatment_to_control_vector(visit.treatment_class, adherence)


def reconstruct_fitted_trajectory(
    regime: str,
    observed_visits: tuple[ConstrainedFitVisit, ...],
    fit_result: ConstrainedFitResult,
    beta_c_library_key: str = "class_agnostic_default",
) -> tuple[tuple[MinimalState, ...], ChildParams, PopulationParams]:
    _, population = population_with_beta_c_library(beta_c_library_key)
    from myopia_twin.inference.confidence import determine_fit_support

    fit_support = determine_fit_support(regime=regime, visits=observed_visits, population=population)
    child = build_fitted_child_params(observed_visits, fit_result)
    baseline = observed_visits[0]
    state = initialize_state(
        age_years=baseline.age_years,
        spherical_equivalent_D=baseline.spherical_equivalent_D,
        baseline_axial_length_mm=baseline.axial_length_mm,
        keratometry_D=resolve_keratometry_D(
            observed_keratometry_D=baseline.keratometry_D,
            reference_keratometry_D=population.reference.keratometry_reference_D,
        ),
        child=child,
        population=population,
        control=_control_for_visit(baseline, regime, fit_support.adherence_informative),
    )
    states = [state]
    for current_visit, next_visit in zip(observed_visits, observed_visits[1:]):
        control = _control_for_visit(current_visit, regime, fit_support.adherence_informative)
        keratometry_D = resolve_keratometry_D(
            observed_keratometry_D=current_visit.keratometry_D,
            reference_keratometry_D=population.reference.keratometry_reference_D,
        )
        step_ages = interval_month_start_ages(current_visit.age_years, next_visit.age_years)
        if len(step_ages) < 1:
            raise ValueError("observed visits must be at least one month apart for trajectory reconstruction")
        for current_age_years in step_ages:
            state = canonical_step(
                state=state,
                control=control,
                age_years=current_age_years,
                keratometry_D=keratometry_D,
                child=child,
                population=population,
            )
        states.append(state)
    return tuple(states), child, population


def build_fit_report(
    patient_id: str,
    eye: str,
    observed_history: tuple[NormalizedEyeVisit, ...],
    classification: EyeRegimeClassification,
    fit_result: ConstrainedFitResult | None,
    beta_c_library_key: str = "class_agnostic_default",
    set_valued_fit_result: SetValuedFitResult | None = None,
    admissible_objective_gap_ratio: float = 0.05,
) -> dict[str, object]:
    _, population = population_with_beta_c_library(beta_c_library_key)
    if fit_result is not None and set_valued_fit_result is None:
        set_valued_fit_result = build_set_valued_fit_result(
            observed_history,
            classification,
            beta_c_library_key=beta_c_library_key,
            objective_gap_ratio=admissible_objective_gap_ratio,
        )
    anchored = []
    fitted = []
    fixed = _fixed_population_entries(population, beta_c_library_key)
    if fit_result is not None:
        anchored.extend(
            [
                _parameter_entry(
                    "axial_length_mm_0",
                    fit_result.fitted_params.axial_length_mm_0,
                    "mm",
                    "anchored_from_baseline_observation",
                    "src/myopia_twin/inference/constrained_fit.py",
                ),
                _parameter_entry(
                    "non_axial_offset_D_0",
                    fit_result.fitted_params.non_axial_offset_D_0,
                    "D",
                    "derived_from_baseline_observation",
                    "src/myopia_twin/inference/constrained_fit.py",
                ),
            ]
        )
        fitted.append(
            _parameter_entry(
                "mu0_mm_per_month",
                fit_result.fitted_params.mu0_mm_per_month,
                "mm/month",
                fit_result.fitted_params.drive_parameter_kind,
                "src/myopia_twin/inference/constrained_fit.py",
            )
        )
        if fit_result.fitted_params.q_eff_estimated:
            fitted.append(
                _parameter_entry(
                    "q_eff_per_month",
                    fit_result.fitted_params.q_eff_per_month,
                    "1/month",
                    "estimated_under_regime_support",
                    "src/myopia_twin/inference/constrained_fit.py",
                )
            )
        if fit_result.fitted_params.response_gain_estimated:
            fitted.append(
                _parameter_entry(
                    "xi",
                    fit_result.fitted_params.response_gain_mm_per_month,
                    "mm/month",
                    "estimated_under_informative_treatment_variation",
                    "src/myopia_twin/inference/constrained_fit.py",
                )
            )
        fixed.extend(_fixed_child_entries(fit_result))

    return {
        "contract_version": "fit-result-v1",
        "disclaimers": _fit_disclaimers(),
        "eye": eye,
        "fit_quality": _fit_quality_dict(fit_result),
        "fit_support_status": None if fit_result is None else fit_result.support_status,
        "fit_support": _fit_support_dict(classification),
        "forecast_12_24_36m": _forecast_dict(fit_result),
        "identifiability_warnings": [] if fit_result is None else list(fit_result.identifiability_warnings),
        "low_confidence_reasons": list(combined_low_confidence_reasons(classification, fit_result)),
        "non_identifiability_causes": explicit_non_identifiability_causes(classification, fit_result),
        "observed_data_used": _observed_data(observed_history),
        "parameter_status": {
            "anchored_from_observation": anchored,
            "fitted": fitted,
            "fixed": fixed,
        },
        "patient_id": patient_id,
        "regime_detected": classification.regime,
        "set_valued_support_status": None if set_valued_fit_result is None else set_valued_fit_result.support_status,
        "set_valued_fit_summary": set_valued_fit_summary(
            set_valued_fit_result,
            objective_gap_ratio=admissible_objective_gap_ratio,
        ),
        "status": determine_fit_report_status(
            classification=classification,
            fit_result=fit_result,
            set_valued_fit_result=set_valued_fit_result,
        ),
        "traceability": _traceability(),
        "unsupported_reason": classification.unsupported_reason,
    }


def render_fit_report_markdown(report: dict[str, object]) -> str:
    lines = [
        "# Fit Report",
        "",
        f"- patient_id: `{report['patient_id']}`",
        f"- eye: `{report['eye']}`",
        f"- status: `{report['status']}`",
        f"- fit_support_status: `{report['fit_support_status']}`",
        f"- set_valued_support_status: `{report['set_valued_support_status']}`",
        f"- regime_detected: `{report['regime_detected']}`",
        f"- unsupported_reason: `{report['unsupported_reason']}`",
        "",
        "## Observed Data Used",
    ]
    for item in report["observed_data_used"]:
        lines.append(
            f"- visit {item['visit_index']} ({item['visit_date']}): AL={item['axial_length_mm']}, SE={item['spherical_equivalent_D']}, K={item['keratometry_D']}, tx={item['treatment_class']}"
        )
    lines.extend(
        [
            "",
            "## Parameter Status",
            f"- anchored_from_observation: {len(report['parameter_status']['anchored_from_observation'])}",
            f"- fitted: {len(report['parameter_status']['fitted'])}",
            f"- fixed: {len(report['parameter_status']['fixed'])}",
            "",
            "## Set-Valued Summary",
            (
                "- admissible_member_count: "
                f"{report['set_valued_fit_summary']['admissible_member_count']}"
                if report["set_valued_fit_summary"] is not None
                else "- admissible_member_count: none"
            ),
            (
                "- objective_gap_ratio: "
                f"{report['set_valued_fit_summary']['objective_gap_ratio']}"
                if report["set_valued_fit_summary"] is not None
                else "- objective_gap_ratio: none"
            ),
            "",
            "## Warnings",
            f"- identifiability_warnings: {', '.join(report['identifiability_warnings']) or 'none'}",
            f"- low_confidence_reasons: {', '.join(report['low_confidence_reasons']) or 'none'}",
            f"- non_identifiability_causes: {', '.join(report['non_identifiability_causes']) or 'none'}",
            "",
            "## Disclaimers",
        ]
    )
    for item in report["disclaimers"]:
        lines.append(f"- {item}")
    return "\n".join(lines) + "\n"
