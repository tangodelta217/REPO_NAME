from __future__ import annotations

from dataclasses import dataclass

from myopia_twin.model.minimal import (
    MinimalState,
    PopulationParams,
    observe_axial_length,
    observe_spherical_equivalent,
)
from myopia_twin.observation.provenance import (
    DeviceRole,
    ObservationClass,
    ObservationProvenance,
    ObservationSupportStatus,
    device_lineage_complete,
    provenance_reason_codes,
)
from myopia_twin.observation.residuals import ObservationResidualTolerance, residual_tolerance_for_class
from myopia_twin.ortho_k.policy import evaluate_ortho_k_policy


@dataclass(frozen=True)
class ObservationChannelResult:
    channel: str
    observation_class: ObservationClass
    support_status: ObservationSupportStatus
    canonical_for_fit: bool
    partial_constraint_only: bool
    blocks_structural_claims: bool
    observed_value: float | None
    fit_value: float | None
    residual_tolerance: ObservationResidualTolerance
    reason_codes: tuple[str, ...]

    def to_json_dict(self) -> dict[str, object]:
        return {
            "blocks_structural_claims": self.blocks_structural_claims,
            "canonical_for_fit": self.canonical_for_fit,
            "channel": self.channel,
            "fit_value": self.fit_value,
            "observation_class": self.observation_class,
            "observed_value": self.observed_value,
            "partial_constraint_only": self.partial_constraint_only,
            "reason_codes": list(self.reason_codes),
            "residual_tolerance": self.residual_tolerance.to_json_dict(),
            "support_status": self.support_status,
        }


@dataclass(frozen=True)
class ObservationOperatorResult:
    provenance: ObservationProvenance
    overall_support_status: ObservationSupportStatus
    axial_length: ObservationChannelResult
    spherical_equivalent: ObservationChannelResult
    keratometry: ObservationChannelResult
    reason_codes: tuple[str, ...]

    @property
    def axial_length_mm(self) -> float | None:
        return self.axial_length.fit_value

    @property
    def spherical_equivalent_D(self) -> float | None:
        return self.spherical_equivalent.fit_value

    @property
    def keratometry_D(self) -> float | None:
        return self.keratometry.fit_value

    def to_json_dict(self) -> dict[str, object]:
        return {
            "channels": {
                "axial_length": self.axial_length.to_json_dict(),
                "keratometry": self.keratometry.to_json_dict(),
                "spherical_equivalent": self.spherical_equivalent.to_json_dict(),
            },
            "contract_version": "observation-operator-v1",
            "overall_support_status": self.overall_support_status,
            "provenance": self.provenance.to_json_dict(),
            "reason_codes": list(self.reason_codes),
        }


def _device(provenance: ObservationProvenance, role: DeviceRole):
    return provenance.device_for_role(role)


def _ortho_k_policy(provenance: ObservationProvenance):
    return evaluate_ortho_k_policy(
        current_or_recent_use=provenance.orthokeratology_current_or_recent,
        orthokeratology_on_treatment=provenance.orthokeratology_on_treatment,
        washout_status=provenance.washout_status,
        washout_hours=provenance.washout_hours,
        optical_contamination_status=provenance.optical_contamination_status,
    )


def _device_policy_decision(provenance: ObservationProvenance):
    from myopia_twin.io.device_harmonization import classify_device_harmonization

    return classify_device_harmonization(
        devices=provenance.device_metadata,
        mixed_device_with_previous_visits=provenance.session_metadata.mixed_device_with_previous_visits,
        software_changed_since_previous_visit=provenance.session_metadata.software_changed_since_previous_visit,
    )


def _channel_result(
    *,
    channel: str,
    observation_class: ObservationClass,
    support_status: ObservationSupportStatus,
    canonical_for_fit: bool,
    partial_constraint_only: bool,
    blocks_structural_claims: bool,
    observed_value: float | None,
    fit_value: float | None,
    reason_codes: set[str],
) -> ObservationChannelResult:
    return ObservationChannelResult(
        channel=channel,
        observation_class=observation_class,
        support_status=support_status,
        canonical_for_fit=canonical_for_fit,
        partial_constraint_only=partial_constraint_only,
        blocks_structural_claims=blocks_structural_claims,
        observed_value=observed_value,
        fit_value=fit_value,
        residual_tolerance=residual_tolerance_for_class(
            observation_class,
            channel=channel,  # type: ignore[arg-type]
        ),
        reason_codes=tuple(sorted(reason_codes)),
    )


