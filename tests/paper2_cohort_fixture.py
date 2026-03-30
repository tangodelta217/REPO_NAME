from __future__ import annotations

from datetime import date
from copy import deepcopy
import json
from pathlib import Path

from myopia_twin.io.pilot_bundle_builder import build_patient_longitudinal_bundle
from myopia_twin.io.patient_loader import normalize_patient_payload
from myopia_twin.io.patient_schema import assert_patient_payload_valid
from myopia_twin.io.regime_classifier import classify_patient_regimes
from myopia_twin.paper2.cohort_freeze_builder import build_paper2_cohort_freeze


def example_bundle_dir() -> Path:
    return Path(__file__).resolve().parents[1] / "examples" / "raw_pilot_bundle_example"


def make_canonical_bundle(
    root: Path,
    *,
    bundle_name: str,
    patient_id: str,
    study_subject_id: str,
    site_id: str,
    visit_prefix: str,
    raw_flags: dict[str, object] | None = None,
) -> Path:
    bundle_dir = root / bundle_name
    bundle_dir.mkdir(parents=True, exist_ok=True)
    build_patient_longitudinal_bundle(example_bundle_dir()).write_output_dir(bundle_dir)

    patient_path = bundle_dir / "patient_longitudinal.json"
    qc_path = bundle_dir / "qc_summary.json"
    blocked_path = bundle_dir / "blocked_cases.json"
    provenance_path = bundle_dir / "provenance_manifest.json"
    raw_manifest_path = bundle_dir / "raw_bundle_manifest.json"

    patient_payload = json.loads(patient_path.read_text(encoding="utf-8"))
    qc_summary = json.loads(qc_path.read_text(encoding="utf-8"))
    blocked_cases = json.loads(blocked_path.read_text(encoding="utf-8"))
    provenance_manifest = json.loads(provenance_path.read_text(encoding="utf-8"))

    visit_id_map = {
        visit["visit_id"]: f"{visit_prefix}-{index + 1:03d}"
        for index, visit in enumerate(qc_summary["visits"])
    }

    patient_payload["patient_id"] = patient_id
    patient_path.write_text(json.dumps(patient_payload, indent=2) + "\n", encoding="utf-8")

    qc_summary["patient_id"] = patient_id
    if "classification" in qc_summary and isinstance(qc_summary["classification"], dict):
        qc_summary["classification"]["patient_id"] = patient_id
    for visit in qc_summary["visits"]:
        visit["visit_id"] = visit_id_map[visit["visit_id"]]
    qc_path.write_text(json.dumps(qc_summary, indent=2) + "\n", encoding="utf-8")

    blocked_cases["patient_id"] = patient_id
    blocked_cases["study_subject_id"] = study_subject_id
    for visit in blocked_cases.get("blocked_visits", []):
        visit["visit_id"] = visit_id_map[visit["visit_id"]]
        visit["study_subject_id"] = study_subject_id
    blocked_path.write_text(json.dumps(blocked_cases, indent=2) + "\n", encoding="utf-8")

    provenance_manifest["bundle_id"] = bundle_name
    provenance_manifest["bundle_root"] = str(bundle_dir.resolve())
    provenance_manifest["patient_id"] = patient_id
    provenance_manifest["site_ids"] = [site_id]
    provenance_manifest["study_subject_id"] = study_subject_id
    provenance_manifest["visit_ids"] = [visit_id_map[item] for item in provenance_manifest.get("visit_ids", [])]
    provenance_path.write_text(json.dumps(provenance_manifest, indent=2) + "\n", encoding="utf-8")

    payload = {
        "adjudication_complete": True,
        "bundle_id": bundle_name,
        "bundle_version": "test-v1",
        "chronology_failure_detected": False,
        "phi_contamination_detected": False,
        "source_bundle_dir": str(bundle_dir.resolve()),
    }
    if raw_flags:
        payload.update(raw_flags)
    raw_manifest_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return bundle_dir


