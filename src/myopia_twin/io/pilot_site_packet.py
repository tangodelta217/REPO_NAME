from __future__ import annotations

from dataclasses import dataclass
import json
from pathlib import Path
from typing import Any

from jsonschema import FormatChecker
from jsonschema.validators import Draft7Validator

from myopia_twin.io.patient_schema import SchemaValidationIssue
from myopia_twin.io.qc_rules import evaluate_pilot_visit_qc

_REPO_ROOT = Path(__file__).resolve().parents[3]
PILOT_SITE_PACKET_SCHEMA_PATH = _REPO_ROOT / "data" / "schemas" / "pilot_site_packet.schema.json"
PILOT_VISIT_SCHEMA_PATH = _REPO_ROOT / "data" / "schemas" / "pilot_visit.schema.json"
PILOT_SITE_PACKET_TEMPLATE_FILES = {
    "site_inventory_template": "site_inventory_template.json",
    "baseline_visit_template": "baseline_visit_template.json",
    "followup_visit_template": "followup_visit_template.json",
    "ortho_k_washout_sequence_template": "ortho_k_washout_sequence_template.json",
    "cycloplegia_exception_template": "cycloplegia_exception_template.json",
    "adverse_event_link_template": "adverse_event_link_template.json",
}


@dataclass(frozen=True)
class PilotSitePacketValidationReport:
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


class PilotSitePacketValidationError(ValueError):
    def __init__(self, report: PilotSitePacketValidationReport) -> None:
        self.report = report
        details = "; ".join(f"{item.path}: {item.message}" for item in report.errors)
        message = f"pilot site packet failed validation against {report.schema_path}"
        if details:
            message = f"{message}: {details}"
        super().__init__(message)


def _load_json(path: str | Path) -> dict[str, Any]:
    return json.loads(Path(path).read_text(encoding="utf-8"))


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


def load_pilot_site_packet_schema() -> dict[str, Any]:
    return _load_json(PILOT_SITE_PACKET_SCHEMA_PATH)


def load_pilot_site_packet_template_dir(template_dir: str | Path) -> dict[str, dict[str, Any]]:
    root = Path(template_dir)
    templates: dict[str, dict[str, Any]] = {}
    for key, filename in PILOT_SITE_PACKET_TEMPLATE_FILES.items():
        templates[key] = _load_json(root / filename)
    return templates


def build_pilot_site_packet(template_dir: str | Path) -> dict[str, Any]:
    templates = load_pilot_site_packet_template_dir(template_dir)
    site_id = str(templates["site_inventory_template"]["site_id"])
    return {
        "contract_version": "pilot-site-starter-packet-v1",
        "packet_id": f"pilot-site-packet::{site_id}",
        "site_id": site_id,
        "last_verified_by_prompt": "P017_PILOT_SITE_STARTER_PACKET",
        "templates": templates,
    }