def _axial_length_result(
    *,
    provenance: ObservationProvenance,
    state: MinimalState,
) -> ObservationChannelResult:
    reasons = set(provenance_reason_codes(provenance))
    observed_value = (
        observe_axial_length(state) + provenance.device_axial_length_bias_mm
        if provenance.axial_length_observable
        else None
    )
    device = _device(provenance, "axial_length")

    if observed_value is None:
        reasons.add("axial_length_channel_suppressed")
        return _channel_result(
            channel="axial_length",
            observation_class="UNKNOWN_PROVENANCE",
            support_status="blocked",
            canonical_for_fit=False,
            partial_constraint_only=False,
            blocks_structural_claims=True,
            observed_value=None,
            fit_value=None,
            reason_codes=reasons,
        )
    if device is None:
        reasons.add("axial_length_device_role_missing")
        return _channel_result(
            channel="axial_length",
            observation_class="UNKNOWN_PROVENANCE",
            support_status="blocked",
            canonical_for_fit=False,
            partial_constraint_only=False,
            blocks_structural_claims=True,
            observed_value=observed_value,
            fit_value=None,
            reason_codes=reasons,
        )
    if not device_lineage_complete(device):
        reasons.add("axial_length_device_lineage_incomplete")
        return _channel_result(
            channel="axial_length",
            observation_class="UNKNOWN_PROVENANCE",
            support_status="blocked",
            canonical_for_fit=False,
            partial_constraint_only=False,
            blocks_structural_claims=True,
            observed_value=observed_value,
            fit_value=None,
            reason_codes=reasons,
        )
    device_policy = _device_policy_decision(provenance)
    if device_policy.policy_status == "site_protocol_incomplete":
        reasons.add("site_protocol_incomplete")
        return _channel_result(
            channel="axial_length",
            observation_class="UNKNOWN_PROVENANCE",
            support_status="blocked",
            canonical_for_fit=False,
            partial_constraint_only=False,
            blocks_structural_claims=True,
            observed_value=observed_value,
            fit_value=None,
            reason_codes=reasons,
        )
    if device_policy.support_for("axial_length") == "blocked":
        reasons.add("axial_length_mixed_unharmonized")
        return _channel_result(
            channel="axial_length",
            observation_class="AL_MIXED_DEVICE",
            support_status="blocked",
            canonical_for_fit=False,
            partial_constraint_only=False,
            blocks_structural_claims=True,
            observed_value=observed_value,
            fit_value=None,
            reason_codes=reasons,
        )
    if device_policy.support_for("axial_length") == "supported":
        return _channel_result(
            channel="axial_length",
            observation_class="AL_CANONICAL_SAME_DEVICE",
            support_status="supported",
            canonical_for_fit=True,
            partial_constraint_only=False,
            blocks_structural_claims=False,
            observed_value=observed_value,
            fit_value=observed_value,
            reason_codes=reasons,
        )
    reasons.add("axial_length_device_policy_review")
    if device_policy.mixed_device_session:
        reasons.add("axial_length_mixed_device")
    return _channel_result(
        channel="axial_length",
        observation_class="AL_MIXED_DEVICE",
        support_status="low_confidence",
        canonical_for_fit=False,
        partial_constraint_only=True,
        blocks_structural_claims=False,
        observed_value=observed_value,
        fit_value=observed_value,
        reason_codes=reasons,
    )


