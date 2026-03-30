from myopia_twin.io.patient_loader import normalize_patient_payload
from myopia_twin.io.regime_classifier import classify_patient_regimes


def _canonical_visit_metadata() -> dict[str, object]:
    return {
        "refraction_context": {
            "refraction_class": "canonical",
            "cycloplegia_status": "complete",
            "canonical_deviation_reason": None,
        },
        "device_session_context": {
            "mixed_device_with_previous_visits": False,
            "software_changed_since_previous_visit": False,
        },
        "device_metadata": [
            {
                "device_role": "axial_length",
                "manufacturer": "DemoCorp",
                "model": "AXL-1000",
                "software_version": "3.2.1",
                "site_device_id": "AXL-MAD-01",
                "operator_code": "OP-17",
                "measurement_order": 1,
                "time_of_day_local": "09:10",
                "harmonization_status": "canonical_same_stack",
            },
            {
                "device_role": "refraction",
                "manufacturer": "DemoCorp",
                "model": "REF-200",
                "software_version": "5.0.0",
                "site_device_id": "REF-MAD-03",
                "operator_code": "OP-17",
                "measurement_order": 2,
                "time_of_day_local": "09:25",
                "harmonization_status": "canonical_same_stack",
            },
            {
                "device_role": "keratometry",
                "manufacturer": "DemoCorp",
                "model": "KER-300",
                "software_version": "2.4.0",
                "site_device_id": "KER-MAD-02",
                "operator_code": "OP-17",
                "measurement_order": 3,
                "time_of_day_local": "09:35",
                "harmonization_status": "canonical_same_stack",
            },
        ],
        "ortho_k_status": {
            "current_or_recent_use": False,
            "washout_status": "not_applicable",
            "washout_hours": None,
            "optical_contamination_status": "none",
        },
    }


def _payload_for_regime(
    *,
    include_axial: bool,
    include_keratometry: bool,
    explicit_treatment: bool,
    canonical_metadata: bool = False,
    cycloplegia_flag: bool | None = True,
) -> dict[str, object]:
    visits = []
    for visit_date, se, al in (
        ("2024-01-15", -1.0, 23.40),
        ("2024-07-15", -1.4, 23.58),
        ("2025-01-15", -1.8, 23.73),
    ):
        eye: dict[str, object] = {
            "eye": "OD",
            "spherical_equivalent_cycloplegic_D": se,
            "cycloplegia_flag": cycloplegia_flag,
        }
        if include_axial:
            eye["axial_length_mm"] = al
        if include_keratometry:
            eye["keratometry_D"] = 43.0
        visit: dict[str, object] = {
            "visit_date": visit_date,
            "eyes": [eye],
        }
        if canonical_metadata:
            visit.update(_canonical_visit_metadata())
        if explicit_treatment:
            visit["treatment"] = {
                "class": "observation" if visit_date == "2024-01-15" else "atropine",
                "adherence_band": "high",
                "atropine_concentration_percent": 0.01,
            }
        visits.append(visit)
    return {
        "patient_id": "demo-regime",
        "date_of_birth": "2015-01-15",
        "sex": "female",
        "parental_myopia_count": 1,
        "visits": visits,
    }


def test_classifier_identifies_regime_b_when_only_se_and_keratometry_exist() -> None:
    record = normalize_patient_payload(
        _payload_for_regime(
            include_axial=False,
            include_keratometry=True,
            explicit_treatment=False,
            canonical_metadata=True,
        )
    )

    classification = classify_patient_regimes(record)

    assert classification.eyes[0].regime == "B"
    assert not classification.eyes[0].supported_for_individual_fit
    assert classification.eyes[0].unsupported_reason == "regime_b_without_axial_length"


def test_classifier_identifies_regime_c_without_explicit_treatment_history() -> None:
    record = normalize_patient_payload(
        _payload_for_regime(
            include_axial=True,
            include_keratometry=False,
            explicit_treatment=False,
            canonical_metadata=True,
        )
    )

    classification = classify_patient_regimes(record)

    assert classification.eyes[0].regime == "C"
    assert classification.eyes[0].supported_for_individual_fit
    assert classification.eyes[0].fit_support_preview is not None
    assert classification.eyes[0].fit_support_preview.q_eff_supported


def test_classifier_identifies_regime_d_and_flags_xi_support_requirements() -> None:
    record = normalize_patient_payload(
        _payload_for_regime(
            include_axial=True,
            include_keratometry=False,
            explicit_treatment=True,
            canonical_metadata=True,
        )
    )

    classification = classify_patient_regimes(record)
    eye = classification.eyes[0]

    assert eye.regime == "D"
    assert eye.supported_for_individual_fit
    assert eye.fit_support_preview is not None
    assert eye.fit_support_preview.xi_supported
    assert "response_gain_mm_per_month" in eye.inferable_parameters


def test_classifier_blocks_fit_when_cycloplegia_is_not_complete() -> None:
    payload = _payload_for_regime(
        include_axial=True,
        include_keratometry=False,
        explicit_treatment=False,
        canonical_metadata=True,
        cycloplegia_flag=False,
    )
    for visit in payload["visits"]:
        visit["refraction_context"] = {
            "refraction_class": "noncanonical",
            "cycloplegia_status": "none",
            "canonical_deviation_reason": "no_cycloplegia",
        }
    record = normalize_patient_payload(payload)

    classification = classify_patient_regimes(record)
    eye = classification.eyes[0]

    assert eye.regime == "C"
    assert not eye.supported_for_individual_fit
    assert eye.unsupported_reason == "cycloplegia_incomplete"
    assert "cycloplegia_incomplete" in eye.confidence_flags


def test_classifier_blocks_fit_when_observational_device_metadata_is_missing() -> None:
    record = normalize_patient_payload(
        _payload_for_regime(
            include_axial=True,
            include_keratometry=False,
            explicit_treatment=False,
            canonical_metadata=False,
        )
    )

    classification = classify_patient_regimes(record)
    eye = classification.eyes[0]

    assert eye.regime == "C"
    assert not eye.supported_for_individual_fit
    assert eye.unsupported_reason == "device_metadata_incomplete"
    assert "device_metadata_incomplete" in eye.confidence_flags
