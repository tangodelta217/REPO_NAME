from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from myopia_twin.onset.features import OnsetFeatureVector

OnsetSupportStatus = Literal["supported", "low_confidence", "blocked", "not_applicable"]
OnsetRiskTier = Literal["low", "monitor", "high", "indeterminate", "already_myopic"]
EvidenceDirection = Literal["supports_higher_risk", "supports_lower_risk", "scope_boundary"]

ONSET_ALREADY_MYOPIC_BOUNDARY_D = 0.0
ONSET_HIGH_RISK_SIGNAL_COUNT = 2
ONSET_MONITOR_SIGNAL_COUNT = 1

_REFRACTION_BLOCKERS = {"noncanonical_refraction", "cycloplegia_incomplete"}
_ORTHO_K_BLOCKERS = {"washout_incomplete", "ortho_k_optical_contamination"}


def _round_float(value: float | None) -> float | None:
    if value is None:
        return None
    return round(value, 6)


@dataclass(frozen=True)
class OnsetEvidenceItem:
    code: str
    summary: str
    direction: EvidenceDirection
    source_window: str
    observed_value: float | None
    reference_value: float | None
    delta_value: float | None
    unit: str

    def to_json_dict(self) -> dict[str, object]:
        return {
            "code": self.code,
            "delta_value": _round_float(self.delta_value),
            "direction": self.direction,
            "observed_value": _round_float(self.observed_value),
            "reference_value": _round_float(self.reference_value),
            "source_window": self.source_window,
            "summary": self.summary,
            "unit": self.unit,
        }


@dataclass(frozen=True)
class OnsetRiskAssessment:
    rule_version: str
    patient_id: str
    eye: str
    evaluated_visit_index: int
    status: OnsetSupportStatus
    risk_tier: OnsetRiskTier
    signal_count: int
    available_signal_count: int
    supporting_evidence: tuple[OnsetEvidenceItem, ...]
    missingness_warnings: tuple[str, ...]
    provenance_warnings: tuple[str, ...]
    low_confidence_reasons: tuple[str, ...]

    def to_json_dict(self) -> dict[str, object]:
        return {
            "available_signal_count": self.available_signal_count,
            "evaluated_visit_index": self.evaluated_visit_index,
            "eye": self.eye,
            "low_confidence_reasons": list(self.low_confidence_reasons),
            "missingness_warnings": list(self.missingness_warnings),
            "patient_id": self.patient_id,
            "provenance_warnings": list(self.provenance_warnings),
            "risk_tier": self.risk_tier,
            "rule_version": self.rule_version,
            "signal_count": self.signal_count,
            "status": self.status,
            "supporting_evidence": [item.to_json_dict() for item in self.supporting_evidence],
        }


def _current_refraction_evidence(features: OnsetFeatureVector) -> OnsetEvidenceItem | None:
    if (
        features.refractive_deviation_from_reference_D is None
        or features.emmetropic_reference_se_D is None
    ):
        return None
    if features.refractive_deviation_from_reference_D < 0.0:
        return OnsetEvidenceItem(
            code="cycloplegic_refraction_below_reference",
            summary="Current cycloplegic refraction is more myopic than the frozen emmetropic reference.",
            direction="supports_higher_risk",
            source_window="current_visit",
            observed_value=features.current_cycloplegic_refraction_D,
            reference_value=features.emmetropic_reference_se_D,
            delta_value=features.refractive_deviation_from_reference_D,
            unit="D",
        )
    return OnsetEvidenceItem(
        code="cycloplegic_refraction_at_or_above_reference",
        summary="Current cycloplegic refraction is at or above the frozen emmetropic reference.",
        direction="supports_lower_risk",
        source_window="current_visit",
        observed_value=features.current_cycloplegic_refraction_D,
        reference_value=features.emmetropic_reference_se_D,
        delta_value=features.refractive_deviation_from_reference_D,
        unit="D",
    )


def _current_axial_evidence(features: OnsetFeatureVector) -> OnsetEvidenceItem | None:
    if features.axial_length_excess_mm is None or features.emmetropic_reference_axial_length_mm is None:
        return None
    if features.axial_length_excess_mm > 0.0:
        return OnsetEvidenceItem(
            code="axial_length_above_reference",
            summary="Current axial length is above the frozen emmetropic axial reference.",
            direction="supports_higher_risk",
            source_window="current_visit",
            observed_value=features.current_axial_length_mm,
            reference_value=features.emmetropic_reference_axial_length_mm,
            delta_value=features.axial_length_excess_mm,
            unit="mm",
        )
    return OnsetEvidenceItem(
        code="axial_length_at_or_below_reference",
        summary="Current axial length is at or below the frozen emmetropic axial reference.",
        direction="supports_lower_risk",
        source_window="current_visit",
        observed_value=features.current_axial_length_mm,
        reference_value=features.emmetropic_reference_axial_length_mm,
        delta_value=features.axial_length_excess_mm,
        unit="mm",
    )


