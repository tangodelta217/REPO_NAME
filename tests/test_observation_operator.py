from __future__ import annotations

from myopia_twin.model.minimal import MinimalState
from myopia_twin.observation import (
    ObservationDeviceMetadata,
    ObservationOperator,
    ObservationProvenance,
    ObservationSessionMetadata,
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


def _state() -> MinimalState:
    return MinimalState(
        axial_length_mm=23.8,
        inhibition_mm_per_month=0.02,
        refractive_offset_D=28.1,
    )


def test_clean_provenance_is_supported_and_canonical() -> None:
    result = ObservationOperator(
        ObservationProvenance(device_metadata=_canonical_devices())
    )(
        _state(),
        nominal_population_params_v1(),
        keratometry_D=43.0,
    )

    assert result.overall_support_status == "supported"
    assert result.axial_length.observation_class == "AL_CANONICAL_SAME_DEVICE"
    assert result.spherical_equivalent.observation_class == "SER_CYCLO_CANONICAL"
    assert result.keratometry.observation_class == "K_CANONICAL"
    assert result.spherical_equivalent.canonical_for_fit


def test_mixed_device_al_is_explicitly_marked_low_confidence() -> None:
    axial_mixed = ObservationDeviceMetadata(
        device_role="axial_length",
        manufacturer="DemoCorp",
        model="AXL-2000",
        software_version="4.0.0",
        site_device_id="AXL-02",
        operator_code="OP-19",
        measurement_order=1,
        time_of_day_local="10:10",
        harmonization_status="harmonized_cross_stack",
    )
    _, refraction, keratometry = _canonical_devices()
    result = ObservationOperator(
        ObservationProvenance(
            device_metadata=(axial_mixed, refraction, keratometry),
            session_metadata=ObservationSessionMetadata(
                mixed_device_with_previous_visits=True,
                software_changed_since_previous_visit=False,
            ),
        )
    )(
        _state(),
        nominal_population_params_v1(),
        keratometry_D=43.0,
    )

    assert result.overall_support_status == "low_confidence"
    assert result.axial_length.observation_class == "AL_MIXED_DEVICE"
    assert result.axial_length.support_status == "low_confidence"
    assert result.axial_length.residual_tolerance.nominal_sigma == 0.08
    assert "axial_length_mixed_device" in result.axial_length.reason_codes


def test_noncycloplegic_ser_cannot_be_canonical() -> None:
    result = ObservationOperator(
        ObservationProvenance(
            device_metadata=_canonical_devices(),
            refraction_class="noncanonical",
            cycloplegia_status="none",
        )
    )(
        _state(),
        nominal_population_params_v1(),
        keratometry_D=43.0,
    )

    assert result.overall_support_status == "blocked"
    assert result.spherical_equivalent.observation_class == "SER_NONCYCLO"
    assert not result.spherical_equivalent.canonical_for_fit
    assert result.spherical_equivalent.residual_tolerance.nominal_sigma == 0.75
    assert result.spherical_equivalent.fit_value is None


def test_ortho_k_on_treatment_blocks_structural_ser() -> None:
    result = ObservationOperator(
        ObservationProvenance(
            device_metadata=_canonical_devices(),
            orthokeratology_current_or_recent=True,
            orthokeratology_on_treatment=True,
            washout_status="incomplete",
            washout_hours=0.0,
            optical_contamination_status="present",
        )
    )(
        _state(),
        nominal_population_params_v1(),
        keratometry_D=41.5,
    )

    assert result.overall_support_status == "blocked"
    assert result.spherical_equivalent.observation_class == "SER_ORTHO_K_CONTAMINATED"
    assert result.spherical_equivalent.support_status == "blocked"
    assert result.spherical_equivalent.residual_tolerance.nominal_sigma == 1.0
    assert result.spherical_equivalent.fit_value is None
    assert result.keratometry.observation_class == "K_ORTHO_K_ON_TREATMENT"
    assert result.keratometry.support_status == "low_confidence"
    assert result.keratometry.fit_value is None
    assert "native_eye_not_recovered" in result.reason_codes


def test_stabilized_post_washout_restores_native_ser_and_k() -> None:
    result = ObservationOperator(
        ObservationProvenance(
            device_metadata=_canonical_devices(),
            orthokeratology_current_or_recent=True,
            orthokeratology_on_treatment=False,
            washout_status="complete",
            washout_hours=96.0,
            optical_contamination_status="none",
        )
    )(
        _state(),
        nominal_population_params_v1(),
        keratometry_D=42.25,
    )

    assert result.overall_support_status == "supported"
    assert result.spherical_equivalent.observation_class == "SER_CYCLO_CANONICAL"
    assert result.spherical_equivalent.canonical_for_fit
    assert result.keratometry.observation_class == "K_CANONICAL"
    assert result.keratometry.canonical_for_fit
