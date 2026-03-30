from __future__ import annotations

from dataclasses import dataclass, field
from typing import Literal

from myopia_twin.ortho_k.stabilization import (
    OpticalContaminationStatus,
    OrthoKStabilizationAssessment,
    OrthoKStabilizationConfig,
    assess_ortho_k_stabilization,
)
from myopia_twin.ortho_k.washout import (
    ORTHO_K_WASHOUT_POLICY_VERSION,
    OrthoKWashoutAssessment,
    OrthoKWashoutConfig,
    WashoutStatus,
    assess_ortho_k_washout,
)

OrthoKPhase = Literal[
    "no_ortho_k",
    "on_treatment",
    "early_washout",
    "unresolved_washout",
    "stabilized_off_treatment",
]
SupportStatus = Literal["supported", "low_confidence", "blocked"]

ORTHO_K_PHASES: tuple[OrthoKPhase, ...] = (
    "no_ortho_k",
    "on_treatment",
    "early_washout",
    "unresolved_washout",
    "stabilized_off_treatment",
)


@dataclass(frozen=True)
class OrthoKPolicyConfig:
    """Top-level versioned ortho-k policy for the repo runtime."""

    policy_version: str = ORTHO_K_WASHOUT_POLICY_VERSION
    washout: OrthoKWashoutConfig = field(default_factory=OrthoKWashoutConfig)
    stabilization: OrthoKStabilizationConfig = field(default_factory=OrthoKStabilizationConfig)


@dataclass(frozen=True)
class OrthoKPolicyAssessment:
    policy_version: str
    phase: OrthoKPhase
    washout: OrthoKWashoutAssessment
    stabilization: OrthoKStabilizationAssessment
    structural_al_interpretability: SupportStatus
    refractive_canonicality: SupportStatus
    corneal_topographic_canonicality: SupportStatus
    native_eye_recovered: bool
    can_use_ser_as_native: bool
    can_use_k_as_native: bool
    flags: tuple[str, ...]
    reason_codes: tuple[str, ...]

    def to_json_dict(self) -> dict[str, object]:
        return {
            "can_use_k_as_native": self.can_use_k_as_native,
            "can_use_ser_as_native": self.can_use_ser_as_native,
            "corneal_topographic_canonicality": self.corneal_topographic_canonicality,
            "flags": list(self.flags),
            "native_eye_recovered": self.native_eye_recovered,
            "phase": self.phase,
            "policy_version": self.policy_version,
            "reason_codes": list(self.reason_codes),
            "refractive_canonicality": self.refractive_canonicality,
            "stabilization": self.stabilization.to_json_dict(),
            "structural_al_interpretability": self.structural_al_interpretability,
            "washout": self.washout.to_json_dict(),
        }


def _final_phase(
    *,
    washout: OrthoKWashoutAssessment,
    stabilization: OrthoKStabilizationAssessment,
) -> OrthoKPhase:
    if washout.stage == "no_ortho_k":
        return "no_ortho_k"
    if washout.stage == "on_treatment":
        return "on_treatment"
    if washout.stage == "early_washout":
        return "early_washout"
    if stabilization.native_eye_recovered:
        return "stabilized_off_treatment"
    return "unresolved_washout"


def evaluate_ortho_k_policy(
    *,
    current_or_recent_use: bool,
    orthokeratology_on_treatment: bool | None,
    washout_status: WashoutStatus,
    washout_hours: float | None,
    optical_contamination_status: OpticalContaminationStatus,
    config: OrthoKPolicyConfig | None = None,
) -> OrthoKPolicyAssessment:
    effective_config = OrthoKPolicyConfig() if config is None else config
    washout = assess_ortho_k_washout(
        current_or_recent_use=current_or_recent_use,
        orthokeratology_on_treatment=orthokeratology_on_treatment,
        washout_status=washout_status,
        washout_hours=washout_hours,
        config=effective_config.washout,
    )
    stabilization = assess_ortho_k_stabilization(
        washout=washout,
        optical_contamination_status=optical_contamination_status,
        config=effective_config.stabilization,
    )
    phase = _final_phase(washout=washout, stabilization=stabilization)

    can_use_native = phase in {"no_ortho_k", "stabilized_off_treatment"}
    flags: set[str] = set()
    if phase in {"on_treatment", "early_washout"} or optical_contamination_status in {"possible", "present"}:
        flags.add("ortho_k_optical_contamination")
    if phase in {"on_treatment", "early_washout", "unresolved_washout"}:
        flags.add("washout_incomplete")
    if current_or_recent_use and not stabilization.native_eye_recovered:
        flags.add("native_eye_not_recovered")

    reasons = set(washout.reason_codes) | set(stabilization.reason_codes) | flags
    if current_or_recent_use:
        reasons.add(f"ortho_k_phase_{phase}")

    return OrthoKPolicyAssessment(
        policy_version=effective_config.policy_version,
        phase=phase,
        washout=washout,
        stabilization=stabilization,
        structural_al_interpretability="supported",
        refractive_canonicality=("supported" if can_use_native else "blocked"),
        corneal_topographic_canonicality=("supported" if can_use_native else "blocked"),
        native_eye_recovered=stabilization.native_eye_recovered,
        can_use_ser_as_native=can_use_native,
        can_use_k_as_native=can_use_native,
        flags=tuple(sorted(flags)),
        reason_codes=tuple(sorted(reasons)),
    )


def resolve_structural_fit_keratometry_D(
    *,
    observed_keratometry_D: float | None,
    reference_keratometry_D: float,
    policy: OrthoKPolicyAssessment,
) -> float:
    """Return the K input admitted for structural fitting under ortho-k policy."""

    if not policy.can_use_k_as_native:
        return reference_keratometry_D
    if observed_keratometry_D is None:
        return reference_keratometry_D
    return observed_keratometry_D