def _prior_axial_change_evidence(features: OnsetFeatureVector) -> OnsetEvidenceItem | None:
    if not features.prior_axial_change_available:
        return None
    assert features.prior_axial_length_change_excess_mm is not None
    if features.prior_axial_length_change_excess_mm > 0.0:
        return OnsetEvidenceItem(
            code="prior_axial_change_above_reference",
            summary="Observed axial change over the prior interval exceeds the frozen emmetropic reference change.",
            direction="supports_higher_risk",
            source_window="prior_axial_interval",
            observed_value=features.prior_axial_length_change_mm,
            reference_value=features.prior_reference_axial_change_mm,
            delta_value=features.prior_axial_length_change_excess_mm,
            unit="mm",
        )
    return OnsetEvidenceItem(
        code="prior_axial_change_at_or_below_reference",
        summary="Observed axial change over the prior interval is at or below the frozen emmetropic reference change.",
        direction="supports_lower_risk",
        source_window="prior_axial_interval",
        observed_value=features.prior_axial_length_change_mm,
        reference_value=features.prior_reference_axial_change_mm,
        delta_value=features.prior_axial_length_change_excess_mm,
        unit="mm",
    )


def assess_onset_risk(features: OnsetFeatureVector) -> OnsetRiskAssessment:
    current_flags = set(features.current_quality_flags)
    blockers = sorted(
        flag
        for flag in current_flags
        if flag in _REFRACTION_BLOCKERS or flag in _ORTHO_K_BLOCKERS
    )
    missingness = list(features.missingness_warnings)
    provenance = list(features.provenance_warnings)

    if features.age_years is None:
        blockers.append("age_years_unavailable")
    if features.current_axial_length_mm is None:
        blockers.append("current_axial_length_unavailable")

    if blockers:
        return OnsetRiskAssessment(
            rule_version="onset-rules-v1",
            patient_id=features.patient_id,
            eye=features.eye,
            evaluated_visit_index=features.evaluated_visit_index,
            status="blocked",
            risk_tier="indeterminate",
            signal_count=0,
            available_signal_count=0,
            supporting_evidence=(),
            missingness_warnings=tuple(sorted(set(missingness))),
            provenance_warnings=tuple(sorted(set(provenance))),
            low_confidence_reasons=tuple(sorted(set(blockers))),
        )

    if features.current_cycloplegic_refraction_D <= ONSET_ALREADY_MYOPIC_BOUNDARY_D:
        evidence = OnsetEvidenceItem(
            code="already_myopic_on_cycloplegic_refraction",
            summary="Current canonical cycloplegic refraction is at or below the repo onset boundary.",
            direction="scope_boundary",
            source_window="current_visit",
            observed_value=features.current_cycloplegic_refraction_D,
            reference_value=ONSET_ALREADY_MYOPIC_BOUNDARY_D,
            delta_value=features.current_cycloplegic_refraction_D - ONSET_ALREADY_MYOPIC_BOUNDARY_D,
            unit="D",
        )
        return OnsetRiskAssessment(
            rule_version="onset-rules-v1",
            patient_id=features.patient_id,
            eye=features.eye,
            evaluated_visit_index=features.evaluated_visit_index,
            status="not_applicable",
            risk_tier="already_myopic",
            signal_count=0,
            available_signal_count=1,
            supporting_evidence=(evidence,),
            missingness_warnings=tuple(sorted(set(missingness))),
            provenance_warnings=tuple(sorted(set(provenance))),
            low_confidence_reasons=(),
        )

    evidence_items = tuple(
        item
        for item in (
            _current_refraction_evidence(features),
            _current_axial_evidence(features),
            _prior_axial_change_evidence(features),
        )
        if item is not None
    )
    signal_count = sum(item.direction == "supports_higher_risk" for item in evidence_items)
    available_signal_count = len(evidence_items)

    if signal_count >= ONSET_HIGH_RISK_SIGNAL_COUNT:
        risk_tier: OnsetRiskTier = "high"
    elif signal_count >= ONSET_MONITOR_SIGNAL_COUNT:
        risk_tier = "monitor"
    else:
        risk_tier = "low"

    low_confidence_reasons: set[str] = set()
    status: OnsetSupportStatus = "supported"
    if "prior_axial_length_change_unavailable" in missingness:
        low_confidence_reasons.add("prior_axial_length_change_unavailable")
    if provenance:
        low_confidence_reasons.update(provenance)
    if low_confidence_reasons:
        status = "low_confidence"

    return OnsetRiskAssessment(
        rule_version="onset-rules-v1",
        patient_id=features.patient_id,
        eye=features.eye,
        evaluated_visit_index=features.evaluated_visit_index,
        status=status,
        risk_tier=risk_tier,
        signal_count=signal_count,
        available_signal_count=available_signal_count,
        supporting_evidence=evidence_items,
        missingness_warnings=tuple(sorted(set(missingness))),
        provenance_warnings=tuple(sorted(set(provenance))),
        low_confidence_reasons=tuple(sorted(low_confidence_reasons)),
    )
