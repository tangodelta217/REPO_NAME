from __future__ import annotations

from dataclasses import dataclass
from statistics import fmean

from myopia_twin.analysis.robust_ranking import (
    RobustCounterfactualBasis,
    run_robust_counterfactual_ranking_from_basis,
)
from myopia_twin.experiments.counterfactual import pairwise_ranking_agreement, run_counterfactual_scenarios
from myopia_twin.inference.confidence import determine_fit_support
from myopia_twin.inference.constrained_fit import fit_constrained_eye
from myopia_twin.inference.set_valued import SetValuedFitResult, fit_admissible_set
from myopia_twin.io.patient_loader import (
    NormalizedPatientRecord,
    build_constrained_fit_visits,
    build_provenance_aware_constrained_fit_visits,
)
from myopia_twin.io.regime_classifier import classify_patient_regimes
from myopia_twin.model.minimal import ControlVector, canonical_step
from myopia_twin.model.symbols import interval_month_start_ages, resolve_keratometry_D
from myopia_twin.paper2.observed_treatment_replay import ReplayWindow, build_observed_treatment_replay_windows
from myopia_twin.paper2.treatment_provenance import TreatmentProvenanceOutputs, derive_treatment_provenance
from myopia_twin.report.fit_report import combined_low_confidence_reasons, reconstruct_fitted_trajectory
from myopia_twin.synthetic.cohort import treatment_to_control_vector

_TRACKS = ("primary_D", "sensitivity_only")
_DEVICE_STRATA = ("same_device", "harmonized_device", "mixed_unharmonized")
_BLOCK_REASON_FIELDNAMES = [
    "replay_window_id",
    "patient_id",
    "eye",
    "regime",
    "horizon_months",
    "analysis_track",
    "device_stratum",
    "cycloplegia_stratum",
    "ortho_k_stratum",
    "observed_treatment_strategy",
    "training_cut",
    "evaluation_cut",
    "switch_pattern",
    "adherence_pattern",
    "replay_eligibility_status",
    "ranking_case_status",
    "ranking_stability",
    "unsupported_counterfactual",
    "prior_dominated_signal",
    "adherence_ambiguous",
    "insufficient_switching_information",
    "confounding_sensitive",
    "no_evaluable_counterfactual_window",
    "reason_codes",
    "robust_interpretability_status",
    "replay_robust_status",
    "evaluation_robust_status",
    "replay_robust_reasons",
    "evaluation_robust_reasons",
    "replay_robust_maximal_scenarios",
    "evaluation_robust_maximal_scenarios",
    "replay_ranking_order",
    "evaluation_ranking_order",
]


