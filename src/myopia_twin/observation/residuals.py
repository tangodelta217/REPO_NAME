from __future__ import annotations

from dataclasses import dataclass

from myopia_twin.observation.provenance import ObservationClass, ObservationChannel


@dataclass(frozen=True)
class ObservationResidualTolerance:
    observation_class: ObservationClass
    channel: ObservationChannel
    unit: str
    nominal_sigma: float | None
    heteroscedastic_hooks: tuple[str, ...]
    notes: str

    def to_json_dict(self) -> dict[str, object]:
        return {
            "channel": self.channel,
            "heteroscedastic_hooks": list(self.heteroscedastic_hooks),
            "nominal_sigma": self.nominal_sigma,
            "notes": self.notes,
            "observation_class": self.observation_class,
            "unit": self.unit,
        }


_TOLERANCES: dict[ObservationClass, ObservationResidualTolerance] = {
    "AL_CANONICAL_SAME_DEVICE": ObservationResidualTolerance(
        observation_class="AL_CANONICAL_SAME_DEVICE",
        channel="axial_length",
        unit="mm",
        nominal_sigma=0.05,
        heteroscedastic_hooks=("device_stack", "operator_session"),
        notes="Design-frozen baseline AL residual for canonical same-stack acquisition.",
    ),
    "AL_MIXED_DEVICE": ObservationResidualTolerance(
        observation_class="AL_MIXED_DEVICE",
        channel="axial_length",
        unit="mm",
        nominal_sigma=0.08,
        heteroscedastic_hooks=("device_stack", "harmonization", "operator_session"),
        notes="Operationally widened AL residual for harmonized or mixed-device contexts.",
    ),
    "SER_CYCLO_CANONICAL": ObservationResidualTolerance(
        observation_class="SER_CYCLO_CANONICAL",
        channel="spherical_equivalent",
        unit="D",
        nominal_sigma=0.50,
        heteroscedastic_hooks=("cycloplegia", "device_stack", "operator_session"),
        notes="Canonical cycloplegic SER residual used by the current constrained fitter.",
    ),
    "SER_NONCYCLO": ObservationResidualTolerance(
        observation_class="SER_NONCYCLO",
        channel="spherical_equivalent",
        unit="D",
        nominal_sigma=0.75,
        heteroscedastic_hooks=("cycloplegia", "device_stack", "operator_session"),
        notes="Partial-only SER class; kept for degraded audit hooks, not canonical structural fitting.",
    ),
    "SER_ORTHO_K_CONTAMINATED": ObservationResidualTolerance(
        observation_class="SER_ORTHO_K_CONTAMINATED",
        channel="spherical_equivalent",
        unit="D",
        nominal_sigma=1.00,
        heteroscedastic_hooks=("ortho_k_contamination", "washout"),
        notes="Blocked for canonical structural claims; tolerance retained only as an explicit hook.",
    ),
    "K_CANONICAL": ObservationResidualTolerance(
        observation_class="K_CANONICAL",
        channel="keratometry",
        unit="D",
        nominal_sigma=0.25,
        heteroscedastic_hooks=("device_stack", "operator_session"),
        notes="Canonical keratometry tolerance for exogenous n_ref support.",
    ),
    "K_ORTHO_K_ON_TREATMENT": ObservationResidualTolerance(
        observation_class="K_ORTHO_K_ON_TREATMENT",
        channel="keratometry",
        unit="D",
        nominal_sigma=0.50,
        heteroscedastic_hooks=("ortho_k_contamination", "washout"),
        notes="Partial-only keratometry class under active/recent ortho-k corneal modification.",
    ),
    "UNKNOWN_PROVENANCE": ObservationResidualTolerance(
        observation_class="UNKNOWN_PROVENANCE",
        channel="axial_length",
        unit="mixed",
        nominal_sigma=None,
        heteroscedastic_hooks=("unknown_provenance",),
        notes="No canonical residual assigned until provenance is resolved.",
    ),
}


def residual_tolerance_for_class(
    observation_class: ObservationClass,
    *,
    channel: ObservationChannel | None = None,
) -> ObservationResidualTolerance:
    tolerance = _TOLERANCES[observation_class]
    if observation_class != "UNKNOWN_PROVENANCE" or channel is None:
        return tolerance
    return ObservationResidualTolerance(
        observation_class=observation_class,
        channel=channel,
        unit=tolerance.unit,
        nominal_sigma=tolerance.nominal_sigma,
        heteroscedastic_hooks=tolerance.heteroscedastic_hooks,
        notes=tolerance.notes,
    )
