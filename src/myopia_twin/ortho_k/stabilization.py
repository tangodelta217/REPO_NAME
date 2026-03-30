from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from myopia_twin.ortho_k.washout import OrthoKWashoutAssessment

OpticalContaminationStatus = Literal["none", "possible", "present", "unknown"]


@dataclass(frozen=True)
class OrthoKStabilizationConfig:
    """Versioned repo policy for native-eye recovery after ortho-k."""

    policy_version: str = "ortho-k-washout-policy-v1"
    require_optical_contamination_none: bool = True
    treat_unknown_contamination_as_not_recovered: bool = True


@dataclass(frozen=True)
class OrthoKStabilizationAssessment:
    policy_version: str
    native_eye_recovered: bool
    optical_contamination_status: OpticalContaminationStatus
    reason_codes: tuple[str, ...]

    def to_json_dict(self) -> dict[str, object]:
        return {
            "native_eye_recovered": self.native_eye_recovered,
            "optical_contamination_status": self.optical_contamination_status,
            "policy_version": self.policy_version,
            "reason_codes": list(self.reason_codes),
        }


def assess_ortho_k_stabilization(
    *,
    washout: OrthoKWashoutAssessment,
    optical_contamination_status: OpticalContaminationStatus,
    config: OrthoKStabilizationConfig | None = None,
) -> OrthoKStabilizationAssessment:
    effective_config = OrthoKStabilizationConfig() if config is None else config
    reasons = set(washout.reason_codes)

    contamination_blocks = optical_contamination_status in {"possible", "present"}
    if effective_config.treat_unknown_contamination_as_not_recovered:
        contamination_blocks = contamination_blocks or optical_contamination_status == "unknown"
    elif effective_config.require_optical_contamination_none:
        contamination_blocks = contamination_blocks or optical_contamination_status != "none"

    native_eye_recovered = False
    if washout.stage == "no_ortho_k":
        native_eye_recovered = True
    elif washout.stage == "off_treatment_candidate" and not contamination_blocks:
        native_eye_recovered = True

    if optical_contamination_status in {"possible", "present"}:
        reasons.add("ortho_k_optical_contamination")
    if contamination_blocks and optical_contamination_status == "unknown":
        reasons.add("ortho_k_optical_contamination_unknown")
    if not native_eye_recovered and washout.current_or_recent_use:
        reasons.add("native_eye_not_recovered")

    return OrthoKStabilizationAssessment(
        policy_version=effective_config.policy_version,
        native_eye_recovered=native_eye_recovered,
        optical_contamination_status=optical_contamination_status,
        reason_codes=tuple(sorted(reasons)),
    )