@dataclass(frozen=True)
class RankingCaseResult:
    replay_window_id: str
    patient_id: str
    eye: str
    regime: str
    horizon_months: int
    analysis_track: str
    device_stratum: str
    cycloplegia_stratum: str
    ortho_k_stratum: str
    observed_treatment_strategy: str
    training_cut: str
    evaluation_cut: str
    switch_pattern: str
    adherence_pattern: str
    replay_eligibility_status: str
    ranking_case_status: str
    ranking_stability: float | None
    unsupported_counterfactual: bool
    prior_dominated_signal: bool
    adherence_ambiguous: bool
    insufficient_switching_information: bool
    confounding_sensitive: bool
    no_evaluable_counterfactual_window: bool
    reason_codes: tuple[str, ...]
    robust_interpretability_status: str
    replay_robust_status: str
    evaluation_robust_status: str
    replay_robust_reasons: tuple[str, ...]
    evaluation_robust_reasons: tuple[str, ...]
    replay_robust_maximal_scenarios: tuple[str, ...]
    evaluation_robust_maximal_scenarios: tuple[str, ...]
    replay_ranking_order: tuple[str, ...]
    evaluation_ranking_order: tuple[str, ...]

    def to_row(self) -> dict[str, object]:
        return {
            "adherence_ambiguous": self.adherence_ambiguous,
            "adherence_pattern": self.adherence_pattern,
            "analysis_track": self.analysis_track,
            "confounding_sensitive": self.confounding_sensitive,
            "cycloplegia_stratum": self.cycloplegia_stratum,
            "device_stratum": self.device_stratum,
            "evaluation_cut": self.evaluation_cut,
            "evaluation_ranking_order": ";".join(self.evaluation_ranking_order),
            "eye": self.eye,
            "horizon_months": self.horizon_months,
            "insufficient_switching_information": self.insufficient_switching_information,
            "no_evaluable_counterfactual_window": self.no_evaluable_counterfactual_window,
            "observed_treatment_strategy": self.observed_treatment_strategy,
            "ortho_k_stratum": self.ortho_k_stratum,
            "patient_id": self.patient_id,
            "prior_dominated_signal": self.prior_dominated_signal,
            "ranking_case_status": self.ranking_case_status,
            "ranking_stability": None if self.ranking_stability is None else round(self.ranking_stability, 6),
            "reason_codes": ";".join(self.reason_codes),
            "regime": self.regime,
            "robust_interpretability_status": self.robust_interpretability_status,
            "replay_robust_maximal_scenarios": ";".join(self.replay_robust_maximal_scenarios),
            "replay_robust_reasons": ";".join(self.replay_robust_reasons),
            "replay_robust_status": self.replay_robust_status,
            "replay_eligibility_status": self.replay_eligibility_status,
            "replay_ranking_order": ";".join(self.replay_ranking_order),
            "replay_window_id": self.replay_window_id,
            "switch_pattern": self.switch_pattern,
            "training_cut": self.training_cut,
            "unsupported_counterfactual": self.unsupported_counterfactual,
            "evaluation_robust_maximal_scenarios": ";".join(self.evaluation_robust_maximal_scenarios),
            "evaluation_robust_reasons": ";".join(self.evaluation_robust_reasons),
            "evaluation_robust_status": self.evaluation_robust_status,
        }


@dataclass(frozen=True)
class RankingAnalysisOutputs:
    treatment_provenance_manifest: dict[str, object]
    replay_window_rows: tuple[dict[str, object], ...]
    ranking_table_rows: tuple[dict[str, object], ...]
    ranking_block_reason_rows: tuple[dict[str, object], ...]


def _subset_record(record: NormalizedPatientRecord, last_visit_index: int) -> NormalizedPatientRecord:
    subset_visits = tuple(visit for visit in record.visits if visit.visit_index <= last_visit_index)
    available_eyes = tuple(
        eye
        for eye in record.available_eyes
        if any(measurement.eye == eye for visit in subset_visits for measurement in visit.eyes)
    )
    return NormalizedPatientRecord(
        patient_id=record.patient_id,
        date_of_birth=record.date_of_birth,
        sex=record.sex,
        ethnicity_bucket=record.ethnicity_bucket,
        parental_myopia_count=record.parental_myopia_count,
        visits=subset_visits,
        available_eyes=available_eyes,
        normalization_flags=record.normalization_flags,
        source_path=record.source_path,
    )


def _context_lookup(provenance_outputs: TreatmentProvenanceOutputs):
    return {context.patient_id: context for context in provenance_outputs.patient_contexts}


def _control_for_visit(visit, regime: str, adherence_informative: bool) -> ControlVector:
    if regime == "C":
        return ControlVector()
    adherence = visit.adherence_effective
    if adherence is None:
        adherence = 1.0
    if not adherence_informative and visit.treatment_class != "observation":
        adherence = 1.0
    return treatment_to_control_vector(visit.treatment_class, adherence)


