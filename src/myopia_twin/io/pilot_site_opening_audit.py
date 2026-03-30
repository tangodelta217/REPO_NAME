from __future__ import annotations

from dataclasses import dataclass
import json
from pathlib import Path
from typing import Any, Literal

from jsonschema import FormatChecker
from jsonschema.validators import Draft7Validator

from myopia_twin.io.patient_schema import SchemaValidationIssue
from myopia_twin.io.pilot_site_packet import (
    build_pilot_site_packet,
    validate_pilot_site_packet_payload,
)
from myopia_twin.io.qc_rules import evaluate_pilot_visit_qc

ChecklistOutcome = Literal["pass", "partial", "blocked"]
OpeningVerdict = Literal["site_opening_pass", "site_opening_partial", "site_opening_blocked"]

_REPO_ROOT = Path(__file__).resolve().parents[3]
PILOT_SITE_OPENING_CHECKLIST_PATH = _REPO_ROOT / "data" / "contracts" / "pilot_site_opening_checklist_v1.json"
SITE_DEVICE_QUALIFICATION_SCHEMA_PATH = _REPO_ROOT / "data" / "schemas" / "site_device_qualification.schema.json"


@dataclass(frozen=True)
class SiteDeviceQualificationValidationReport:
    schema_path: str
    valid: bool
    error_count: int
    errors: tuple[SchemaValidationIssue, ...]

    def to_json_dict(self) -> dict[str, object]:
        return {
            "schema_path": self.schema_path,
            "valid": self.valid,
            "error_count": self.error_count,
            "errors": [item.to_json_dict() for item in self.errors],
        }


@dataclass(frozen=True)
class PilotSiteOpeningCriterionResult:
    criterion_id: str
    outcome: ChecklistOutcome
    detail: str
    reason_codes: tuple[str, ...]

    def to_json_dict(self) -> dict[str, object]:
        return {
            "criterion_id": self.criterion_id,
            "outcome": self.outcome,
            "detail": self.detail,
            "reason_codes": list(self.reason_codes),
        }


@dataclass(frozen=True)
class PilotSiteOpeningAuditReport:
    checklist_contract_version: str
    site_id: str
    verdict: OpeningVerdict
    criteria: tuple[PilotSiteOpeningCriterionResult, ...]
    blocking_criteria: tuple[str, ...]
    partial_criteria: tuple[str, ...]
    packet_validation: dict[str, object]
    qualification_validation: dict[str, object]

    def to_json_dict(self) -> dict[str, object]:
        return {
            "checklist_contract_version": self.checklist_contract_version,
            "site_id": self.site_id,
            "verdict": self.verdict,
            "criteria": [item.to_json_dict() for item in self.criteria],
            "blocking_criteria": list(self.blocking_criteria),
            "partial_criteria": list(self.partial_criteria),
            "packet_validation": self.packet_validation,
            "qualification_validation": self.qualification_validation,
        }


def _load_json(path: str | Path) -> dict[str, Any]:
    payload = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError(f"json_payload_invalid:not_object:{path}")
    return payload


def _validator(schema_path: Path) -> Draft7Validator:
    schema = _load_json(schema_path)
    Draft7Validator.check_schema(schema)
    return Draft7Validator(schema, format_checker=FormatChecker())


def _schema_issues(
    *,
    validator: Draft7Validator,
    payload: dict[str, Any],
    prefix: str,
) -> list[SchemaValidationIssue]:
    errors = sorted(validator.iter_errors(payload), key=lambda item: list(item.absolute_path))
    issues: list[SchemaValidationIssue] = []
    for item in errors:
        suffix = "$" if not item.absolute_path else ".".join(str(part) for part in item.absolute_path)
        path = prefix if suffix == "$" else f"{prefix}.{suffix}"
        issues.append(SchemaValidationIssue(path=path, message=item.message))
    return issues


def _criterion(
    criterion_id: str,
    outcome: ChecklistOutcome,
    detail: str,
    *reason_codes: str,
) -> PilotSiteOpeningCriterionResult:
    return PilotSiteOpeningCriterionResult(
        criterion_id=criterion_id,
        outcome=outcome,
        detail=detail,
        reason_codes=tuple(reason_codes),
    )


