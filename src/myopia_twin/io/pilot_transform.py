from __future__ import annotations

from datetime import date
from typing import Any


def _parse_date(value: object) -> date | None:
    if value is None:
        return None
    if not isinstance(value, str):
        raise TypeError("date values must be ISO date strings or null")
    return date.fromisoformat(value)


def cycloplegia_flag_from_status(status: object) -> bool | None:
    if status == "complete":
        return True
    if status in {"partial", "none"}:
        return False
    if status == "unknown":
        return None
    raise ValueError(f"unsupported cycloplegia status for transform: {status!r}")


def canonical_patient_id(subject_profile: dict[str, Any]) -> str:
    patient_id = subject_profile.get("patient_id") or subject_profile.get("study_subject_id")
    if not isinstance(patient_id, str) or not patient_id.strip():
        raise ValueError("subject profile must provide patient_id or study_subject_id")
    return patient_id.strip()


def canonical_patient_base(subject_profile: dict[str, Any]) -> dict[str, object]:
    if "study_subject_id" not in subject_profile:
        raise ValueError("subject profile must include study_subject_id")
    if "parental_myopia_count" not in subject_profile:
        raise ValueError("subject profile must include parental_myopia_count")

    payload: dict[str, object] = {
        "patient_id": canonical_patient_id(subject_profile),
        "sex": subject_profile.get("sex", "unknown"),
        "parental_myopia_count": subject_profile["parental_myopia_count"],
    }
    if subject_profile.get("date_of_birth") is not None:
        payload["date_of_birth"] = subject_profile["date_of_birth"]
    if subject_profile.get("ethnicity_bucket") is not None:
        payload["ethnicity_bucket"] = subject_profile["ethnicity_bucket"]
    return payload


def patient_visit_from_pilot_visit(pilot_visit: dict[str, Any]) -> dict[str, object]:
    refraction_context = dict(pilot_visit["refraction_context"])
    treatment_context = dict(pilot_visit["treatment_context"])
    ortho_k_status = dict(treatment_context["ortho_k_status"])
    adherence_band = treatment_context.get("adherence_band")

    treatment_payload: dict[str, object] = {
        "class": treatment_context["current_treatment_class"],
    }
    if adherence_band != "not_applicable":
        treatment_payload["adherence_band"] = adherence_band
    if treatment_context.get("source_of_adherence") is not None:
        treatment_payload["source_of_adherence"] = treatment_context["source_of_adherence"]
    if treatment_context.get("adherence_source_instrument") is not None:
        treatment_payload["adherence_source_instrument"] = treatment_context["adherence_source_instrument"]

    cycloplegia_flag = cycloplegia_flag_from_status(refraction_context["cycloplegia_status"])
    eyes_payload = [
        {
            "axial_length_mm": eye.get("axial_length_mm"),
            "cycloplegia_flag": cycloplegia_flag,
            "eye": eye["eye"],
            "keratometry_D": eye.get("keratometry_D"),
            "spherical_equivalent_cycloplegic_D": eye["spherical_equivalent_D"],
        }
        for eye in pilot_visit["eyes"]
    ]

    return {
        "device_metadata": list(pilot_visit["device_metadata"]),
        "device_session_context": dict(pilot_visit["device_session_context"]),
        "environment_context": dict(pilot_visit["environment_context"]),
        "eyes": eyes_payload,
        "ortho_k_status": ortho_k_status,
        "refraction_context": {
            "canonical_deviation_reason": refraction_context["canonical_deviation_reason"],
            "cycloplegia_status": refraction_context["cycloplegia_status"],
            "cycloplegia_exception": dict(refraction_context["cycloplegia_exception"]),
            "refraction_class": refraction_context["refraction_class"],
        },
        "treatment": treatment_payload,
        "adverse_event_context": dict(pilot_visit["adverse_event_context"]),
        "visit_date": pilot_visit["visit_date"],
    }


def patient_longitudinal_from_pilot_visits(
    *,
    subject_profile: dict[str, Any],
    pilot_visits: list[dict[str, Any]],
) -> dict[str, object]:
    if not pilot_visits:
        raise ValueError("cannot build a patient_longitudinal payload without pilot visits")

    visits_sorted = sorted(
        pilot_visits,
        key=lambda item: (
            _parse_date(item.get("visit_date")),
            item.get("visit_order", 0),
            item.get("visit_id", ""),
        ),
    )

    payload = canonical_patient_base(subject_profile)
    payload["visits"] = [patient_visit_from_pilot_visit(visit) for visit in visits_sorted]
    return payload
