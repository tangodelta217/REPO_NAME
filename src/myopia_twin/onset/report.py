from __future__ import annotations

from dataclasses import dataclass

from myopia_twin.domain.types import EyeLabel
from myopia_twin.io.patient_loader import NormalizedPatientRecord
from myopia_twin.onset.features import OnsetFeatureVector, build_onset_feature_vector
from myopia_twin.onset.rules import OnsetRiskAssessment, assess_onset_risk


@dataclass(frozen=True)
class OnsetReport:
    contract_version: str
    module_role: str
    patient_id: str
    eye: EyeLabel
    status: str
    risk_tier: str
    supporting_evidence: tuple[dict[str, object], ...]
    missingness_warnings: tuple[str, ...]
    provenance_warnings: tuple[str, ...]
    low_confidence_reasons: tuple[str, ...]
    feature_vector: dict[str, object]
    disclaimers: tuple[str, ...]

    def to_json_dict(self) -> dict[str, object]:
        return {
            "contract_version": self.contract_version,
            "disclaimers": list(self.disclaimers),
            "eye": self.eye,
            "feature_vector": self.feature_vector,
            "low_confidence_reasons": list(self.low_confidence_reasons),
            "missingness_warnings": list(self.missingness_warnings),
            "module_role": self.module_role,
            "patient_id": self.patient_id,
            "provenance_warnings": list(self.provenance_warnings),
            "risk_tier": self.risk_tier,
            "status": self.status,
            "supporting_evidence": list(self.supporting_evidence),
        }


def build_onset_assessment(
    record: NormalizedPatientRecord,
    eye: EyeLabel,
    *,
    visit_index: int | None = None,
) -> tuple[OnsetFeatureVector, OnsetRiskAssessment]:
    features = build_onset_feature_vector(record, eye, visit_index=visit_index)
    assessment = assess_onset_risk(features)
    return features, assessment


def build_onset_report(
    record: NormalizedPatientRecord,
    eye: EyeLabel,
    *,
    visit_index: int | None = None,
) -> OnsetReport:
    features, assessment = build_onset_assessment(record, eye, visit_index=visit_index)
    return OnsetReport(
        contract_version="onset-report-v1",
        module_role="companion_module_not_core_progression_state",
        patient_id=record.patient_id,
        eye=eye,
        status=assessment.status,
        risk_tier=assessment.risk_tier,
        supporting_evidence=tuple(item.to_json_dict() for item in assessment.supporting_evidence),
        missingness_warnings=assessment.missingness_warnings,
        provenance_warnings=assessment.provenance_warnings,
        low_confidence_reasons=assessment.low_confidence_reasons,
        feature_vector=features.to_json_dict(),
        disclaimers=(
            "research_use_only_not_for_clinical_decision_making",
            "onset_module_is_a_companion_layer_not_part_of_x_t_L_C_N",
            "risk_tiers_are_rule_based_and_model_adjacent_not_black_box_predictions",
            "current_outputs_are_not_clinically_validated_on_real_cohorts",
            "real_cohort_data_are_required_for_calibration_transportability_and_external_validation",
        ),
    )
