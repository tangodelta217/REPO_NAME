from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from myopia_twin.paper2.strata import HorizonCell

AdjudicationStatus = Literal[
    "included_for_unlock",
    "included_descriptive_only",
    "blocked_pending_adjudication",
    "excluded_from_unlock_dataset",
]
EntityLevel = Literal["visit", "eye_series", "horizon_cell", "metric_analysis_set"]
MetricName = Literal[
    "parameter_recovery_error",
    "AL_forecast_MAE_mm",
    "SE_forecast_MAE_D",
    "ranking_stability",
    "low_confidence_rate",
]


@dataclass(frozen=True)
class AdjudicationRecord:
    entity_level: EntityLevel
    entity_id: str
    patient_id: str
    eye: str | None
    horizon_months: int | None
    metric: MetricName | None
    analysis_track: str | None
    regime: str | None
    device_stratum: str | None
    cycloplegia_stratum: str | None
    ortho_k_stratum: str | None
    fit_supported: bool | None
    status: AdjudicationStatus
    reason_codes: tuple[str, ...]
    source_visit_ids: tuple[str, ...]

    def to_row(self) -> dict[str, object]:
        return {
            "analysis_track": self.analysis_track,
            "cycloplegia_stratum": self.cycloplegia_stratum,
            "device_stratum": self.device_stratum,
            "entity_id": self.entity_id,
            "entity_level": self.entity_level,
            "eye": self.eye,
            "fit_supported": self.fit_supported,
            "horizon_months": self.horizon_months,
            "metric": self.metric,
            "ortho_k_stratum": self.ortho_k_stratum,
            "patient_id": self.patient_id,
            "reason_codes": ";".join(self.reason_codes),
            "regime": self.regime,
            "source_visit_ids": ";".join(self.source_visit_ids),
            "status": self.status,
        }


def _global_status(
    *,
    phi_contamination: bool,
    chronology_failure: bool,
    adjudication_complete: bool,
) -> tuple[AdjudicationStatus | None, tuple[str, ...]]:
    if phi_contamination:
        return "excluded_from_unlock_dataset", ("phi_contamination_detected",)
    if chronology_failure:
        return "excluded_from_unlock_dataset", ("chronology_failure_detected",)
    if not adjudication_complete:
        return "blocked_pending_adjudication", ("freeze_adjudication_incomplete",)
    return None, ()


def adjudicate_visit(
    visit_qc_record: dict[str, object],
    *,
    patient_id: str,
    phi_contamination: bool = False,
    chronology_failure: bool = False,
    adjudication_complete: bool = True,
) -> AdjudicationRecord:
    global_status, global_reasons = _global_status(
        phi_contamination=phi_contamination,
        chronology_failure=chronology_failure,
        adjudication_complete=adjudication_complete,
    )
    if global_status is not None:
        status = global_status
        reasons = global_reasons
    elif visit_qc_record["status"] == "block":
        status = "included_descriptive_only"
        reasons = tuple(
            sorted(
                set(visit_qc_record["blocking_issue_codes"])
                | set(visit_qc_record["blocking_quality_flags"])
                | set(visit_qc_record["missing_required_quality_flags"])
            )
        )
    else:
        status = "included_for_unlock"
        reasons = ()

    return AdjudicationRecord(
        entity_level="visit",
        entity_id=str(visit_qc_record["visit_id"]),
        patient_id=patient_id,
        eye=None,
        horizon_months=None,
        metric=None,
        analysis_track=None,
        regime=None,
        device_stratum=None,
        cycloplegia_stratum=None,
        ortho_k_stratum=None,
        fit_supported=None,
        status=status,
        reason_codes=reasons,
        source_visit_ids=(str(visit_qc_record["visit_id"]),),
    )