def _spherical_equivalent_result(
    *,
    provenance: ObservationProvenance,
    state: MinimalState,
    population: PopulationParams,
) -> ObservationChannelResult:
    reasons = set(provenance_reason_codes(provenance))
    ortho_k_policy = _ortho_k_policy(provenance)
    observed_value = (
        observe_spherical_equivalent(state, population) + provenance.refractive_bias_D
        if provenance.spherical_equivalent_observable
        else None
    )
    device = _device(provenance, "refraction")

    if observed_value is None:
        reasons.add("spherical_equivalent_channel_suppressed")
        return _channel_result(
            channel="spherical_equivalent",
            observation_class="UNKNOWN_PROVENANCE",
            support_status="blocked",
            canonical_for_fit=False,
            partial_constraint_only=False,
            blocks_structural_claims=True,
            observed_value=None,
            fit_value=None,
            reason_codes=reasons,
        )
    if device is None:
        reasons.add("refraction_device_role_missing")
        return _channel_result(
            channel="spherical_equivalent",
            observation_class="UNKNOWN_PROVENANCE",
            support_status="blocked",
            canonical_for_fit=False,
            partial_constraint_only=False,
            blocks_structural_claims=True,
            observed_value=observed_value,
            fit_value=None,
            reason_codes=reasons,
        )
    if not device_lineage_complete(device):
        reasons.add("refraction_device_lineage_incomplete")
        return _channel_result(
            channel="spherical_equivalent",
            observation_class="UNKNOWN_PROVENANCE",
            support_status="blocked",
            canonical_for_fit=False,
            partial_constraint_only=False,
            blocks_structural_claims=True,
            observed_value=observed_value,
            fit_value=None,
            reason_codes=reasons,
        )
    if not ortho_k_policy.can_use_ser_as_native:
        reasons.add("ser_ortho_k_contaminated")
        return _channel_result(
            channel="spherical_equivalent",
            observation_class="SER_ORTHO_K_CONTAMINATED",
            support_status="blocked",
            canonical_for_fit=False,
            partial_constraint_only=False,
            blocks_structural_claims=True,
            observed_value=observed_value,
            fit_value=None,
            reason_codes=reasons,
        )
    if provenance.cycloplegia_status != "complete":
        reasons.add("ser_noncycloplegic")
        return _channel_result(
            channel="spherical_equivalent",
            observation_class="SER_NONCYCLO",
            support_status="low_confidence",
            canonical_for_fit=False,
            partial_constraint_only=True,
            blocks_structural_claims=True,
            observed_value=observed_value,
            fit_value=None,
            reason_codes=reasons,
        )
    if provenance.refraction_class != "canonical" or provenance.protocol_id != "canonical_protocol":
        reasons.add("ser_noncanonical_protocol")
        return _channel_result(
            channel="spherical_equivalent",
            observation_class="UNKNOWN_PROVENANCE",
            support_status="blocked",
            canonical_for_fit=False,
            partial_constraint_only=False,
            blocks_structural_claims=True,
            observed_value=observed_value,
            fit_value=None,
            reason_codes=reasons,
        )
    device_policy = _device_policy_decision(provenance)
    if device_policy.support_for("spherical_equivalent") == "blocked":
        reasons.add("spherical_equivalent_device_policy_blocked")
        return _channel_result(
            channel="spherical_equivalent",
            observation_class="UNKNOWN_PROVENANCE",
            support_status="blocked",
            canonical_for_fit=False,
            partial_constraint_only=False,
            blocks_structural_claims=True,
            observed_value=observed_value,
            fit_value=None,
            reason_codes=reasons,
        )
    if device_policy.support_for("spherical_equivalent") == "low_confidence":
        reasons.add("spherical_equivalent_device_policy_review")
        return _channel_result(
            channel="spherical_equivalent",
            observation_class="SER_CYCLO_CANONICAL",
            support_status="low_confidence",
            canonical_for_fit=False,
            partial_constraint_only=True,
            blocks_structural_claims=False,
            observed_value=observed_value,
            fit_value=observed_value,
            reason_codes=reasons,
        )
    return _channel_result(
        channel="spherical_equivalent",
        observation_class="SER_CYCLO_CANONICAL",
        support_status="supported",
        canonical_for_fit=True,
        partial_constraint_only=False,
        blocks_structural_claims=False,
        observed_value=observed_value,
        fit_value=observed_value,
        reason_codes=reasons,
    )


