from __future__ import annotations

import json
from pathlib import Path

from myopia_twin.io.pilot_site_opening_audit import (
    audit_pilot_site_opening_payload,
    load_pilot_site_opening_checklist,
    load_pilot_site_opening_mock_audit_request,
    load_site_device_qualification_schema,
    validate_site_device_qualification_payload,
)


ROOT = Path(__file__).resolve().parents[1]


def _load_json(path: Path) -> dict[str, object]:
    return json.loads(path.read_text(encoding="utf-8"))


def _mock_audit_dir() -> Path:
    return ROOT / "examples" / "pilot_site_opening_mock_audit"


def test_site_opening_checklist_contract_covers_required_criteria() -> None:
    payload = load_pilot_site_opening_checklist()

    assert payload["contract_version"] == "pilot-site-opening-checklist-v1"
    assert payload["required_device_roles"] == ["axial_length", "refraction", "keratometry"]
    assert {item["criterion_id"] for item in payload["criteria"]} == {
        "inventory_sufficient",
        "device_lineage_documented",
        "cycloplegia_protocol_documented",
        "measurement_sequence_documented",
        "ortho_k_washout_policy_available",
        "adherence_and_ae_fields_available",
        "quality_and_provenance_flags_supported",
        "site_harmonization_readiness",
        "site_identity_consistent",
    }


def test_site_device_qualification_schema_accepts_pass_example() -> None:
    request = load_pilot_site_opening_mock_audit_request(_mock_audit_dir() / "site_opening_pass_example.json")

    report = validate_site_device_qualification_payload(request["site_device_qualification"])

    assert report.valid
    assert report.error_count == 0
    assert load_site_device_qualification_schema()["title"] == "SiteDeviceQualificationV1"


def test_site_opening_pass_example_yields_pass_verdict() -> None:
    request = load_pilot_site_opening_mock_audit_request(_mock_audit_dir() / "site_opening_pass_example.json")

    report = audit_pilot_site_opening_payload(request)

    assert report.verdict == request["expected_verdict"]
    assert report.blocking_criteria == ()
    assert report.partial_criteria == ()


def test_site_opening_partial_example_yields_partial_verdict() -> None:
    request = load_pilot_site_opening_mock_audit_request(_mock_audit_dir() / "site_opening_partial_example.json")

    report = audit_pilot_site_opening_payload(request)

    assert report.verdict == request["expected_verdict"]
    assert report.blocking_criteria == ()
    assert report.partial_criteria == ("site_harmonization_readiness",)


def test_site_opening_blocked_example_yields_blocked_verdict() -> None:
    request = load_pilot_site_opening_mock_audit_request(_mock_audit_dir() / "site_opening_blocked_example.json")

    report = audit_pilot_site_opening_payload(request)

    assert report.verdict == request["expected_verdict"]
    assert "inventory_sufficient" in report.blocking_criteria
    assert "site_harmonization_readiness" in report.blocking_criteria


def test_mock_audit_request_loader_resolves_relative_sources() -> None:
    request_path = _mock_audit_dir() / "site_opening_pass_example.json"
    request = load_pilot_site_opening_mock_audit_request(request_path)
    inventory = _load_json(_mock_audit_dir() / "site_opening_inventory_example.json")

    assert request["site_inventory"] == inventory
    assert request["pilot_site_packet"]["site_id"] == "SITE-TEMPLATE-01"