def adjudicate_eye_series(
    *,
    patient_id: str,
    eye_classification: dict[str, object],
    visit_statuses: tuple[AdjudicationRecord, ...],
    phi_contamination: bool = False,
    chronology_failure: bool = False,
    adjudication_complete: bool = True,
) -> AdjudicationRecord:
    global_status, global_reasons = _global_status(
        phi_contamination=phi_contamination,
        chronology_failure=chronology_failure,
        adjudication_complete=adjudication_complete,
    )
    if global_status is not None:
        status = global_status
        reasons = global_reasons
    elif any(item.status != "included_for_unlock" for item in visit_statuses):
        status = "included_descriptive_only"
        reasons = tuple(sorted({reason for item in visit_statuses for reason in item.reason_codes}))
    elif not bool(eye_classification["supported_for_individual_fit"]):
        status = "included_descriptive_only"
        reasons = (str(eye_classification["unsupported_reason"]),)
    else:
        status = "included_for_unlock"
        reasons = ()

    return AdjudicationRecord(
        entity_level="eye_series",
        entity_id=f"{patient_id}:{eye_classification['eye']}",
        patient_id=patient_id,
        eye=str(eye_classification["eye"]),
        horizon_months=None,
        metric=None,
        analysis_track=None,
        regime=str(eye_classification["regime"]),
        device_stratum=None,
        cycloplegia_stratum=None,
        ortho_k_stratum=None,
        fit_supported=bool(eye_classification["supported_for_individual_fit"]),
        status=status,
        reason_codes=reasons,
        source_visit_ids=tuple(sorted({visit_id for item in visit_statuses for visit_id in item.source_visit_ids})),
    )


def adjudicate_horizon_cell(
    cell: HorizonCell,
    *,
    phi_contamination: bool = False,
    chronology_failure: bool = False,
    adjudication_complete: bool = True,
    source_visit_ids: tuple[str, ...] = (),
) -> AdjudicationRecord:
    global_status, global_reasons = _global_status(
        phi_contamination=phi_contamination,
        chronology_failure=chronology_failure,
        adjudication_complete=adjudication_complete,
    )
    if global_status is not None:
        status = global_status
        reasons = global_reasons
    elif not cell.available:
        status = "included_descriptive_only"
        reasons = ("horizon_followup_missing",)
    elif cell.device_stratum == "mixed_unharmonized":
        status = "included_descriptive_only"
        reasons = ("mixed_unharmonized_device",)
    elif cell.ortho_k_stratum == "ortho_k_blocked_from_unlock":
        status = "included_descriptive_only"
        reasons = ("ortho_k_not_unlock_eligible",)
    elif cell.cycloplegia_stratum != "cycloplegic_canonical":
        status = "included_descriptive_only"
        reasons = ("cycloplegia_not_canonical",)
    elif not cell.fit_supported:
        status = "included_descriptive_only"
        reasons = (cell.unsupported_reason or "fit_not_supported",)
    else:
        status = "included_for_unlock"
        reasons = ()

    return AdjudicationRecord(
        entity_level="horizon_cell",
        entity_id=f"{cell.patient_id}:{cell.eye}:{cell.horizon_months}m",
        patient_id=cell.patient_id,
        eye=cell.eye,
        horizon_months=cell.horizon_months,
        metric=None,
        analysis_track=None,
        regime=cell.regime,
        device_stratum=cell.device_stratum,
        cycloplegia_stratum=cell.cycloplegia_stratum,
        ortho_k_stratum=cell.ortho_k_stratum,
        fit_supported=cell.fit_supported,
        status=status,
        reason_codes=reasons,
        source_visit_ids=source_visit_ids,
    )