def _keratometry_result(
    *,
    provenance: ObservationProvenance,
    keratometry_D: float | None,
) -> ObservationChannelResult:
    reasons = set(provenance_reason_codes(provenance))
    ortho_k_policy = _ortho_k_policy(provenance)
    observed_value = (
        None
        if keratometry_D is None or not provenance.keratometry_observable
        else keratometry_D + provenance.keratometry_bias_D
    )
    device = _device(provenance, "keratometry")

    if observed_value is None:
        reasons.add("keratometry_channel_suppressed")
        return _channel_result(
            channel="keratometry",
            observation_class="UNKNOWN_PROVENANCE",
            support_status="blocked",
            canonical_for_fit=False,
            partial_constraint_only=False,
            blocks_structural_claims=False,
            observed_value=None,
            fit_value=None,
            reason_codes=reasons,
        )
    if device is None:
        reasons.add("keratometry_device_role_missing")
        return _channel_result(
            channel="keratometry",
            observation_class="UNKNOWN_PROVENANCE",
            support_status="low_confidence",
            canonical_for_fit=False,
            partial_constraint_only=True,
            blocks_structural_claims=False,
            observed_value=observed_value,
            fit_value=observed_value,
            reason_codes=reasons,
        )
    if not device_lineage_complete(device):
        reasons.add("keratometry_device_lineage_incomplete")
        return _channel_result(
            channel="keratometry",
            observation_class="UNKNOWN_PROVENANCE",
            support_status="low_confidence",
            canonical_for_fit=False,
            partial_constraint_only=True,
            blocks_structural_claims=False,
            observed_value=observed_value,
            fit_value=observed_value,
            reason_codes=reasons,
        )
    if not ortho_k_policy.can_use_k_as_native:
        reasons.add("keratometry_ortho_k_on_treatment")
        return _channel_result(
            channel="keratometry",
            observation_class="K_ORTHO_K_ON_TREATMENT",
            support_status="low_confidence",
            canonical_for_fit=False,
            partial_constraint_only=True,
            blocks_structural_claims=False,
            observed_value=observed_value,
            fit_value=None,
            reason_codes=reasons,
        )
    device_policy = _device_policy_decision(provenance)
    if device_policy.support_for("keratometry") == "blocked":
        reasons.add("keratometry_device_policy_blocked")
        return _channel_result(
            channel="keratometry",
            observation_class="UNKNOWN_PROVENANCE",
            support_status="blocked",
            canonical_for_fit=False,
            partial_constraint_only=False,
            blocks_structural_claims=False,
            observed_value=observed_value,
            fit_value=None,
            reason_codes=reasons,
        )
    if device_policy.support_for("keratometry") == "low_confidence":
        reasons.add("keratometry_device_policy_review")
        return _channel_result(
            channel="keratometry",
            observation_class="K_CANONICAL",
            support_status="low_confidence",
            canonical_for_fit=False,
            partial_constraint_only=True,
            blocks_structural_claims=False,
            observed_value=observed_value,
            fit_value=observed_value,
            reason_codes=reasons,
        )
    return _channel_result(
        channel="keratometry",
        observation_class="K_CANONICAL",
        support_status="supported",
        canonical_for_fit=True,
        partial_constraint_only=False,
        blocks_structural_claims=False,
        observed_value=observed_value,
        fit_value=observed_value,
        reason_codes=reasons,
    )


def _overall_status(*channels: ObservationChannelResult) -> ObservationSupportStatus:
    if any(item.blocks_structural_claims and item.support_status != "supported" for item in channels):
        return "blocked"
    if any(item.support_status == "blocked" for item in channels):
        return "blocked"
    if any(item.support_status == "low_confidence" for item in channels):
        return "low_confidence"
    return "supported"


@dataclass(frozen=True)
class ObservationOperator:
    provenance: ObservationProvenance

    def __call__(
        self,
        state: MinimalState,
        population: PopulationParams,
        *,
        keratometry_D: float | None = None,
    ) -> ObservationOperatorResult:
        axial = _axial_length_result(provenance=self.provenance, state=state)
        spherical = _spherical_equivalent_result(
            provenance=self.provenance,
            state=state,
            population=population,
        )
        keratometry = _keratometry_result(
            provenance=self.provenance,
            keratometry_D=keratometry_D,
        )
        overall = _overall_status(axial, spherical, keratometry)
        reason_codes = sorted(
            set(axial.reason_codes)
            | set(spherical.reason_codes)
            | set(keratometry.reason_codes)
        )
        return ObservationOperatorResult(
            provenance=self.provenance,
            overall_support_status=overall,
            axial_length=axial,
            spherical_equivalent=spherical,
            keratometry=keratometry,
            reason_codes=tuple(reason_codes),
        )


ProvenanceAwareObservation = ObservationOperatorResult
ProvenanceAwareObservationOperator = ObservationOperator