def shift_bundle_baseline_date(bundle_dir: Path, new_baseline_date: str) -> None:
    patient_path = bundle_dir / "patient_longitudinal.json"
    qc_path = bundle_dir / "qc_summary.json"
    blocked_path = bundle_dir / "blocked_cases.json"

    patient_payload = json.loads(patient_path.read_text(encoding="utf-8"))
    qc_summary = json.loads(qc_path.read_text(encoding="utf-8"))
    blocked_cases = json.loads(blocked_path.read_text(encoding="utf-8"))

    original_baseline = date.fromisoformat(patient_payload["visits"][0]["visit_date"])
    requested_baseline = date.fromisoformat(new_baseline_date)
    delta = requested_baseline - original_baseline

    def _shift(value: str) -> str:
        return (date.fromisoformat(value) + delta).isoformat()

    for visit in patient_payload["visits"]:
        visit["visit_date"] = _shift(visit["visit_date"])
    for visit in qc_summary.get("visits", []):
        if visit.get("visit_date"):
            visit["visit_date"] = _shift(visit["visit_date"])
    for visit in blocked_cases.get("blocked_visits", []):
        if visit.get("visit_date"):
            visit["visit_date"] = _shift(visit["visit_date"])

    patient_path.write_text(json.dumps(patient_payload, indent=2) + "\n", encoding="utf-8")
    qc_path.write_text(json.dumps(qc_summary, indent=2) + "\n", encoding="utf-8")
    blocked_path.write_text(json.dumps(blocked_cases, indent=2) + "\n", encoding="utf-8")


def _rankable_template() -> dict[str, object]:
    payload = json.loads((Path(__file__).resolve().parents[1] / "examples" / "patient_longitudinal_minimal.json").read_text(encoding="utf-8"))
    final_visit = deepcopy(payload["visits"][-1])
    final_visit["visit_date"] = "2026-01-15"
    final_visit["eyes"][0]["axial_length_mm"] = 23.515
    final_visit["eyes"][0]["spherical_equivalent_cycloplegic_D"] = -1.24
    final_visit["eyes"][1]["axial_length_mm"] = 23.615
    final_visit["eyes"][1]["spherical_equivalent_cycloplegic_D"] = -1.37
    payload["visits"].append(final_visit)
    return payload