def _rollout_observed_replay(
    *,
    regime: str,
    record: NormalizedPatientRecord,
    eye: str,
    training_end_visit_index: int,
    evaluation_end_visit_index: int,
):
    training_record = _subset_record(record, training_end_visit_index)
    training_history = training_record.eye_history(eye)
    fit_visits = build_constrained_fit_visits(training_record, eye)
    fit_result = fit_constrained_eye(regime=regime, visits=fit_visits)
    states, child, population = reconstruct_fitted_trajectory(
        regime=regime,
        observed_visits=fit_visits,
        fit_result=fit_result,
    )
    support = determine_fit_support(regime=regime, visits=fit_visits, population=population)
    full_history = record.eye_history(eye)
    future_history = full_history[training_end_visit_index : evaluation_end_visit_index + 1]
    state = states[-1]
    for current_visit, next_visit in zip(future_history, future_history[1:]):
        current_fit_visit = current_visit.to_constrained_fit_visit()
        control = _control_for_visit(current_fit_visit, regime, support.adherence_informative)
        keratometry = resolve_keratometry_D(
            observed_keratometry_D=current_fit_visit.keratometry_D,
            reference_keratometry_D=population.reference.keratometry_reference_D,
        )
        step_ages = interval_month_start_ages(current_visit.age_years, next_visit.age_years)
        if len(step_ages) < 1:
            raise ValueError("observed replay requires at least one month between visits")
        for age_years in step_ages:
            state = canonical_step(
                state=state,
                control=control,
                age_years=age_years,
                keratometry_D=keratometry,
                child=child,
                population=population,
            )
    return state, child, population, fit_result


def _evaluation_fit_state(
    *,
    regime: str,
    record: NormalizedPatientRecord,
    eye: str,
    evaluation_end_visit_index: int,
):
    evaluation_record = _subset_record(record, evaluation_end_visit_index)
    fit_visits = build_constrained_fit_visits(evaluation_record, eye)
    fit_result = fit_constrained_eye(regime=regime, visits=fit_visits)
    states, child, population = reconstruct_fitted_trajectory(
        regime=regime,
        observed_visits=fit_visits,
        fit_result=fit_result,
    )
    return states[-1], child, population, fit_result


def _fit_admissible_state(
    *,
    regime: str,
    record: NormalizedPatientRecord,
    eye: str,
) -> SetValuedFitResult:
    return fit_admissible_set(
        regime=regime,
        visits=build_provenance_aware_constrained_fit_visits(record, eye),
    )


def _rollout_replay_basis(
    *,
    regime: str,
    record: NormalizedPatientRecord,
    eye: str,
    training_end_visit_index: int,
    evaluation_end_visit_index: int,
    fit_result: SetValuedFitResult,
) -> tuple[RobustCounterfactualBasis, ...]:
    full_history = record.eye_history(eye)
    future_history = full_history[training_end_visit_index : evaluation_end_visit_index + 1]
    basis: list[RobustCounterfactualBasis] = []
    for member in fit_result.admissible_members:
        state = member.last_state
        for current_visit, next_visit in zip(future_history, future_history[1:]):
            current_fit_visit = current_visit.to_constrained_fit_visit()
            control = _control_for_visit(current_fit_visit, regime, fit_result.support)
            keratometry = resolve_keratometry_D(
                observed_keratometry_D=current_fit_visit.keratometry_D,
                reference_keratometry_D=fit_result.population.reference.keratometry_reference_D,
            )
            step_ages = interval_month_start_ages(current_visit.age_years, next_visit.age_years)
            if len(step_ages) < 1:
                raise ValueError("observed replay requires at least one month between visits")
            for age_years in step_ages:
                state = canonical_step(
                    state=state,
                    control=control,
                    age_years=age_years,
                    keratometry_D=keratometry,
                    child=member.child,
                    population=fit_result.population,
                )
        basis.append(
            RobustCounterfactualBasis(
                child=member.child,
                last_state=state,
            )
        )
    return tuple(basis)