def _resolve_path(base_path: Path, relative_or_absolute: str) -> Path:
    candidate = Path(relative_or_absolute)
    if candidate.is_absolute():
        return candidate
    return (base_path / candidate).resolve()


def load_pilot_site_opening_checklist() -> dict[str, Any]:
    return _load_json(PILOT_SITE_OPENING_CHECKLIST_PATH)


def load_site_device_qualification_schema() -> dict[str, Any]:
    return _load_json(SITE_DEVICE_QUALIFICATION_SCHEMA_PATH)


def validate_site_device_qualification_payload(payload: dict[str, Any]) -> SiteDeviceQualificationValidationReport:
    validator = _validator(SITE_DEVICE_QUALIFICATION_SCHEMA_PATH)
    issues = _schema_issues(validator=validator, payload=payload, prefix="$")
    return SiteDeviceQualificationValidationReport(
        schema_path=str(SITE_DEVICE_QUALIFICATION_SCHEMA_PATH),
        valid=not issues,
        error_count=len(issues),
        errors=tuple(issues),
    )


def load_pilot_site_opening_mock_audit_request(path: str | Path) -> dict[str, Any]:
    request_path = Path(path)
    payload = _load_json(request_path)
    base_dir = request_path.parent

    if "site_inventory_path" in payload and "site_inventory" not in payload:
        payload["site_inventory"] = _load_json(_resolve_path(base_dir, str(payload["site_inventory_path"])))
    if "site_device_qualification_path" in payload and "site_device_qualification" not in payload:
        payload["site_device_qualification"] = _load_json(
            _resolve_path(base_dir, str(payload["site_device_qualification_path"]))
        )
    if "pilot_site_packet_template_dir" in payload and "pilot_site_packet" not in payload:
        payload["pilot_site_packet"] = build_pilot_site_packet(
            _resolve_path(base_dir, str(payload["pilot_site_packet_template_dir"]))
        )
    return payload


def _canonical_sequence(payload: dict[str, Any]) -> tuple[tuple[str, int], ...]:
    sequence = payload.get("canonical_measurement_sequence", [])
    if not isinstance(sequence, list):
        return ()
    return tuple(
        sorted(
            (
                (str(item["device_role"]), int(item["expected_order"]))
                for item in sequence
                if isinstance(item, dict) and "device_role" in item and "expected_order" in item
            ),
            key=lambda item: item[1],
        )
    )