def make_rankable_bundle(
    root: Path,
    *,
    bundle_name: str,
    patient_id: str,
    study_subject_id: str,
    site_id: str,
    visit_prefix: str,
    regime: str = "D",
    device_mode: str = "same_device",
    missing_treatment_provenance: bool = False,
    ortho_k_blocked: bool = False,
) -> Path:
    if regime not in {"C", "D"}:
        raise ValueError("make_rankable_bundle supports only regime C or D")
    if device_mode not in {"same_device", "harmonized_device", "mixed_unharmonized"}:
        raise ValueError("unsupported device_mode")

    bundle_dir = root / bundle_name
    bundle_dir.mkdir(parents=True, exist_ok=True)
    patient_payload = _rankable_template()
    patient_payload["patient_id"] = patient_id

    if regime == "C":
        for visit in patient_payload["visits"]:
            visit["treatment"] = None
    else:
        for visit_index, visit in enumerate(patient_payload["visits"]):
            if visit_index <= 1:
                visit["treatment"] = {"class": "observation"}
            else:
                visit["treatment"] = {
                    "class": "atropine",
                    "start_date": "2024-08-01",
                    "atropine_concentration_percent": 0.01,
                    "adherence_band": "unknown" if missing_treatment_provenance else "high",
                }

    if ortho_k_blocked:
        for visit in patient_payload["visits"][3:]:
            visit["treatment"] = {
                "class": "orthokeratology",
                "start_date": "2025-02-01",
                "adherence_band": "high",
            }
            visit["refraction_context"] = {
                "refraction_class": "noncanonical",
                "cycloplegia_status": "complete",
                "canonical_deviation_reason": "post_ortho_k_without_washout",
            }
            visit["ortho_k_status"] = {
                "current_or_recent_use": True,
                "washout_status": "incomplete",
                "washout_hours": 12.0,
                "optical_contamination_status": "possible",
            }

    if device_mode != "same_device":
        for visit in patient_payload["visits"][-2:]:
            for device in visit["device_metadata"]:
                device["site_device_id"] = f"{device['site_device_id']}-ALT"
                device["harmonization_status"] = (
                    "harmonized_cross_stack" if device_mode == "harmonized_device" else "mixed_unharmonized"
                )
            visit["device_session_context"]["mixed_device_with_previous_visits"] = True

    assert_patient_payload_valid(patient_payload)
    record = normalize_patient_payload(patient_payload)
    classification = classify_patient_regimes(record).to_json_dict()

    patient_path = bundle_dir / "patient_longitudinal.json"
    patient_path.write_text(json.dumps(patient_payload, indent=2) + "\n", encoding="utf-8")

    qc_visits = []
    blocked_visits = []
    for visit_index, visit in enumerate(record.visits, start=1):
        raw_visit = patient_payload["visits"][visit_index - 1]
        treatment = raw_visit.get("treatment")
        treatment_class = "unknown" if treatment is None else treatment["class"]
        active_treatment = treatment_class not in {"observation", "unknown"}
        treatment_source = "" if active_treatment and missing_treatment_provenance else (
            "parent_report" if active_treatment else "not_applicable"
        )
        blocking_quality_flags: list[str] = []
        blocking_issue_codes: list[str] = []
        if raw_visit["refraction_context"]["cycloplegia_status"] != "complete":
            blocking_quality_flags.append("cycloplegia_incomplete")
            blocking_issue_codes.append("cycloplegia_not_complete")
        if raw_visit["refraction_context"]["refraction_class"] != "canonical":
            blocking_quality_flags.append("noncanonical_refraction")
            blocking_issue_codes.append("noncanonical_refraction_for_model_conditioned_use")
        if device_mode == "mixed_unharmonized" and visit_index >= len(record.visits) - 1:
            blocking_quality_flags.append("mixed_device_without_harmonization")
            blocking_issue_codes.append("mixed_device_without_harmonization")
        ortho_k_status = raw_visit["ortho_k_status"]
        if ortho_k_status["washout_status"] in {"incomplete", "unknown"} and ortho_k_status["current_or_recent_use"]:
            blocking_quality_flags.append("washout_incomplete")
            blocking_issue_codes.append("ortho_k_washout_incomplete")
        if ortho_k_status["optical_contamination_status"] != "none" and ortho_k_status["current_or_recent_use"]:
            blocking_quality_flags.append("ortho_k_optical_contamination")
            blocking_issue_codes.append("ortho_k_optical_contamination_present")
        status = "block" if blocking_issue_codes else "pass"
        qc_row = {
            "blocking_issue_codes": blocking_issue_codes,
            "blocking_quality_flags": blocking_quality_flags,
            "canonical_for_model_conditioned_use": status == "pass",
            "declared_quality_flags": [],
            "derived_quality_flags": [],
            "matched_adverse_event_ids": [],
            "matched_deviation_ids": [],
            "missing_required_quality_flags": [],
            "nonblocking_issue_codes": [],
            "nonblocking_quality_flags": [],
            "source_record": f"visits/{visit_prefix.lower()}_{visit_index:03d}.json",
            "status": status,
            "study_subject_id": study_subject_id,
            "time_of_day_band": "morning",
            "treatment_source_of_adherence": treatment_source,
            "visit_date": visit.visit_date.isoformat(),
            "visit_id": f"{visit_prefix}-{visit_index:03d}",
            "visit_order": visit_index,
        }
        qc_visits.append(qc_row)
        if status == "block":
            blocked_visits.append(
                {
                    "blocking_issue_codes": blocking_issue_codes,
                    "patient_id": patient_id,
                    "study_subject_id": study_subject_id,
                    "visit_date": visit.visit_date.isoformat(),
                    "visit_id": qc_row["visit_id"],
                }
            )

    qc_summary = {
        "canonical_fit_ready_for_any_eye": any(item["supported_for_individual_fit"] for item in classification["eyes"]),
        "classification": classification,
        "contract_version": "pilot-qc-summary-v1",
        "dry_run": False,
        "patient_id": patient_id,
        "study_subject_id": study_subject_id,
        "summary": {
            "block_count": len(blocked_visits),
            "canonical_visit_count": sum(1 for item in qc_visits if item["status"] == "pass"),
            "pass_count": sum(1 for item in qc_visits if item["status"] == "pass"),
            "unsupported_eye_count": sum(1 for item in classification["eyes"] if not item["supported_for_individual_fit"]),
            "visit_count": len(qc_visits),
            "warning_count": 0,
        },
        "visits": qc_visits,
    }
    (bundle_dir / "qc_summary.json").write_text(json.dumps(qc_summary, indent=2) + "\n", encoding="utf-8")

    blocked_cases = {
        "contract_version": "pilot-blocked-cases-v1",
        "patient_id": patient_id,
        "study_subject_id": study_subject_id,
        "summary": {
            "blocked_visit_count": len(blocked_visits),
            "unsupported_eye_count": sum(1 for item in classification["eyes"] if not item["supported_for_individual_fit"]),
        },
        "blocked_visits": blocked_visits,
        "unsupported_eyes": [
            {
                "eye": item["eye"],
                "regime": item["regime"],
                "unsupported_reason": item["unsupported_reason"],
            }
            for item in classification["eyes"]
            if not item["supported_for_individual_fit"]
        ],
    }
    (bundle_dir / "blocked_cases.json").write_text(json.dumps(blocked_cases, indent=2) + "\n", encoding="utf-8")

    visit_ids = [row["visit_id"] for row in qc_visits]
    provenance_manifest = {
        "bundle_id": bundle_name,
        "bundle_root": str(bundle_dir.resolve()),
        "bundle_status": "canonical_bundle_ready" if not blocked_visits else "has_blocked_cases",
        "contract_version": "pilot-provenance-manifest-v1",
        "patient_id": patient_id,
        "site_ids": [site_id],
        "study_subject_id": study_subject_id,
        "visit_ids": visit_ids,
    }
    (bundle_dir / "provenance_manifest.json").write_text(
        json.dumps(provenance_manifest, indent=2) + "\n",
        encoding="utf-8",
    )

    raw_manifest = {
        "adjudication_complete": True,
        "bundle_id": bundle_name,
        "bundle_version": "test-v1",
        "chronology_failure_detected": False,
        "phi_contamination_detected": False,
        "source_bundle_dir": str(bundle_dir.resolve()),
    }
    (bundle_dir / "raw_bundle_manifest.json").write_text(json.dumps(raw_manifest, indent=2) + "\n", encoding="utf-8")
    return bundle_dir


