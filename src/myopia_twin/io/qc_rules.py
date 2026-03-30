from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Literal

from myopia_twin.io.device_harmonization import classify_device_harmonization
from myopia_twin.io._generated_clinical_rules import (
    DEVICE_ROLE_COVERAGE_FLAGS,
    QUALITY_FLAGS_BLOCKING,
    QUALITY_FLAGS_NONBLOCKING,
    REQUIRED_DEVICE_METADATA_FIELDS,
)
from myopia_twin.ortho_k.policy import evaluate_ortho_k_policy

QualitySeverity = Literal["blocking", "nonblocking"]
QcStatus = Literal["pass", "warning", "block"]


@dataclass(frozen=True)
class QcIssue:
    code: str
    severity: QualitySeverity
    message: str

    @property
    def blocking(self) -> bool:
        return self.severity == "blocking"

    def to_json_dict(self) -> dict[str, object]:
        return {
            "blocking": self.blocking,
            "code": self.code,
            "message": self.message,
            "severity": self.severity,
        }


@dataclass(frozen=True)
class PilotVisitQcResult:
    status: QcStatus
    canonical_for_model_conditioned_use: bool
    derived_quality_flags: tuple[str, ...]
    missing_required_quality_flags: tuple[str, ...]
    blocking_issues: tuple[QcIssue, ...]
    nonblocking_issues: tuple[QcIssue, ...]

    def to_json_dict(self) -> dict[str, object]:
        return {
            "blocking_issues": [item.to_json_dict() for item in self.blocking_issues],
            "canonical_for_model_conditioned_use": self.canonical_for_model_conditioned_use,
            "derived_quality_flags": list(self.derived_quality_flags),
            "missing_required_quality_flags": list(self.missing_required_quality_flags),
            "nonblocking_issues": [item.to_json_dict() for item in self.nonblocking_issues],
            "status": self.status,
        }


def _device_entries(payload: dict[str, Any]) -> tuple[dict[str, Any], ...]:
    entries = payload.get("device_metadata", [])
    return tuple(item for item in entries if isinstance(item, dict))


def _eye_entries(payload: dict[str, Any]) -> tuple[dict[str, Any], ...]:
    entries = payload.get("eyes", [])
    return tuple(item for item in entries if isinstance(item, dict))