def _device_map(devices: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    return {
        str(item["site_device_id"]): item
        for item in devices
        if isinstance(item, dict) and isinstance(item.get("site_device_id"), str)
    }


def _inventory_roles(site_inventory: dict[str, Any]) -> set[str]:
    devices = site_inventory.get("device_inventory", [])
    if not isinstance(devices, list):
        return set()
    return {
        str(item["device_role"])
        for item in devices
        if isinstance(item, dict) and isinstance(item.get("device_role"), str)
    }


def audit_pilot_site_opening(
    *,
    site_id: str,
    site_inventory: dict[str, Any],
    site_device_qualification: dict[str, Any],
    pilot_site_packet: dict[str, Any],
) -> PilotSiteOpeningAuditReport:
    checklist = load_pilot_site_opening_checklist()
    required_roles = tuple(str(value) for value in checklist["required_device_roles"])
    packet_report = validate_pilot_site_packet_payload(pilot_site_packet)
    qualification_report = validate_site_device_qualification_payload(site_device_qualification)

    packet_templates = dict(pilot_site_packet.get("templates", {}))
    packet_inventory = packet_templates.get("site_inventory_template", {})
    baseline = packet_templates.get("baseline_visit_template", {})
    followup = packet_templates.get("followup_visit_template", {})
    cycloplegia_exception = packet_templates.get("cycloplegia_exception_template", {})
    ortho_k_template = packet_templates.get("ortho_k_washout_sequence_template", {})
    adverse_event_link = packet_templates.get("adverse_event_link_template", {})

    inventory_devices = site_inventory.get("device_inventory", [])
    qualified_devices = site_device_qualification.get("qualified_devices", [])
    harmonization_records = site_device_qualification.get("harmonization_records", [])
    inventory_device_map = _device_map(inventory_devices if isinstance(inventory_devices, list) else [])
    qualified_device_map = _device_map(qualified_devices if isinstance(qualified_devices, list) else [])
    criteria: list[PilotSiteOpeningCriterionResult] = []

    missing_roles = [role for role in required_roles if role not in _inventory_roles(site_inventory)]
    not_qualified_roles = sorted(
        {
            str(item.get("device_role"))
            for item in list(inventory_devices if isinstance(inventory_devices, list) else [])
            + list(qualified_devices if isinstance(qualified_devices, list) else [])
            if isinstance(item, dict) and item.get("qualification_status") == "not_qualified"
        }
    )
    provisional_roles = sorted(
        {
            str(item.get("device_role"))
            for item in list(inventory_devices if isinstance(inventory_devices, list) else [])
            + list(qualified_devices if isinstance(qualified_devices, list) else [])
            if isinstance(item, dict) and item.get("qualification_status") == "provisional_review_only"
        }
    )
    if missing_roles:
        criteria.append(
            _criterion(
                "inventory_sufficient",
                "blocked",
                f"missing required device roles: {missing_roles}",
                "missing_required_device_roles",
            )
        )
    elif not_qualified_roles:
        criteria.append(
            _criterion(
                "inventory_sufficient",
                "blocked",
                f"device inventory marks required roles as not qualified: {not_qualified_roles}",
                "device_not_qualified_for_site_opening",
            )
        )
    elif provisional_roles:
        criteria.append(
            _criterion(
                "inventory_sufficient",
                "partial",
                f"device inventory remains provisional for roles: {provisional_roles}",
                "device_inventory_provisional_review_only",
            )
        )
    else:
        criteria.append(
            _criterion(
                "inventory_sufficient",
                "pass",
                "inventory covers axial_length, refraction, and keratometry with non-blocked qualification statuses",
            )
        )

    if not packet_report.valid:
        criteria.append(
            _criterion(
                "device_lineage_documented",
                "blocked",
                "starter packet validation failed, so device lineage cannot be certified end-to-end",
                "pilot_site_packet_invalid",
            )
        )
    elif not qualification_report.valid:
        criteria.append(
            _criterion(
                "device_lineage_documented",
                "blocked",
                "site/device qualification payload failed schema validation",
                "site_device_qualification_invalid",
            )
        )
    else:
        packet_inventory_devices = packet_inventory.get("device_inventory", [])
        packet_inventory_map = _device_map(packet_inventory_devices if isinstance(packet_inventory_devices, list) else [])
        missing_lineage_ids = sorted(set(inventory_device_map).difference(qualified_device_map))
        missing_packet_ids = sorted(set(inventory_device_map).difference(packet_inventory_map))
        mismatched_ids: list[str] = []
        packet_mismatched_ids: list[str] = []
        for device_id, inventory_item in inventory_device_map.items():
            qualification_item = qualified_device_map.get(device_id)
            packet_item = packet_inventory_map.get(device_id)
            if qualification_item is not None:
                for field_name in ("device_role", "manufacturer", "model", "software_version"):
                    if qualification_item.get(field_name) != inventory_item.get(field_name):
                        mismatched_ids.append(device_id)
                        break
            if packet_item is not None:
                for field_name in ("device_role", "manufacturer", "model", "software_version"):
                    if packet_item.get(field_name) != inventory_item.get(field_name):
                        packet_mismatched_ids.append(device_id)
                        break
        if missing_lineage_ids or missing_packet_ids or mismatched_ids or packet_mismatched_ids:
            detail_parts = []
            if missing_lineage_ids:
                detail_parts.append(f"qualification missing inventory ids {missing_lineage_ids}")
            if missing_packet_ids:
                detail_parts.append(f"packet inventory missing ids {missing_packet_ids}")
            if mismatched_ids:
                detail_parts.append(f"qualification metadata mismatches for ids {sorted(set(mismatched_ids))}")
            if packet_mismatched_ids:
                detail_parts.append(f"packet inventory metadata mismatches for ids {sorted(set(packet_mismatched_ids))}")
            criteria.append(
                _criterion(
                    "device_lineage_documented",
                    "blocked",
                    "; ".join(detail_parts),
                    "device_lineage_incomplete",
                )
            )
        else:
            criteria.append(
                _criterion(
                    "device_lineage_documented",
                    "pass",
                    "inventory, qualification record, and packet device lineage are aligned on the canonical device identity fields",
                )
            )

    cycloplegia_statuses = {
        dict(template.get("refraction_context", {})).get("cycloplegia_status")
        for template in (baseline, followup)
        if isinstance(template, dict)
    }
    exception_status = dict(cycloplegia_exception.get("refraction_context", {})).get("cycloplegia_exception", {}).get(
        "status"
    )
    if (
        "complete" not in cycloplegia_statuses
        or exception_status != "documented_exception"
        or not isinstance(baseline, dict)
        or not isinstance(followup, dict)
    ):
        criteria.append(
            _criterion(
                "cycloplegia_protocol_documented",
                "blocked",
                "baseline/followup cycloplegia closure or documented exception template is incomplete",
                "cycloplegia_protocol_not_closed",
            )
        )
    else:
        criteria.append(
            _criterion(
                "cycloplegia_protocol_documented",
                "pass",
                "baseline/followup visits encode cycloplegia status and the packet includes a documented_exception template",
            )
        )

    expected_sequence = tuple((str(item["device_role"]), int(item["expected_order"])) for item in checklist["canonical_measurement_sequence"])
    qualification_sequence = _canonical_sequence(site_device_qualification)
    baseline_sequence = tuple(
        sorted(
            (
                (str(item["device_role"]), int(item["measurement_order"]))
                for item in baseline.get("device_metadata", [])
                if isinstance(item, dict)
            ),
            key=lambda item: item[1],
        )
    )
    followup_sequence = tuple(
        sorted(
            (
                (str(item["device_role"]), int(item["measurement_order"]))
                for item in followup.get("device_metadata", [])
                if isinstance(item, dict)
            ),
            key=lambda item: item[1],
        )
    )
    if qualification_sequence != expected_sequence or baseline_sequence != expected_sequence or followup_sequence != expected_sequence:
        criteria.append(
            _criterion(
                "measurement_sequence_documented",
                "blocked",
                "canonical AL -> refraction -> keratometry sequence is not documented consistently across qualification and visit templates",
                "canonical_measurement_sequence_not_closed",
            )
        )
    else:
        criteria.append(
            _criterion(
                "measurement_sequence_documented",
                "pass",
                "qualification record and visit templates document the canonical AL -> refraction -> keratometry order",
            )
        )

    ortho_steps = ortho_k_template.get("steps", [])
    if not isinstance(ortho_steps, list):
        ortho_steps = []
    washout_statuses = {step.get("washout_status") for step in ortho_steps if isinstance(step, dict)}
    phases = {step.get("phase") for step in ortho_steps if isinstance(step, dict)}
    if "incomplete" not in washout_statuses or "complete" not in washout_statuses or "recovered_native_eye" not in phases:
        criteria.append(
            _criterion(
                "ortho_k_washout_policy_available",
                "blocked",
                "ortho-k washout template does not cover incomplete + complete washout and recovered_native_eye",
                "ortho_k_washout_template_incomplete",
            )
        )
    else:
        criteria.append(
            _criterion(
                "ortho_k_washout_policy_available",
                "pass",
                "ortho-k template covers unresolved washout and recovered-native-eye recovery states",
            )
        )

    followup_treatment = dict(followup.get("treatment_context", {}))
    ae_context = dict(adverse_event_link.get("adverse_event_context", {}))
    sidecar_record = dict(adverse_event_link.get("sidecar_minimum_record", {}))
    ae_ids = ae_context.get("event_ids", [])
    if (
        not followup_treatment.get("source_of_adherence")
        or not followup_treatment.get("adherence_source_instrument")
        or not isinstance(ae_ids, list)
        or sidecar_record.get("event_id") not in ae_ids
    ):
        criteria.append(
            _criterion(
                "adherence_and_ae_fields_available",
                "blocked",
                "followup adherence provenance or adverse-event linkage fields are not fully available",
                "adherence_or_ae_fields_missing",
            )
        )
    else:
        criteria.append(
            _criterion(
                "adherence_and_ae_fields_available",
                "pass",
                "followup template captures adherence provenance and AE linkage sidecar fields",
            )
        )

    baseline_qc = evaluate_pilot_visit_qc(baseline) if isinstance(baseline, dict) else None
    followup_qc = evaluate_pilot_visit_qc(followup) if isinstance(followup, dict) else None
    if (
        baseline_qc is None
        or followup_qc is None
        or baseline_qc.missing_required_quality_flags
        or followup_qc.missing_required_quality_flags
        or not baseline_qc.canonical_for_model_conditioned_use
        or not followup_qc.canonical_for_model_conditioned_use
    ):
        criteria.append(
            _criterion(
                "quality_and_provenance_flags_supported",
                "blocked",
                "baseline/followup templates do not currently prove canonical QC + provenance support end-to-end",
                "quality_or_provenance_flags_not_closed",
            )
        )
    else:
        criteria.append(
            _criterion(
                "quality_and_provenance_flags_supported",
                "pass",
                "baseline/followup templates serialize the required QC/provenance flags and remain canonical in runtime QC",
            )
        )

    qualification_statuses = {
        str(item.get("qualification_status"))
        for item in qualified_devices
        if isinstance(item, dict) and isinstance(item.get("qualification_status"), str)
    }
    harmonization_statuses = {
        str(item.get("harmonization_status"))
        for item in harmonization_records
        if isinstance(item, dict) and isinstance(item.get("harmonization_status"), str)
    }
    site_protocol_status = str(site_device_qualification.get("site_protocol_status"))
    if site_protocol_status != "complete" or "mixed_unharmonized" in harmonization_statuses:
        criteria.append(
            _criterion(
                "site_harmonization_readiness",
                "blocked",
                "site protocol is incomplete or mixed-device harmonization remains unresolved",
                "site_harmonization_blocked",
            )
        )
    elif (
        "provisional_review_only" in qualification_statuses
        or "qualified_after_software_review" in qualification_statuses
        or "harmonized_cross_stack" in harmonization_statuses
    ):
        criteria.append(
            _criterion(
                "site_harmonization_readiness",
                "partial",
                "site opening can be rehearsed, but stack review or cross-stack harmonization still requires follow-up",
                "site_harmonization_partial_review",
            )
        )
    else:
        criteria.append(
            _criterion(
                "site_harmonization_readiness",
                "pass",
                "site qualification stays on a same-stack qualified path with no unresolved harmonization record",
            )
        )

    site_ids = {
        str(site_id),
        str(site_inventory.get("site_id")),
        str(site_device_qualification.get("site_id")),
        str(pilot_site_packet.get("site_id")),
    }
    if len(site_ids) != 1:
        criteria.append(
            _criterion(
                "site_identity_consistent",
                "blocked",
                "site identifiers drift across audit surfaces",
                "site_id_mismatch",
            )
        )
    else:
        criteria.append(
            _criterion(
                "site_identity_consistent",
                "pass",
                "inventory, qualification, packet, and audit request resolve to the same deidentified site_id",
            )
        )

    blocking_criteria = tuple(item.criterion_id for item in criteria if item.outcome == "blocked")
    partial_criteria = tuple(item.criterion_id for item in criteria if item.outcome == "partial")
    if blocking_criteria:
        verdict: OpeningVerdict = "site_opening_blocked"
    elif partial_criteria:
        verdict = "site_opening_partial"
    else:
        verdict = "site_opening_pass"

    return PilotSiteOpeningAuditReport(
        checklist_contract_version=str(checklist["contract_version"]),
        site_id=site_id,
        verdict=verdict,
        criteria=tuple(criteria),
        blocking_criteria=blocking_criteria,
        partial_criteria=partial_criteria,
        packet_validation=packet_report.to_json_dict(),
        qualification_validation=qualification_report.to_json_dict(),
    )


def audit_pilot_site_opening_payload(payload: dict[str, Any]) -> PilotSiteOpeningAuditReport:
    return audit_pilot_site_opening(
        site_id=str(payload["site_id"]),
        site_inventory=dict(payload["site_inventory"]),
        site_device_qualification=dict(payload["site_device_qualification"]),
        pilot_site_packet=dict(payload["pilot_site_packet"]),
    )