def make_ranking_cohort_freeze(root: Path, *, freeze_label: str = "ranking-cohort") -> Path:
    bundles_dir = root / "bundles"
    make_rankable_bundle(
        bundles_dir,
        bundle_name="d_same",
        patient_id="patient-d-same",
        study_subject_id="SUBJ-D-SAME",
        site_id="SITE-A",
        visit_prefix="RDA",
        regime="D",
    )
    make_rankable_bundle(
        bundles_dir,
        bundle_name="d_harmonized",
        patient_id="patient-d-harmonized",
        study_subject_id="SUBJ-D-HARM",
        site_id="SITE-B",
        visit_prefix="RDB",
        regime="D",
        device_mode="harmonized_device",
    )
    make_rankable_bundle(
        bundles_dir,
        bundle_name="c_observation",
        patient_id="patient-c-observation",
        study_subject_id="SUBJ-C-OBS",
        site_id="SITE-A",
        visit_prefix="RCA",
        regime="C",
    )
    make_rankable_bundle(
        bundles_dir,
        bundle_name="d_missing_provenance",
        patient_id="patient-d-missing-prov",
        study_subject_id="SUBJ-D-MISS",
        site_id="SITE-C",
        visit_prefix="RDC",
        regime="D",
        missing_treatment_provenance=True,
    )
    make_rankable_bundle(
        bundles_dir,
        bundle_name="d_ortho_k_blocked",
        patient_id="patient-d-orthok",
        study_subject_id="SUBJ-D-OK",
        site_id="SITE-D",
        visit_prefix="RDD",
        regime="D",
        ortho_k_blocked=True,
    )
    freeze_dir = root / "freeze"
    build_paper2_cohort_freeze(input_dir=bundles_dir, freeze_label=freeze_label).write_output_dir(freeze_dir)
    return freeze_dir


def make_recovery_cohort_freeze(root: Path, *, freeze_label: str = "recovery-cohort") -> Path:
    freeze_dir = make_ranking_cohort_freeze(root, freeze_label=freeze_label)
    bundles_dir = root / "bundles"
    make_rankable_bundle(
        bundles_dir,
        bundle_name="d_mixed_unharmonized",
        patient_id="patient-d-mixed",
        study_subject_id="SUBJ-D-MIX",
        site_id="SITE-E",
        visit_prefix="RDE",
        regime="D",
        device_mode="mixed_unharmonized",
    )
    build_paper2_cohort_freeze(input_dir=bundles_dir, freeze_label=freeze_label).write_output_dir(freeze_dir)
    return freeze_dir