def _nonempty_text(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _unique_positive_integers(values: tuple[object, ...]) -> bool:
    if not values:
        return False
    if any(not isinstance(value, int) or value < 1 for value in values):
        return False
    return len(set(values)) == len(values)


def derive_observational_quality_flags(
    *,
    refraction_class: object,
    cycloplegia_status: object,
    current_or_recent_ortho_k: bool,
    washout_status: object,
    washout_hours: object,
    optical_contamination_status: object,
    current_treatment_class: object | None,
    mixed_device_with_previous_visits: bool,
    software_changed_since_previous_visit: bool,
    devices: tuple[dict[str, Any], ...],
    eyes: tuple[dict[str, Any], ...],
    source_of_adherence: object | None = None,
) -> tuple[str, ...]:
    flags: set[str] = set()
    device_roles = {
        device.get("device_role")
        for device in devices
        if _nonempty_text(device.get("device_role"))
    }

    if refraction_class == "canonical":
        flags.add("canonical_refraction")
    elif refraction_class == "noncanonical":
        flags.add("noncanonical_refraction")

    if devices and all(
        all(
            _nonempty_text(device.get(field_name))
            for field_name in ("manufacturer", "model", "site_device_id", "device_role")
        )
        for device in devices
    ):
        flags.add("device_metadata_recorded")

    if devices and all(_nonempty_text(device.get("software_version")) for device in devices):
        flags.add("software_version_recorded")

    if devices and all(_nonempty_text(device.get("operator_code")) for device in devices):
        flags.add("operator_recorded")

    measurement_orders = tuple(device.get("measurement_order") for device in devices)
    if _unique_positive_integers(measurement_orders):
        flags.add("measurement_order_recorded")

    if devices and all(_nonempty_text(device.get("time_of_day_local")) for device in devices):
        flags.add("time_of_day_recorded")

    if isinstance(source_of_adherence, str) and source_of_adherence not in {"", "unknown"}:
        flags.add("adherence_source_recorded")

    decision = classify_device_harmonization(
        devices=devices,
        mixed_device_with_previous_visits=bool(mixed_device_with_previous_visits),
        software_changed_since_previous_visit=bool(software_changed_since_previous_visit),
    )
    if decision.mixed_device_session:
        flags.add("mixed_device_session")
    if decision.software_changed_since_previous_visit:
        flags.add("software_changed_since_previous_visit")
    if decision.requires_harmonization_review:
        flags.add("device_harmonization_required")

    if any(eye.get("axial_length_mm") is None for eye in eyes):
        flags.add("missing_axial_length")
    if any(eye.get("keratometry_D") is None for eye in eyes):
        flags.add("missing_keratometry")
    if len(eyes) < 2:
        flags.add("partial_eye_coverage")
    if devices and eyes and "refraction" not in device_roles:
        flags.add(DEVICE_ROLE_COVERAGE_FLAGS[0])
    if devices and any(eye.get("axial_length_mm") is not None for eye in eyes) and "axial_length" not in device_roles:
        flags.add(DEVICE_ROLE_COVERAGE_FLAGS[1])
    if devices and any(eye.get("keratometry_D") is not None for eye in eyes) and "keratometry" not in device_roles:
        flags.add(DEVICE_ROLE_COVERAGE_FLAGS[2])

    if cycloplegia_status in {"partial", "none", "unknown"}:
        flags.add("cycloplegia_incomplete")

    ortho_k_policy = evaluate_ortho_k_policy(
        current_or_recent_use=current_or_recent_ortho_k,
        orthokeratology_on_treatment=(current_treatment_class == "orthokeratology"),
        washout_status=washout_status if isinstance(washout_status, str) else "unknown",
        washout_hours=washout_hours if isinstance(washout_hours, (int, float)) else None,
        optical_contamination_status=(
            optical_contamination_status if isinstance(optical_contamination_status, str) else "unknown"
        ),
    )
    contamination_status = optical_contamination_status
    current_or_recent_use = current_or_recent_ortho_k
    if "washout_incomplete" in ortho_k_policy.flags or washout_status == "incomplete":
        flags.add("washout_incomplete")
    if contamination_status in {"possible", "present"}:
        flags.add("ortho_k_optical_contamination")
    if current_or_recent_use and washout_status != "complete" and refraction_class == "canonical":
        flags.add("ortho_k_optical_contamination")
    if "native_eye_not_recovered" in ortho_k_policy.flags:
        flags.add("native_eye_not_recovered")

    return tuple(sorted(flags))


def longitudinal_blocking_confidence_flags(
    *,
    derived_flags: tuple[str, ...],
    devices: tuple[dict[str, Any], ...],
) -> tuple[str, ...]:
    flags: set[str] = set()
    derived = set(derived_flags)

    if "noncanonical_refraction" in derived:
        flags.add("noncanonical_refraction")
    if "cycloplegia_incomplete" in derived:
        flags.add("cycloplegia_incomplete")
    if "device_metadata_recorded" not in derived:
        flags.add("device_metadata_incomplete")
    if set(DEVICE_ROLE_COVERAGE_FLAGS).intersection(derived):
        flags.add("device_role_coverage_incomplete")
    if "software_version_recorded" not in derived:
        flags.add("software_version_missing")
    if "measurement_order_recorded" not in derived:
        flags.add("measurement_order_missing")
    if "time_of_day_recorded" not in derived:
        flags.add("time_of_day_missing")
    if "operator_recorded" not in derived:
        flags.add("operator_metadata_missing")
    if "washout_incomplete" in derived:
        flags.add("washout_incomplete")
    if "native_eye_not_recovered" in derived:
        flags.add("native_eye_not_recovered")
    if "ortho_k_optical_contamination" in derived:
        flags.add("ortho_k_optical_contamination")
    if any(device.get("harmonization_status") == "mixed_unharmonized" for device in devices):
        flags.add("mixed_device_without_harmonization")

    return tuple(sorted(flags))


def longitudinal_warning_confidence_flags(
    *,
    derived_flags: tuple[str, ...],
) -> tuple[str, ...]:
    derived = set(derived_flags)
    flags = {
        name
        for name in (
            "mixed_device_session",
            "software_changed_since_previous_visit",
            "device_harmonization_required",
            "missing_keratometry",
            "partial_eye_coverage",
        )
        if name in derived
    }
    return tuple(sorted(flags))


def derive_quality_flags(payload: dict[str, Any]) -> tuple[str, ...]:
    refraction_context = payload.get("refraction_context", {})
    treatment_context = payload.get("treatment_context", {})
    ortho_k_status = treatment_context.get("ortho_k_status", {})
    cycloplegia_exception = refraction_context.get("cycloplegia_exception", {})
    device_context = payload.get("device_session_context", {})
    devices = _device_entries(payload)
    eyes = _eye_entries(payload)
    return derive_observational_quality_flags(
        refraction_class=refraction_context.get("refraction_class"),
        cycloplegia_status=refraction_context.get("cycloplegia_status"),
        current_or_recent_ortho_k=bool(ortho_k_status.get("current_or_recent_use")),
        washout_status=ortho_k_status.get("washout_status"),
        washout_hours=ortho_k_status.get("washout_hours"),
        optical_contamination_status=ortho_k_status.get("optical_contamination_status"),
        current_treatment_class=treatment_context.get("current_treatment_class"),
        mixed_device_with_previous_visits=bool(device_context.get("mixed_device_with_previous_visits")),
        software_changed_since_previous_visit=bool(device_context.get("software_changed_since_previous_visit")),
        devices=devices,
        eyes=eyes,
        source_of_adherence=treatment_context.get("source_of_adherence"),
    )


def evaluate_pilot_visit_qc(payload: dict[str, Any]) -> PilotVisitQcResult:
    declared_flags = set(payload.get("quality_flags", []))
    derived_flags = set(derive_quality_flags(payload))
    blocking_issues: list[QcIssue] = []
    nonblocking_issues: list[QcIssue] = []

    devices = _device_entries(payload)
    eyes = _eye_entries(payload)
    refraction_context = payload.get("refraction_context", {})
    cycloplegia_exception = refraction_context.get("cycloplegia_exception", {})
    treatment_context = payload.get("treatment_context", {})
    ortho_k_status = treatment_context.get("ortho_k_status", {})
    device_context = payload.get("device_session_context", {})

    if "canonical_refraction" not in derived_flags and "noncanonical_refraction" not in derived_flags:
        blocking_issues.append(
            QcIssue(
                code="refraction_class_not_codable",
                severity="blocking",
                message="Visit must resolve to exactly one refraction class: canonical or noncanonical.",
            )
        )

    if "device_metadata_recorded" not in derived_flags:
        blocking_issues.append(
            QcIssue(
                code="device_metadata_incomplete",
                severity="blocking",
                message="Device manufacturer, model, role, and site identifier must be recorded for each modality used.",
            )
        )

    missing_roles = sorted(
        {
            code.removesuffix("_device_role_missing")
            for code in DEVICE_ROLE_COVERAGE_FLAGS
            if code in derived_flags
        }
    )
    if missing_roles:
        blocking_issues.append(
            QcIssue(
                code="device_role_coverage_incomplete",
                severity="blocking",
                message=(
                    "Device provenance must close every measured modality used in the visit: "
                    + ", ".join(missing_roles)
                    + "."
                ),
            )
        )

    if "software_version_recorded" not in derived_flags:
        blocking_issues.append(
            QcIssue(
                code="software_version_missing",
                severity="blocking",
                message="Software version must be recorded for each device used in the visit.",
            )
        )

    if "measurement_order_recorded" not in derived_flags:
        blocking_issues.append(
            QcIssue(
                code="measurement_order_missing_or_nonunique",
                severity="blocking",
                message="Measurement order must be recorded as unique positive integers across visit devices.",
            )
        )

    if "time_of_day_recorded" not in derived_flags:
        blocking_issues.append(
            QcIssue(
                code="time_of_day_missing",
                severity="blocking",
                message="Time of day must be recorded for each device acquisition.",
            )
        )

    if "operator_recorded" not in derived_flags:
        blocking_issues.append(
            QcIssue(
                code="operator_code_missing",
                severity="blocking",
                message="Operator code must be recorded for each device acquisition.",
            )
        )

    if "adherence_source_recorded" not in derived_flags:
        blocking_issues.append(
            QcIssue(
                code="adherence_source_missing",
                severity="blocking",
                message="The source of adherence must be recorded, including not_applicable when no adherence concept applies.",
            )
        )

    if "missing_axial_length" in derived_flags:
        blocking_issues.append(
            QcIssue(
                code="axial_length_missing_for_model_use",
                severity="blocking",
                message="Axial length is missing in at least one eye and blocks canonical model-conditioned use.",
            )
        )

    if "noncanonical_refraction" in derived_flags:
        blocking_issues.append(
            QcIssue(
                code="noncanonical_refraction_for_model_conditioned_use",
                severity="blocking",
                message="Noncanonical refraction is allowed for capture but blocks canonical model-conditioned use.",
            )
        )

    if "cycloplegia_incomplete" in derived_flags:
        blocking_issues.append(
            QcIssue(
                code="cycloplegia_not_complete",
                severity="blocking",
                message="Cycloplegia is incomplete, absent, or unknown.",
            )
        )
        if cycloplegia_exception.get("status") != "documented_exception":
            blocking_issues.append(
                QcIssue(
                    code="cycloplegia_exception_not_documented",
                    severity="blocking",
                    message="Pilot workflow requires explicit exception capture when cycloplegia is incomplete, absent, or unknown.",
                )
            )

    deviation_reason = refraction_context.get("canonical_deviation_reason")
    if refraction_context.get("refraction_class") == "noncanonical" and deviation_reason is None:
        blocking_issues.append(
            QcIssue(
                code="noncanonical_refraction_missing_reason",
                severity="blocking",
                message="Noncanonical refraction must declare a deviation reason.",
            )
        )

    if refraction_context.get("refraction_class") == "canonical" and deviation_reason is not None:
        blocking_issues.append(
            QcIssue(
                code="canonical_refraction_has_deviation_reason",
                severity="blocking",
                message="Canonical refraction cannot carry a non-null deviation reason.",
            )
        )

    if "washout_incomplete" in derived_flags:
        blocking_issues.append(
            QcIssue(
                code="ortho_k_washout_incomplete",
                severity="blocking",
                message="Ortho-k washout is marked incomplete and blocks canonical model-conditioned use.",
            )
        )

    if "native_eye_not_recovered" in derived_flags:
        blocking_issues.append(
            QcIssue(
                code="ortho_k_native_eye_not_recovered",
                severity="blocking",
                message="Ortho-k history indicates the native eye has not been operationally recovered for canonical SE/K use.",
            )
        )

    if "ortho_k_optical_contamination" in derived_flags:
        blocking_issues.append(
            QcIssue(
                code="ortho_k_optical_contamination_present",
                severity="blocking",
                message="Potential or present ortho-k optical contamination blocks canonical model-conditioned use.",
            )
        )

    decision = classify_device_harmonization(
        devices=devices,
        mixed_device_with_previous_visits=bool(device_context.get("mixed_device_with_previous_visits")),
        software_changed_since_previous_visit=bool(device_context.get("software_changed_since_previous_visit")),
    )
    if decision.policy_status == "site_protocol_incomplete":
        blocking_issues.append(
            QcIssue(
                code="site_protocol_incomplete",
                severity="blocking",
                message="Site/device provenance is incomplete or internally inconsistent; classify and block instead of inventing harmonization correction.",
            )
        )
    elif decision.policy_status == "mixed_device_unharmonized":
        blocking_issues.append(
            QcIssue(
                code="mixed_device_without_harmonization",
                severity="blocking",
                message="A mixed-device stack is present without explicit harmonization closure.",
            )
        )
    elif decision.mixed_device_session:
        nonblocking_issues.append(
            QcIssue(
                code="mixed_device_session_review",
                severity="nonblocking",
                message="Mixed-device visit requires harmonization review before pooling against prior visits.",
            )
        )

    if (
        decision.policy_status not in {"site_protocol_incomplete", "mixed_device_unharmonized"}
        and decision.software_changed_since_previous_visit
    ):
        nonblocking_issues.append(
            QcIssue(
                code="software_changed_review",
                severity="nonblocking",
                message="Software changed since the previous visit and requires harmonization review.",
            )
        )
    if (
        decision.policy_status not in {"site_protocol_incomplete", "mixed_device_unharmonized"}
        and decision.measurement_order_shift
    ):
        nonblocking_issues.append(
            QcIssue(
                code="measurement_order_shift_review",
                severity="nonblocking",
                message="Measurement ordering deviates from the canonical AL/SER/K sequence and downgrades canonicality without numeric correction.",
            )
        )

    if "missing_keratometry" in derived_flags:
        nonblocking_issues.append(
            QcIssue(
                code="keratometry_missing",
                severity="nonblocking",
                message="Keratometry is missing in at least one eye; record remains usable but less complete for observational QC.",
            )
        )

    if "partial_eye_coverage" in derived_flags:
        nonblocking_issues.append(
            QcIssue(
                code="partial_eye_coverage",
                severity="nonblocking",
                message="Only one eye is captured in this visit.",
            )
        )

    missing_required_quality_flags = tuple(sorted(derived_flags.difference(declared_flags)))
    if missing_required_quality_flags:
        blocking_issues.append(
            QcIssue(
                code="required_quality_flags_not_coded",
                severity="blocking",
                message="All derived quality flags must be serialized into quality_flags for auditability.",
            )
        )

    status: QcStatus
    if blocking_issues:
        status = "block"
    elif nonblocking_issues:
        status = "warning"
    else:
        status = "pass"

    canonical_for_model_conditioned_use = (
        status != "block"
        and "canonical_refraction" in derived_flags
        and decision.policy_status == "same_device_same_software"
    )
    del treatment_context, ortho_k_status, eyes

    return PilotVisitQcResult(
        status=status,
        canonical_for_model_conditioned_use=canonical_for_model_conditioned_use,
        derived_quality_flags=tuple(sorted(derived_flags)),
        missing_required_quality_flags=missing_required_quality_flags,
        blocking_issues=tuple(blocking_issues),
        nonblocking_issues=tuple(nonblocking_issues),
    )
