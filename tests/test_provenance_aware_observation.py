from math import isclose

from myopia_twin.model.minimal import MinimalState, observe_spherical_equivalent
from myopia_twin.observation import (
    ObservationDeviceMetadata,
    ObservationProvenance,
    ProvenanceAwareObservationOperator,
)
from myopia_twin.population.frozen import nominal_population_params_v1


def _canonical_devices() -> tuple[ObservationDeviceMetadata, ...]:
    return (
        ObservationDeviceMetadata(
            device_role="axial_length",
            manufacturer="DemoCorp",
            model="AXL-1000",
            software_version="3.2.1",
            site_device_id="AXL-01",
            operator_code="OP-17",
            measurement_order=1,
            time_of_day_local="09:10",
            harmonization_status="canonical_same_stack",
        ),
        ObservationDeviceMetadata(
            device_role="refraction",
            manufacturer="DemoCorp",
            model="REF-200",
            software_version="5.0.0",
            site_device_id="REF-03",
            operator_code="OP-17",
            measurement_order=2,
            time_of_day_local="09:25",
            harmonization_status="canonical_same_stack",
        ),
        ObservationDeviceMetadata(
            device_role="keratometry",
            manufacturer="DemoCorp",
            model="KER-300",
            software_version="2.4.0",
            site_device_id="KER-02",
            operator_code="OP-17",
            measurement_order=3,
            time_of_day_local="09:35",
            harmonization_status="canonical_same_stack",
        ),
    )


def test_provenance_operator_matches_canonical_observation_when_provenance_is_clean() -> None:
    population = nominal_population_params_v1()
    state = MinimalState(
        axial_length_mm=23.8,
        inhibition_mm_per_month=0.02,
        refractive_offset_D=28.1,
    )
    operator = ProvenanceAwareObservationOperator(ObservationProvenance(device_metadata=_canonical_devices()))

    observed = operator(state, population, keratometry_D=43.0)

    assert observed.axial_length_mm == state.axial_length_mm
    assert observed.spherical_equivalent_D == observe_spherical_equivalent(state, population)
    assert observed.overall_support_status == "supported"
    assert observed.reason_codes == ()


def test_provenance_operator_suppresses_refractive_channel_when_noncanonical() -> None:
    population = nominal_population_params_v1()
    state = MinimalState(
        axial_length_mm=24.1,
        inhibition_mm_per_month=0.01,
        refractive_offset_D=28.4,
    )
    operator = ProvenanceAwareObservationOperator(
        ObservationProvenance(
            device_metadata=_canonical_devices(),
            protocol_id="noncanonical_protocol",
            cycloplegia_status="partial",
            orthokeratology_current_or_recent=True,
            washout_status="incomplete",
            optical_contamination_status="present",
            device_axial_length_bias_mm=0.01,
        )
    )

    observed = operator(state, population, keratometry_D=41.5)

    assert isclose(observed.axial_length_mm, 24.11, abs_tol=1e-12)
    assert observed.spherical_equivalent_D is None
    assert "noncanonical_cycloplegia" in observed.reason_codes
    assert "ortho_k_washout_incomplete_or_unknown" in observed.reason_codes
    assert "device_axial_length_bias_declared" in observed.reason_codes
    assert observed.overall_support_status == "blocked"