def validate_pilot_site_packet_payload(payload: dict[str, Any]) -> PilotSitePacketValidationReport:
    issues: list[SchemaValidationIssue] = []
    packet_validator = _validator(PILOT_SITE_PACKET_SCHEMA_PATH)
    visit_validator = _validator(PILOT_VISIT_SCHEMA_PATH)

    issues.extend(_schema_issues(validator=packet_validator, payload=payload, prefix="$"))

    templates = payload.get("templates", {})
    if not isinstance(templates, dict):
        return PilotSitePacketValidationReport(
            schema_path=str(PILOT_SITE_PACKET_SCHEMA_PATH),
            valid=False,
            error_count=len(issues),
            errors=tuple(issues),
        )

    inventory = templates.get("site_inventory_template")
    baseline = templates.get("baseline_visit_template")
    followup = templates.get("followup_visit_template")
    ortho_k = templates.get("ortho_k_washout_sequence_template")
    cycloplegia_exception = templates.get("cycloplegia_exception_template")
    adverse_event_link = templates.get("adverse_event_link_template")

    if isinstance(baseline, dict):
        issues.extend(
            _schema_issues(
                validator=visit_validator,
                payload=baseline,
                prefix="$.templates.baseline_visit_template",
            )
        )
        qc = evaluate_pilot_visit_qc(baseline)
        if qc.missing_required_quality_flags:
            issues.append(
                SchemaValidationIssue(
                    path="$.templates.baseline_visit_template.quality_flags",
                    message="baseline template is missing derived quality flags required for auditability",
                )
            )

    if isinstance(followup, dict):
        issues.extend(
            _schema_issues(
                validator=visit_validator,
                payload=followup,
                prefix="$.templates.followup_visit_template",
            )
        )
        qc = evaluate_pilot_visit_qc(followup)
        if qc.missing_required_quality_flags:
            issues.append(
                SchemaValidationIssue(
                    path="$.templates.followup_visit_template.quality_flags",
                    message="followup template is missing derived quality flags required for auditability",
                )
            )

    site_id = payload.get("site_id")
    if isinstance(site_id, str):
        for key in (
            "site_inventory_template",
            "baseline_visit_template",
            "followup_visit_template",
            "ortho_k_washout_sequence_template",
            "cycloplegia_exception_template",
            "adverse_event_link_template",
        ):
            template = templates.get(key)
            if isinstance(template, dict) and template.get("site_id") != site_id:
                issues.append(
                    SchemaValidationIssue(
                        path=f"$.templates.{key}.site_id",
                        message="site_id must match packet site_id",
                    )
                )

    if isinstance(inventory, dict):
        known_devices = {
            item["site_device_id"]
            for item in inventory.get("device_inventory", [])
            if isinstance(item, dict) and isinstance(item.get("site_device_id"), str)
        }
        for key in ("baseline_visit_template", "followup_visit_template"):
            template = templates.get(key)
            if not isinstance(template, dict):
                continue
            visit_device_ids = {
                item["site_device_id"]
                for item in template.get("device_metadata", [])
                if isinstance(item, dict) and isinstance(item.get("site_device_id"), str)
            }
            missing = sorted(visit_device_ids.difference(known_devices))
            if missing:
                issues.append(
                    SchemaValidationIssue(
                        path=f"$.templates.{key}.device_metadata",
                        message=f"site inventory does not cover device ids used in template: {missing}",
                    )
                )

    if isinstance(baseline, dict) and isinstance(followup, dict):
        if baseline.get("study_subject_id") != followup.get("study_subject_id"):
            issues.append(
                SchemaValidationIssue(
                    path="$.templates.followup_visit_template.study_subject_id",
                    message="baseline and followup templates must target the same deidentified study_subject_id",
                )
            )
        if baseline.get("visit_order", 0) >= followup.get("visit_order", 0):
            issues.append(
                SchemaValidationIssue(
                    path="$.templates.followup_visit_template.visit_order",
                    message="followup visit_order must be greater than baseline visit_order",
                )
            )

    if isinstance(cycloplegia_exception, dict):
        exception = cycloplegia_exception.get("refraction_context", {}).get("cycloplegia_exception")
        status = None if not isinstance(exception, dict) else exception.get("status")
        if status != "documented_exception":
            issues.append(
                SchemaValidationIssue(
                    path="$.templates.cycloplegia_exception_template.refraction_context.cycloplegia_exception.status",
                    message="cycloplegia exception template must model a documented_exception case",
                )
            )

    if isinstance(ortho_k, dict):
        steps = ortho_k.get("steps", [])
        if isinstance(steps, list):
            statuses = {step.get("washout_status") for step in steps if isinstance(step, dict)}
            phases = {step.get("phase") for step in steps if isinstance(step, dict)}
            if "incomplete" not in statuses or "complete" not in statuses:
                issues.append(
                    SchemaValidationIssue(
                        path="$.templates.ortho_k_washout_sequence_template.steps",
                        message="ortho-k template must cover both incomplete and complete washout states",
                    )
                )
            if "recovered_native_eye" not in phases:
                issues.append(
                    SchemaValidationIssue(
                        path="$.templates.ortho_k_washout_sequence_template.steps",
                        message="ortho-k template must include a recovered_native_eye step",
                    )
                )

    if isinstance(adverse_event_link, dict):
        context = adverse_event_link.get("adverse_event_context", {})
        sidecar = adverse_event_link.get("sidecar_minimum_record", {})
        event_ids = [] if not isinstance(context, dict) else context.get("event_ids", [])
        sidecar_event_id = None if not isinstance(sidecar, dict) else sidecar.get("event_id")
        if isinstance(event_ids, list) and event_ids:
            if sidecar_event_id not in event_ids:
                issues.append(
                    SchemaValidationIssue(
                        path="$.templates.adverse_event_link_template.sidecar_minimum_record.event_id",
                        message="sidecar minimum record event_id must be present in adverse_event_context.event_ids",
                    )
                )

    return PilotSitePacketValidationReport(
        schema_path=str(PILOT_SITE_PACKET_SCHEMA_PATH),
        valid=not issues,
        error_count=len(issues),
        errors=tuple(issues),
    )


def assert_pilot_site_packet_valid(payload: dict[str, Any]) -> PilotSitePacketValidationReport:
    report = validate_pilot_site_packet_payload(payload)
    if not report.valid:
        raise PilotSitePacketValidationError(report)
    return report
