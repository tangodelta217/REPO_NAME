from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

WashoutStatus = Literal["not_applicable", "complete", "incomplete", "unknown"]
OrthoKWashoutStage = Literal[
    "no_ortho_k",
    "on_treatment",
    "early_washout",
    "off_treatment_candidate",
    "unresolved_washout",
]

ORTHO_K_WASHOUT_STAGES: tuple[OrthoKWashoutStage, ...] = (
    "no_ortho_k",
    "on_treatment",
    "early_washout",
    "off_treatment_candidate",
    "unresolved_washout",
)

ORTHO_K_WASHOUT_POLICY_VERSION = "ortho-k-washout-policy-v1"


@dataclass(frozen=True)
class OrthoKWashoutConfig:
    """Versioned repo policy for ortho-k washout staging.

    These thresholds are operational defaults for the repository runtime. They
    are not universal clinical truths and remain configurable.
    """

    policy_version: str = ORTHO_K_WASHOUT_POLICY_VERSION
    stabilization_min_washout_hours: float = 72.0
    early_washout_upper_bound_hours: float = 72.0
    allow_complete_without_washout_hours: bool = False


@dataclass(frozen=True)
class OrthoKWashoutAssessment:
    policy_version: str
    stage: OrthoKWashoutStage
    current_or_recent_use: bool
    orthokeratology_on_treatment: bool
    washout_status: WashoutStatus
    washout_hours: float | None
    reason_codes: tuple[str, ...]

    def to_json_dict(self) -> dict[str, object]:
        return {
            "current_or_recent_use": self.current_or_recent_use,
            "orthokeratology_on_treatment": self.orthokeratology_on_treatment,
            "policy_version": self.policy_version,
            "reason_codes": list(self.reason_codes),
            "stage": self.stage,
            "washout_hours": self.washout_hours,
            "washout_status": self.washout_status,
        }


def _validate_config(config: OrthoKWashoutConfig) -> None:
    if config.stabilization_min_washout_hours < 0.0:
        raise ValueError("stabilization_min_washout_hours must be non-negative")
    if config.early_washout_upper_bound_hours < 0.0:
        raise ValueError("early_washout_upper_bound_hours must be non-negative")
    if config.early_washout_upper_bound_hours > config.stabilization_min_washout_hours:
        raise ValueError("early_washout_upper_bound_hours must be <= stabilization_min_washout_hours")


def assess_ortho_k_washout(
    *,
    current_or_recent_use: bool,
    orthokeratology_on_treatment: bool | None,
    washout_status: WashoutStatus,
    washout_hours: float | None,
    config: OrthoKWashoutConfig | None = None,
) -> OrthoKWashoutAssessment:
    effective_config = OrthoKWashoutConfig() if config is None else config
    _validate_config(effective_config)
    if washout_hours is not None and washout_hours < 0.0:
        raise ValueError("washout_hours must be non-negative when provided")

    reasons: set[str] = set()
    stage: OrthoKWashoutStage
    on_treatment = bool(orthokeratology_on_treatment)

    if not current_or_recent_use:
        stage = "no_ortho_k"
    elif on_treatment or washout_status == "not_applicable":
        stage = "on_treatment"
    elif washout_status == "complete":
        if washout_hours is None and not effective_config.allow_complete_without_washout_hours:
            stage = "unresolved_washout"
            reasons.add("washout_hours_missing_for_repo_policy")
        elif washout_hours is not None and washout_hours < effective_config.stabilization_min_washout_hours:
            stage = "early_washout"
            reasons.add("washout_hours_below_repo_stabilization_threshold")
        else:
            stage = "off_treatment_candidate"
    elif washout_hours is not None and washout_hours < effective_config.early_washout_upper_bound_hours:
        stage = "early_washout"
    else:
        stage = "unresolved_washout"

    if current_or_recent_use and stage != "no_ortho_k":
        reasons.add(f"ortho_k_washout_stage_{stage}")
        reasons.add("ortho_k_current_or_recent_use")
    if stage == "on_treatment":
        reasons.add("ortho_k_current_treatment")
    if stage == "unresolved_washout":
        reasons.add("repo_policy_washout_not_closed")

    return OrthoKWashoutAssessment(
        policy_version=effective_config.policy_version,
        stage=stage,
        current_or_recent_use=current_or_recent_use,
        orthokeratology_on_treatment=on_treatment,
        washout_status=washout_status,
        washout_hours=washout_hours,
        reason_codes=tuple(sorted(reasons)),
    )