def adjudicate_metric_analysis_sets(
    cell: HorizonCell,
    *,
    horizon_status: AdjudicationRecord,
    phi_contamination: bool = False,
    chronology_failure: bool = False,
    adjudication_complete: bool = True,
    source_visit_ids: tuple[str, ...] = (),
) -> tuple[AdjudicationRecord, ...]:
    global_status, global_reasons = _global_status(
        phi_contamination=phi_contamination,
        chronology_failure=chronology_failure,
        adjudication_complete=adjudication_complete,
    )

    def _record(
        metric: MetricName,
        *,
        analysis_track: str,
        status: AdjudicationStatus,
        reason_codes: tuple[str, ...],
    ) -> AdjudicationRecord:
        return AdjudicationRecord(
            entity_level="metric_analysis_set",
            entity_id=f"{cell.patient_id}:{cell.eye}:{cell.horizon_months}m:{metric}:{analysis_track}",
            patient_id=cell.patient_id,
            eye=cell.eye,
            horizon_months=cell.horizon_months,
            metric=metric,
            analysis_track=analysis_track,
            regime=cell.regime,
            device_stratum=cell.device_stratum,
            cycloplegia_stratum=cell.cycloplegia_stratum,
            ortho_k_stratum=cell.ortho_k_stratum,
            fit_supported=cell.fit_supported,
            status=status,
            reason_codes=reason_codes,
            source_visit_ids=source_visit_ids,
        )

    if global_status is not None:
        return (
            _record(
                "parameter_recovery_error",
                analysis_track="synthetic_replay_required",
                status=global_status,
                reason_codes=global_reasons,
            ),
            _record(
                "AL_forecast_MAE_mm",
                analysis_track="scientific",
                status=global_status,
                reason_codes=global_reasons,
            ),
            _record(
                "SE_forecast_MAE_D",
                analysis_track="scientific",
                status=global_status,
                reason_codes=global_reasons,
            ),
            _record(
                "ranking_stability",
                analysis_track="primary_D",
                status=global_status,
                reason_codes=global_reasons,
            ),
            _record(
                "ranking_stability",
                analysis_track="sensitivity_only",
                status=global_status,
                reason_codes=global_reasons,
            ),
            _record(
                "low_confidence_rate",
                analysis_track="operational",
                status=global_status,
                reason_codes=global_reasons,
            ),
            _record(
                "low_confidence_rate",
                analysis_track="scientific",
                status=global_status,
                reason_codes=global_reasons,
            ),
        )

    metric_records: list[AdjudicationRecord] = []
    horizon_reason_codes = horizon_status.reason_codes or ("not_metric_eligible",)

    if cell.regime in {"C", "D"} and horizon_status.status == "included_for_unlock":
        metric_records.append(
            _record(
                "parameter_recovery_error",
                analysis_track="synthetic_replay_required",
                status="blocked_pending_adjudication",
                reason_codes=("pilot_informed_synthetic_replay_not_materialized",),
            )
        )
    else:
        metric_records.append(
            _record(
                "parameter_recovery_error",
                analysis_track="synthetic_replay_required",
                status="included_descriptive_only",
                reason_codes=horizon_reason_codes,
            )
        )

    for metric in ("AL_forecast_MAE_mm", "SE_forecast_MAE_D"):
        if horizon_status.status == "included_for_unlock" and cell.regime in {"C", "D"}:
            metric_records.append(
                _record(
                    metric,
                    analysis_track="scientific",
                    status="included_for_unlock",
                    reason_codes=(),
                )
            )
        else:
            metric_records.append(
                _record(
                    metric,
                    analysis_track="scientific",
                    status="included_descriptive_only",
                    reason_codes=horizon_reason_codes,
                )
            )

    xi_not_supported = tuple(
        sorted(
            {
                "xi_not_supported_without_treatment_variation",
                "xi_not_supported_without_informative_adherence",
            }.intersection(cell.confidence_flags)
        )
    )
    if horizon_status.status == "included_for_unlock" and cell.regime == "D" and not xi_not_supported:
        metric_records.append(
            _record(
                "ranking_stability",
                analysis_track="primary_D",
                status="included_for_unlock",
                reason_codes=(),
            )
        )
    else:
        metric_records.append(
            _record(
                "ranking_stability",
                analysis_track="primary_D",
                status="included_descriptive_only",
                reason_codes=(
                    xi_not_supported
                    if xi_not_supported
                    else (
                        ("ranking_requires_regime_D",)
                        if horizon_status.status == "included_for_unlock"
                        else horizon_reason_codes
                    )
                ),
            )
        )

    if horizon_status.status == "included_for_unlock" and cell.regime in {"C", "D"}:
        metric_records.append(
            _record(
                "ranking_stability",
                analysis_track="sensitivity_only",
                status="included_for_unlock",
                reason_codes=(),
            )
        )
    else:
        metric_records.append(
            _record(
                "ranking_stability",
                analysis_track="sensitivity_only",
                status="included_descriptive_only",
                reason_codes=(
                    ("ranking_requires_regime_C_or_D",)
                    if horizon_status.status == "included_for_unlock"
                    else horizon_reason_codes
                ),
            )
        )

    metric_records.append(
        _record(
            "low_confidence_rate",
            analysis_track="operational",
            status="included_for_unlock",
            reason_codes=(),
        )
    )
    metric_records.append(
        _record(
            "low_confidence_rate",
            analysis_track="scientific",
            status=("included_for_unlock" if horizon_status.status == "included_for_unlock" else "included_descriptive_only"),
            reason_codes=(() if horizon_status.status == "included_for_unlock" else horizon_reason_codes),
        )
    )
    return tuple(metric_records)