def _combined_robust_status(*statuses: str) -> str:
    if "abstain" in statuses:
        return "abstain"
    if "gray_zone" in statuses:
        return "gray_zone"
    if statuses and all(status == "evaluable" for status in statuses):
        return "evaluable"
    return "not_run"


def _prior_dominated_signal(classification, fit_result) -> bool:
    low_conf = set(combined_low_confidence_reasons(classification, fit_result))
    if classification.regime != "D":
        return True
    preview = classification.fit_support_preview
    if preview is None or not preview.xi_supported:
        return True
    return bool(
        {
            "adherence_not_informative",
            "flat_profile_xi",
            "orthokeratology_with_fixed_response_gain",
            "xi_fixed_due_to_uninformative_treatment",
            "xi_not_supported_without_informative_adherence",
            "xi_not_supported_without_treatment_variation",
        }.intersection(low_conf)
    )


def _confounding_sensitive(window: ReplayWindow) -> bool:
    if window.replay_eligibility_status == "blocked_no_evaluable_counterfactual_window":
        return False
    return window.observed_treatment_strategy != "observation_only"


def _case_result(
    window: ReplayWindow,
    provenance_outputs: TreatmentProvenanceOutputs,
) -> RankingCaseResult:
    adherence_ambiguous = window.adherence_pattern not in {"known", "not_applicable"}
    insufficient_switching_information = window.regime == "D" and window.switch_pattern in {
        "stable_active",
        "stable_observation",
    }
    confounding_sensitive = _confounding_sensitive(window)
    if window.replay_eligibility_status != "replay_eligible":
        return RankingCaseResult(
            replay_window_id=window.replay_window_id,
            patient_id=window.patient_id,
            eye=window.eye,
            regime=window.regime,
            horizon_months=window.horizon_months,
            analysis_track=window.analysis_track,
            device_stratum=window.device_stratum,
            cycloplegia_stratum=window.cycloplegia_stratum,
            ortho_k_stratum=window.ortho_k_stratum,
            observed_treatment_strategy=window.observed_treatment_strategy,
            training_cut=window.training_cut,
            evaluation_cut=window.evaluation_cut,
            switch_pattern=window.switch_pattern,
            adherence_pattern=window.adherence_pattern,
            replay_eligibility_status=window.replay_eligibility_status,
            ranking_case_status="blocked",
            ranking_stability=None,
            unsupported_counterfactual=window.replay_eligibility_status in {
                "blocked_training_fit_unsupported",
                "blocked_evaluation_fit_unsupported",
            },
            prior_dominated_signal=window.analysis_track == "sensitivity_only" and window.regime == "D",
            adherence_ambiguous=adherence_ambiguous,
            insufficient_switching_information=insufficient_switching_information,
            confounding_sensitive=confounding_sensitive,
            no_evaluable_counterfactual_window=window.replay_eligibility_status == "blocked_no_evaluable_counterfactual_window",
            reason_codes=window.reason_codes,
            robust_interpretability_status="not_run",
            replay_robust_status="not_run",
            evaluation_robust_status="not_run",
            replay_robust_reasons=(),
            evaluation_robust_reasons=(),
            replay_robust_maximal_scenarios=(),
            evaluation_robust_maximal_scenarios=(),
            replay_ranking_order=(),
            evaluation_ranking_order=(),
        )

    context = _context_lookup(provenance_outputs)[window.patient_id]
    training_record = _subset_record(context.record, int(window.training_end_visit_index))
    evaluation_record = _subset_record(context.record, int(window.evaluation_end_visit_index))
    training_classification = classify_patient_regimes(training_record)
    evaluation_classification = classify_patient_regimes(evaluation_record)
    train_eye = next(item for item in training_classification.eyes if item.eye == window.eye)
    eval_eye = next(item for item in evaluation_classification.eyes if item.eye == window.eye)

    try:
        training_set_result = _fit_admissible_state(
            regime=window.regime,
            record=training_record,
            eye=window.eye,
        )
        replay_basis = _rollout_replay_basis(
            regime=window.regime,
            record=context.record,
            eye=window.eye,
            training_end_visit_index=int(window.training_end_visit_index),
            evaluation_end_visit_index=int(window.evaluation_end_visit_index),
            fit_result=training_set_result,
        )
        evaluation_set_result = _fit_admissible_state(
            regime=window.regime,
            record=evaluation_record,
            eye=window.eye,
        )
        replay_state, replay_child, replay_population, training_fit_result = _rollout_observed_replay(
            regime=window.regime,
            record=context.record,
            eye=window.eye,
            training_end_visit_index=int(window.training_end_visit_index),
            evaluation_end_visit_index=int(window.evaluation_end_visit_index),
        )
        evaluation_state, evaluation_child, evaluation_population, evaluation_fit_result = _evaluation_fit_state(
            regime=window.regime,
            record=context.record,
            eye=window.eye,
            evaluation_end_visit_index=int(window.evaluation_end_visit_index),
        )
        evaluation_history = evaluation_record.eye_history(window.eye)
        evaluation_age_years = evaluation_history[-1].age_years
        evaluation_keratometry = evaluation_history[-1].keratometry_D
        replay_robust = run_robust_counterfactual_ranking_from_basis(
            basis=replay_basis,
            population=training_set_result.population,
            baseline_age_years=evaluation_age_years,
            keratometry_D=resolve_keratometry_D(
                observed_keratometry_D=evaluation_keratometry,
                reference_keratometry_D=training_set_result.population.reference.keratometry_reference_D,
            ),
            base_low_confidence_reasons=training_set_result.low_confidence_reasons,
            admissible_member_count=len(replay_basis),
            horizon_months=window.horizon_months,
        )
        evaluation_robust = run_robust_counterfactual_ranking_from_basis(
            basis=tuple(
                RobustCounterfactualBasis(
                    child=member.child,
                    last_state=member.last_state,
                )
                for member in evaluation_set_result.admissible_members
            ),
            population=evaluation_set_result.population,
            baseline_age_years=evaluation_set_result.last_visit_age_years,
            keratometry_D=evaluation_set_result.last_visit_keratometry_D,
            base_low_confidence_reasons=evaluation_set_result.low_confidence_reasons,
            admissible_member_count=len(evaluation_set_result.admissible_members),
            horizon_months=window.horizon_months,
        )
        replay_counterfactuals = run_counterfactual_scenarios(
            initial_state=replay_state,
            baseline_age_years=evaluation_age_years,
            child=replay_child,
            population=replay_population,
            horizon_months=window.horizon_months,
            keratometry_D=evaluation_keratometry,
        )
        evaluation_counterfactuals = run_counterfactual_scenarios(
            initial_state=evaluation_state,
            baseline_age_years=evaluation_age_years,
            child=evaluation_child,
            population=evaluation_population,
            horizon_months=window.horizon_months,
            keratometry_D=evaluation_keratometry,
        )
        stability = pairwise_ranking_agreement(replay_counterfactuals, evaluation_counterfactuals)
        prior_dominated = _prior_dominated_signal(train_eye, training_fit_result) or _prior_dominated_signal(
            eval_eye,
            evaluation_fit_result,
        )
        robust_interpretability_status = _combined_robust_status(
            replay_robust.decision.status,
            evaluation_robust.decision.status,
        )
        return RankingCaseResult(
            replay_window_id=window.replay_window_id,
            patient_id=window.patient_id,
            eye=window.eye,
            regime=window.regime,
            horizon_months=window.horizon_months,
            analysis_track=window.analysis_track,
            device_stratum=window.device_stratum,
            cycloplegia_stratum=window.cycloplegia_stratum,
            ortho_k_stratum=window.ortho_k_stratum,
            observed_treatment_strategy=window.observed_treatment_strategy,
            training_cut=window.training_cut,
            evaluation_cut=window.evaluation_cut,
            switch_pattern=window.switch_pattern,
            adherence_pattern=window.adherence_pattern,
            replay_eligibility_status=window.replay_eligibility_status,
            ranking_case_status="evaluable",
            ranking_stability=stability,
            unsupported_counterfactual=False,
            prior_dominated_signal=prior_dominated,
            adherence_ambiguous=adherence_ambiguous,
            insufficient_switching_information=insufficient_switching_information,
            confounding_sensitive=confounding_sensitive,
            no_evaluable_counterfactual_window=False,
            reason_codes=window.reason_codes,
            robust_interpretability_status=robust_interpretability_status,
            replay_robust_status=replay_robust.decision.status,
            evaluation_robust_status=evaluation_robust.decision.status,
            replay_robust_reasons=replay_robust.decision.reasons,
            evaluation_robust_reasons=evaluation_robust.decision.reasons,
            replay_robust_maximal_scenarios=replay_robust.decision.maximal_scenarios,
            evaluation_robust_maximal_scenarios=evaluation_robust.decision.maximal_scenarios,
            replay_ranking_order=tuple(
                item.scenario.name
                for item in sorted(
                    replay_counterfactuals.values(),
                    key=lambda item: (item.final_axial_length_mm, item.final_spherical_equivalent_D, item.scenario.name),
                )
            ),
            evaluation_ranking_order=tuple(
                item.scenario.name
                for item in sorted(
                    evaluation_counterfactuals.values(),
                    key=lambda item: (item.final_axial_length_mm, item.final_spherical_equivalent_D, item.scenario.name),
                )
            ),
        )
    except Exception as exc:
        return RankingCaseResult(
            replay_window_id=window.replay_window_id,
            patient_id=window.patient_id,
            eye=window.eye,
            regime=window.regime,
            horizon_months=window.horizon_months,
            analysis_track=window.analysis_track,
            device_stratum=window.device_stratum,
            cycloplegia_stratum=window.cycloplegia_stratum,
            ortho_k_stratum=window.ortho_k_stratum,
            observed_treatment_strategy=window.observed_treatment_strategy,
            training_cut=window.training_cut,
            evaluation_cut=window.evaluation_cut,
            switch_pattern=window.switch_pattern,
            adherence_pattern=window.adherence_pattern,
            replay_eligibility_status=window.replay_eligibility_status,
            ranking_case_status="blocked",
            ranking_stability=None,
            unsupported_counterfactual=True,
            prior_dominated_signal=True,
            adherence_ambiguous=adherence_ambiguous,
            insufficient_switching_information=insufficient_switching_information,
            confounding_sensitive=confounding_sensitive,
            no_evaluable_counterfactual_window=True,
            reason_codes=tuple(sorted(set(window.reason_codes).union({f"counterfactual_failure:{type(exc).__name__}"}))),
            robust_interpretability_status="abstain",
            replay_robust_status="abstain",
            evaluation_robust_status="abstain",
            replay_robust_reasons=(f"counterfactual_failure:{type(exc).__name__}",),
            evaluation_robust_reasons=(f"counterfactual_failure:{type(exc).__name__}",),
            replay_robust_maximal_scenarios=(),
            evaluation_robust_maximal_scenarios=(),
            replay_ranking_order=(),
            evaluation_ranking_order=(),
        )


