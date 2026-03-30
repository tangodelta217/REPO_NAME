from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from myopia_twin.io.patient_loader import NormalizedPatientRecord
from myopia_twin.io.regime_classifier import classify_patient_regimes
from myopia_twin.paper2.strata import assign_cycloplegia_stratum, assign_device_stratum, assign_ortho_k_stratum
from myopia_twin.paper2.treatment_provenance import (
    CohortPatientContext,
    TreatmentProvenanceOutputs,
    _TREATMENT_PROVENANCE_BLOCKERS,
)

ReplayEligibilityStatus = Literal[
    "replay_eligible",
    "blocked_not_supported_by_design",
    "blocked_no_treatment_provenance",
    "blocked_no_evaluable_counterfactual_window",
    "blocked_cycloplegia_not_canonical",
    "blocked_mixed_unharmonized",
    "blocked_ortho_k_not_unlock_eligible",
    "blocked_training_fit_unsupported",
    "blocked_evaluation_fit_unsupported",
]

_DEVICE_STRATA = ("same_device", "harmonized_device", "mixed_unharmonized")


@dataclass(frozen=True)
class ReplayWindow:
    replay_window_id: str
    patient_id: str
    eye: str
    regime: str
    horizon_months: int
    observed_treatment_strategy: str
    training_cut: str
    evaluation_cut: str
    training_end_visit_index: int | None
    evaluation_end_visit_index: int | None
    switch_pattern: str
    adherence_pattern: str
    analysis_track: str
    device_stratum: str
    cycloplegia_stratum: str
    ortho_k_stratum: str
    replay_eligibility_status: ReplayEligibilityStatus
    provenance_completeness_flag: bool
    site_id: str | None
    site_cluster_id: str
    freeze_scope: str
    reason_codes: tuple[str, ...]

    def to_row(self) -> dict[str, object]:
        return {
            "adherence_pattern": self.adherence_pattern,
            "analysis_track": self.analysis_track,
            "cycloplegia_stratum": self.cycloplegia_stratum,
            "device_stratum": self.device_stratum,
            "evaluation_cut": self.evaluation_cut,
            "evaluation_end_visit_index": self.evaluation_end_visit_index,
            "eye": self.eye,
            "freeze_scope": self.freeze_scope,
            "horizon_months": self.horizon_months,
            "observed_treatment_strategy": self.observed_treatment_strategy,
            "ortho_k_stratum": self.ortho_k_stratum,
            "patient_id": self.patient_id,
            "provenance_completeness_flag": self.provenance_completeness_flag,
            "reason_codes": ";".join(self.reason_codes),
            "regime": self.regime,
            "replay_eligibility_status": self.replay_eligibility_status,
            "replay_window_id": self.replay_window_id,
            "site_cluster_id": self.site_cluster_id,
            "site_id": self.site_id or "",
            "switch_pattern": self.switch_pattern,
            "training_cut": self.training_cut,
            "training_end_visit_index": self.training_end_visit_index,
        }


@dataclass(frozen=True)
class ReplayWindowOutputs:
    rows: tuple[ReplayWindow, ...]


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


def _find_context(
    contexts: tuple[CohortPatientContext, ...],
    patient_id: str,
) -> CohortPatientContext:
    for context in contexts:
        if context.patient_id == patient_id:
            return context
    raise KeyError(f"missing patient context for {patient_id}")


def _select_window(history, horizon_months: int) -> tuple[int, int] | None:
    selected: tuple[int, int] | None = None
    for training_end in range(len(history) - 1):
        evaluation_end = next(
            (
                index
                for index in range(training_end + 1, len(history))
                if history[index].months_from_baseline - history[training_end].months_from_baseline >= horizon_months
            ),
            None,
        )
        if evaluation_end is not None:
            selected = (training_end, evaluation_end)
    return selected


def _collapsed_path(history) -> tuple[str, ...]:
    values: list[str] = []
    for visit in history:
        treatment_class = visit.treatment.treatment_class
        if not values or values[-1] != treatment_class:
            values.append(treatment_class)
    return tuple(values)


