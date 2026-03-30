from __future__ import annotations

from pathlib import Path

from myopia_twin.io.patient_schema import validate_patient_payload
from myopia_twin.io.pilot_bundle_builder import build_patient_longitudinal_bundle


def _example_bundle() -> Path:
    return Path(__file__).resolve().parents[1] / "examples" / "raw_pilot_bundle_example"


def test_pilot_bundle_builder_emits_canonical_patient_and_qc_outputs() -> None:
    outputs = build_patient_longitudinal_bundle(_example_bundle())

    validation = validate_patient_payload(outputs.patient_longitudinal)

    assert validation.valid
    assert outputs.patient_longitudinal["patient_id"] == "demo-raw-001"
    assert len(outputs.patient_longitudinal["visits"]) == 3
    assert outputs.patient_longitudinal["visits"][0]["visit_date"] == "2026-01-15"
    assert outputs.patient_longitudinal["visits"][2]["refraction_context"]["refraction_class"] == "noncanonical"
    assert outputs.patient_longitudinal["visits"][2]["eyes"][0]["cycloplegia_flag"] is False

    assert outputs.qc_summary["summary"]["visit_count"] == 3
    assert outputs.qc_summary["summary"]["canonical_visit_count"] == 2
    assert outputs.qc_summary["summary"]["block_count"] == 1
    assert outputs.qc_summary["visits"][2]["visit_id"] == "VISIT-2027-0003"
    assert outputs.qc_summary["visits"][2]["blocking_quality_flags"] == [
        "cycloplegia_incomplete",
        "native_eye_not_recovered",
        "noncanonical_refraction",
        "ortho_k_optical_contamination",
        "washout_incomplete",
    ]
    assert outputs.qc_summary["visits"][2]["matched_adverse_event_ids"] == ["AE-2027-0001"]
    assert outputs.qc_summary["visits"][2]["matched_deviation_ids"] == ["DEV-2027-0001"]

    assert outputs.blocked_cases["summary"]["blocked_visit_count"] == 1
    assert outputs.blocked_cases["summary"]["unsupported_eye_count"] == 2
    assert outputs.blocked_cases["blocked_visits"][0]["visit_id"] == "VISIT-2027-0003"
    assert outputs.blocked_cases["unsupported_eyes"][0]["unsupported_reason"] == "cycloplegia_incomplete"

    assert outputs.provenance_manifest["bundle_status"] == "has_blocked_cases"
    assert outputs.provenance_manifest["counts"]["visit_records"] == 3
    assert outputs.provenance_manifest["device_inventory_summary"]["observed_device_ids_missing_from_inventory"] == []


def test_pilot_bundle_builder_supports_explicit_patient_selector_alias() -> None:
    outputs = build_patient_longitudinal_bundle(_example_bundle(), patient_id="SUBJ-001", dry_run=True)

    assert outputs.patient_longitudinal["patient_id"] == "demo-raw-001"
    assert outputs.qc_summary["dry_run"] is True
    assert outputs.provenance_manifest["dry_run"] is True