def _aggregate_rows(case_rows: tuple[RankingCaseResult, ...]) -> tuple[dict[str, object], ...]:
    grouped: dict[tuple[str, str, int, str], list[RankingCaseResult]] = {}
    for row in case_rows:
        grouped.setdefault((row.analysis_track, row.regime, row.horizon_months, row.device_stratum), []).append(row)

    rows: list[dict[str, object]] = []
    for track in _TRACKS:
        for regime in ("A", "B", "C", "D"):
            for horizon_months in (12, 24, 36):
                for device_stratum in _DEVICE_STRATA:
                    items = grouped.get((track, regime, horizon_months, device_stratum), [])
                    evaluable = [item.ranking_stability for item in items if item.ranking_case_status == "evaluable"]
                    rows.append(
                        {
                            "metric": "ranking_stability",
                            "analysis_track": track,
                            "regime": regime,
                            "horizon_months": horizon_months,
                            "device_stratum": device_stratum,
                            "replay_window_count": len(items),
                            "evaluable_window_count": len(evaluable),
                            "blocked_window_count": sum(1 for item in items if item.ranking_case_status != "evaluable"),
                            "ranking_stability_mean": None if not evaluable else round(fmean(evaluable), 6),
                            "ranking_stability_min": None if not evaluable else round(min(evaluable), 6),
                            "ranking_stability_max": None if not evaluable else round(max(evaluable), 6),
                            "unsupported_counterfactual_count": sum(1 for item in items if item.unsupported_counterfactual),
                            "prior_dominated_signal_count": sum(1 for item in items if item.prior_dominated_signal),
                            "adherence_ambiguous_count": sum(1 for item in items if item.adherence_ambiguous),
                            "insufficient_switching_information_count": sum(
                                1 for item in items if item.insufficient_switching_information
                            ),
                            "confounding_sensitive_count": sum(1 for item in items if item.confounding_sensitive),
                            "robust_evaluable_window_count": sum(
                                1 for item in items if item.robust_interpretability_status == "evaluable"
                            ),
                            "robust_gray_zone_window_count": sum(
                                1 for item in items if item.robust_interpretability_status == "gray_zone"
                            ),
                            "robust_abstain_window_count": sum(
                                1 for item in items if item.robust_interpretability_status == "abstain"
                            ),
                            "robust_not_run_window_count": sum(
                                1 for item in items if item.robust_interpretability_status == "not_run"
                            ),
                            "no_evaluable_counterfactual_window_count": sum(
                                1 for item in items if item.no_evaluable_counterfactual_window
                            ),
                            "empty_stratum": len(items) == 0,
                        }
                    )
    return tuple(rows)