def _switch_pattern(history) -> str:
    path = _collapsed_path(history)
    if len(path) == 1 and path[0] == "observation":
        return "stable_observation"
    if len(path) == 1:
        return "stable_active"
    if len(path) == 2:
        return "single_switch"
    return "multiple_switches"


def _observed_strategy(history) -> str:
    path = _collapsed_path(history)
    if len(path) == 1 and path[0] == "observation":
        return "observation_only"
    return "->".join(path)


def _adherence_pattern(history, provenance_complete: bool) -> str:
    active = [visit for visit in history if visit.treatment.treatment_class != "observation"]
    if not active:
        return "not_applicable"
    known = [
        visit.treatment.adherence_band not in (None, "unknown")
        and visit.treatment.adherence_effective is not None
        for visit in active
    ]
    if all(known) and provenance_complete:
        return "known"
    if any(known):
        return "mixed"
    return "unknown"


def _analysis_track(regime: str, switch_pattern: str, adherence_pattern: str, provenance_complete: bool) -> str:
    if regime != "D":
        return "sensitivity_only"
    if switch_pattern in {"stable_active", "stable_observation"}:
        return "sensitivity_only"
    if adherence_pattern != "known" or not provenance_complete:
        return "sensitivity_only"
    return "primary_D"


def build_observed_treatment_replay_windows(
    provenance_outputs: TreatmentProvenanceOutputs,
) -> ReplayWindowOutputs:
    provenance_lookup = provenance_outputs.eye_series_lookup()
    rows: list[ReplayWindow] = []
    for patient_id, eye in sorted(provenance_lookup):
        eye_series = provenance_lookup[(patient_id, eye)]
        context = _find_context(provenance_outputs.patient_contexts, patient_id)
        full_history = context.record.eye_history(eye)
        for horizon_months in (12, 24, 36):
            selection = _select_window(full_history, horizon_months)
            if selection is None:
                full_switch_pattern = _switch_pattern(full_history)
                full_adherence_pattern = _adherence_pattern(full_history, eye_series.provenance_completeness_flag)
                rows.append(
                    ReplayWindow(
                        replay_window_id=f"{patient_id}:{eye}:{horizon_months}m",
                        patient_id=patient_id,
                        eye=eye,
                        regime=eye_series.regime_hint,
                        horizon_months=horizon_months,
                        observed_treatment_strategy=_observed_strategy(full_history),
                        training_cut="none",
                        evaluation_cut="none",
                        training_end_visit_index=None,
                        evaluation_end_visit_index=None,
                        switch_pattern=full_switch_pattern,
                        adherence_pattern=full_adherence_pattern,
                        analysis_track=_analysis_track(
                            eye_series.regime_hint,
                            full_switch_pattern,
                            full_adherence_pattern,
                            eye_series.provenance_completeness_flag,
                        ),
                        device_stratum=assign_device_stratum(full_history),
                        cycloplegia_stratum=assign_cycloplegia_stratum(full_history),
                        ortho_k_stratum=assign_ortho_k_stratum(full_history),
                        replay_eligibility_status="blocked_no_evaluable_counterfactual_window",
                        provenance_completeness_flag=eye_series.provenance_completeness_flag,
                        site_id=context.site_id,
                        site_cluster_id=context.site_cluster_id,
                        freeze_scope=context.freeze_scope,
                        reason_codes=("missing_horizon_followup", "no_evaluable_counterfactual_window"),
                    )
                )
                continue

            training_end_index, evaluation_end_index = selection
            evaluation_history = full_history[: evaluation_end_index + 1]
            training_history = full_history[: training_end_index + 1]
            window_history = full_history[training_end_index : evaluation_end_index + 1]
            classification_train = classify_patient_regimes(_subset_record(context.record, training_end_index))
            classification_eval = classify_patient_regimes(_subset_record(context.record, evaluation_end_index))
            train_eye = next(item for item in classification_train.eyes if item.eye == eye)
            eval_eye = next(item for item in classification_eval.eyes if item.eye == eye)

            device_stratum = assign_device_stratum(evaluation_history)
            cycloplegia_stratum = assign_cycloplegia_stratum(evaluation_history)
            ortho_k_stratum = assign_ortho_k_stratum(evaluation_history)
            switch_pattern = _switch_pattern(window_history)
            adherence_pattern = _adherence_pattern(window_history, eye_series.provenance_completeness_flag)
            analysis_track = _analysis_track(
                eval_eye.regime,
                switch_pattern,
                adherence_pattern,
                eye_series.provenance_completeness_flag,
            )
            reason_codes: list[str] = list(eye_series.reason_codes)
            status: ReplayEligibilityStatus = "replay_eligible"

            treatment_provenance_incomplete = bool(set(eye_series.reason_codes).intersection(_TREATMENT_PROVENANCE_BLOCKERS))
            if eval_eye.regime not in {"C", "D"}:
                status = "blocked_not_supported_by_design"
                reason_codes.append("regime_not_supported_for_ranking")
            elif device_stratum == "mixed_unharmonized":
                status = "blocked_mixed_unharmonized"
                reason_codes.append("mixed_unharmonized_device")
            elif ortho_k_stratum == "ortho_k_blocked_from_unlock":
                status = "blocked_ortho_k_not_unlock_eligible"
                reason_codes.append("ortho_k_not_unlock_eligible")
            elif cycloplegia_stratum != "cycloplegic_canonical":
                status = "blocked_cycloplegia_not_canonical"
                reason_codes.append("cycloplegia_not_canonical")
            elif treatment_provenance_incomplete:
                status = "blocked_no_treatment_provenance"
                reason_codes.append("treatment_provenance_incomplete")
            elif not train_eye.supported_for_individual_fit:
                status = "blocked_training_fit_unsupported"
                reason_codes.append(train_eye.unsupported_reason or "training_fit_not_supported")
            elif not eval_eye.supported_for_individual_fit:
                status = "blocked_evaluation_fit_unsupported"
                reason_codes.append(eval_eye.unsupported_reason or "evaluation_fit_not_supported")

            rows.append(
                ReplayWindow(
                    replay_window_id=f"{patient_id}:{eye}:{horizon_months}m",
                    patient_id=patient_id,
                    eye=eye,
                    regime=eval_eye.regime,
                    horizon_months=horizon_months,
                    observed_treatment_strategy=_observed_strategy(window_history),
                    training_cut=f"{training_history[-1].visit_index}@{training_history[-1].visit_date.isoformat()}",
                    evaluation_cut=f"{evaluation_history[-1].visit_index}@{evaluation_history[-1].visit_date.isoformat()}",
                    training_end_visit_index=training_end_index,
                    evaluation_end_visit_index=evaluation_end_index,
                    switch_pattern=switch_pattern,
                    adherence_pattern=adherence_pattern,
                    analysis_track=analysis_track,
                    device_stratum=device_stratum,
                    cycloplegia_stratum=cycloplegia_stratum,
                    ortho_k_stratum=ortho_k_stratum,
                    replay_eligibility_status=status,
                    provenance_completeness_flag=eye_series.provenance_completeness_flag,
                    site_id=context.site_id,
                    site_cluster_id=context.site_cluster_id,
                    freeze_scope=context.freeze_scope,
                    reason_codes=tuple(sorted(set(reason_codes))),
                )
            )
    rows.sort(key=lambda item: (item.patient_id, item.eye, item.horizon_months))
    return ReplayWindowOutputs(rows=tuple(rows))


def replay_window_fieldnames() -> list[str]:
    return [
        "replay_window_id",
        "patient_id",
        "eye",
        "regime",
        "horizon_months",
        "observed_treatment_strategy",
        "training_cut",
        "evaluation_cut",
        "training_end_visit_index",
        "evaluation_end_visit_index",
        "switch_pattern",
        "adherence_pattern",
        "analysis_track",
        "device_stratum",
        "cycloplegia_stratum",
        "ortho_k_stratum",
        "replay_eligibility_status",
        "provenance_completeness_flag",
        "site_id",
        "site_cluster_id",
        "freeze_scope",
        "reason_codes",
    ]