def ranking_table_fieldnames() -> list[str]:
    return [
        "metric",
        "analysis_track",
        "regime",
        "horizon_months",
        "device_stratum",
        "replay_window_count",
        "evaluable_window_count",
        "blocked_window_count",
        "ranking_stability_mean",
        "ranking_stability_min",
        "ranking_stability_max",
        "unsupported_counterfactual_count",
        "prior_dominated_signal_count",
        "adherence_ambiguous_count",
        "insufficient_switching_information_count",
        "confounding_sensitive_count",
        "robust_evaluable_window_count",
        "robust_gray_zone_window_count",
        "robust_abstain_window_count",
        "robust_not_run_window_count",
        "no_evaluable_counterfactual_window_count",
        "empty_stratum",
    ]


def ranking_block_reason_fieldnames() -> list[str]:
    return list(_BLOCK_REASON_FIELDNAMES)


def run_ranking_stability_analysis(
    *,
    cohort_freeze_dir: str | Path,
    min_replay_windows: int = 1,
) -> RankingAnalysisOutputs:
    del min_replay_windows
    provenance_outputs = derive_treatment_provenance(cohort_freeze_dir)
    replay_outputs = build_observed_treatment_replay_windows(provenance_outputs)
    case_rows = tuple(_case_result(window, provenance_outputs) for window in replay_outputs.rows)
    ranking_table_rows = _aggregate_rows(case_rows)
    return RankingAnalysisOutputs(
        treatment_provenance_manifest=provenance_outputs.to_json_dict(),
        replay_window_rows=tuple(window.to_row() for window in replay_outputs.rows),
        ranking_table_rows=ranking_table_rows,
        ranking_block_reason_rows=tuple(row.to_row() for row in case_rows),
    )
