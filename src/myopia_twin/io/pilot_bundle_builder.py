from __future__ import annotations

import csv
from dataclasses import dataclass
import json
from pathlib import Path
from typing import Any

from jsonschema import FormatChecker
from jsonschema.validators import Draft7Validator

from myopia_twin.io.patient_loader import normalize_patient_payload
from myopia_twin.io.patient_schema import validate_patient_payload
from myopia_twin.io.pilot_transform import canonical_patient_id, patient_longitudinal_from_pilot_visits
from myopia_twin.io.qc_rules import (
    QUALITY_FLAGS_BLOCKING,
    QUALITY_FLAGS_NONBLOCKING,
    evaluate_pilot_visit_qc,
)
from myopia_twin.io.regime_classifier import classify_patient_regimes


def _repo_root() -> Path:
    return Path(__file__).resolve().parents[3]


def _pilot_visit_schema_path() -> Path:
    return _repo_root() / "data" / "schemas" / "pilot_visit.schema.json"


def _pilot_ae_schema_path() -> Path:
    return _repo_root() / "data" / "schemas" / "pilot_adverse_event.schema.json"


def _patient_schema_path() -> Path:
    return _repo_root() / "data" / "schemas" / "patient_longitudinal.schema.json"


def _load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def _relative_to(root: Path, path: Path) -> str:
    return str(path.relative_to(root))


def _validator(schema_path: Path) -> Draft7Validator:
    schema = _load_json(schema_path)
    Draft7Validator.check_schema(schema)
    return Draft7Validator(schema, format_checker=FormatChecker())


def _schema_errors(validator: Draft7Validator, payload: dict[str, Any]) -> tuple[str, ...]:
    errors = sorted(validator.iter_errors(payload), key=lambda item: list(item.absolute_path))
    return tuple(
        f"{'.'.join(str(part) for part in item.absolute_path) or '$'}: {item.message}"
        for item in errors
    )


def _write_json(path: Path, payload: dict[str, object]) -> None:
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")


def _normalize_csv_row(row: dict[str, str]) -> dict[str, Any]:
    payload: dict[str, Any] = {}
    for key, value in row.items():
        payload[key] = value if value != "" else None
    return payload


@dataclass(frozen=True)
class JsonRecord:
    relative_path: str
    payload: dict[str, Any]


@dataclass(frozen=True)
class PilotBundleBuildOutputs:
    patient_longitudinal: dict[str, object]
    qc_summary: dict[str, object]
    blocked_cases: dict[str, object]
    provenance_manifest: dict[str, object]

    def write_output_dir(self, output_dir: str | Path) -> None:
        root = Path(output_dir)
        root.mkdir(parents=True, exist_ok=True)
        _write_json(root / "patient_longitudinal.json", self.patient_longitudinal)
        _write_json(root / "qc_summary.json", self.qc_summary)
        _write_json(root / "blocked_cases.json", self.blocked_cases)
        _write_json(root / "provenance_manifest.json", self.provenance_manifest)


def _load_subject_profiles(bundle_dir: Path) -> tuple[tuple[dict[str, Any], ...], str]:
    candidates = (
        bundle_dir / "subject_profiles.json",
        bundle_dir / "subject_profile.json",
    )
    for path in candidates:
        if not path.exists():
            continue
        payload = _load_json(path)
        if isinstance(payload, dict) and isinstance(payload.get("patients"), list):
            profiles = tuple(item for item in payload["patients"] if isinstance(item, dict))
        elif isinstance(payload, list):
            profiles = tuple(item for item in payload if isinstance(item, dict))
        elif isinstance(payload, dict):
            profiles = (payload,)
        else:
            raise ValueError(f"unsupported subject profile payload in {path}")
        if not profiles:
            raise ValueError(f"subject profile file {path} does not contain any profiles")
        return profiles, _relative_to(bundle_dir, path)
    raise FileNotFoundError("bundle must contain subject_profiles.json or subject_profile.json")


def _load_json_records(directory: Path, *, required: bool) -> tuple[JsonRecord, ...]:
    if not directory.exists():
        if required:
            raise FileNotFoundError(f"required bundle directory not found: {directory}")
        return ()

    records: list[JsonRecord] = []
    for path in sorted(directory.rglob("*.json")):
        payload = _load_json(path)
        if isinstance(payload, dict):
            records.append(JsonRecord(relative_path=str(path), payload=payload))
            continue
        if isinstance(payload, list):
            for index, item in enumerate(payload):
                if not isinstance(item, dict):
                    raise ValueError(f"non-object record in {path} at index {index}")
                records.append(JsonRecord(relative_path=f"{path}#{index}", payload=item))
            continue
        raise ValueError(f"unsupported record payload in {path}")
    return tuple(records)


def _load_deviation_records(directory: Path) -> tuple[JsonRecord, ...]:
    if not directory.exists():
        return ()

    records: list[JsonRecord] = []
    for path in sorted(directory.rglob("*.json")):
        payload = _load_json(path)
        if isinstance(payload, dict):
            records.append(JsonRecord(relative_path=str(path), payload=payload))
            continue
        if isinstance(payload, list):
            for index, item in enumerate(payload):
                if not isinstance(item, dict):
                    raise ValueError(f"non-object deviation record in {path} at index {index}")
                records.append(JsonRecord(relative_path=f"{path}#{index}", payload=item))
            continue
        raise ValueError(f"unsupported deviation payload in {path}")

    for path in sorted(directory.rglob("*.csv")):
        with path.open(encoding="utf-8", newline="") as handle:
            reader = csv.DictReader(handle)
            for index, row in enumerate(reader):
                records.append(
                    JsonRecord(
                        relative_path=f"{path}#{index}",
                        payload=_normalize_csv_row(row),
                    )
                )
    return tuple(records)


def _load_device_inventory_records(directory: Path) -> tuple[JsonRecord, ...]:
    if not directory.exists():
        return ()
    return _load_json_records(directory, required=False)


def _subject_lookup(subject_profiles: tuple[dict[str, Any], ...]) -> dict[str, dict[str, Any]]:
    lookup: dict[str, dict[str, Any]] = {}
    for profile in subject_profiles:
        study_subject_id = profile.get("study_subject_id")
        if not isinstance(study_subject_id, str) or not study_subject_id.strip():
            raise ValueError("every subject profile must include study_subject_id")
        patient_id = canonical_patient_id(profile)
        for key in {study_subject_id, patient_id}:
            if key in lookup and lookup[key] is not profile:
                raise ValueError(f"duplicate patient selector in subject profiles: {key}")
            lookup[key] = profile
    return lookup


def _validate_visit_records(bundle_dir: Path, visit_records: tuple[JsonRecord, ...]) -> None:
    validator = _validator(_pilot_visit_schema_path())
    errors: list[str] = []
    for record in visit_records:
        for message in _schema_errors(validator, record.payload):
            errors.append(f"{_relative_to(bundle_dir, Path(record.relative_path.split('#', 1)[0]))}: {message}")
    if errors:
        joined = "; ".join(errors)
        raise ValueError(f"pilot bundle contains visit records that fail pilot_visit schema validation: {joined}")


def _validate_ae_records(bundle_dir: Path, ae_records: tuple[JsonRecord, ...]) -> None:
    validator = _validator(_pilot_ae_schema_path())
    errors: list[str] = []
    for record in ae_records:
        for message in _schema_errors(validator, record.payload):
            errors.append(f"{_relative_to(bundle_dir, Path(record.relative_path.split('#', 1)[0]))}: {message}")
    if errors:
        joined = "; ".join(errors)
        raise ValueError(f"pilot bundle contains AE records that fail schema validation: {joined}")


def _selected_subject_profile(
    *,
    visit_records: tuple[JsonRecord, ...],
    subject_profiles: tuple[dict[str, Any], ...],
    patient_id: str | None,
) -> dict[str, Any]:
    lookup = _subject_lookup(subject_profiles)
    visit_subject_ids = sorted(
        {
            record.payload["study_subject_id"]
            for record in visit_records
            if isinstance(record.payload.get("study_subject_id"), str)
        }
    )
    if patient_id is not None:
        try:
            return lookup[patient_id]
        except KeyError as exc:
            raise ValueError(f"patient selector not found in subject profiles: {patient_id}") from exc
    if len(visit_subject_ids) != 1:
        raise ValueError(
            "bundle contains multiple study_subject_id values; pass --patient-id to select one canonical patient"
        )
    try:
        return lookup[visit_subject_ids[0]]
    except KeyError as exc:
        raise ValueError(f"missing subject profile for study_subject_id={visit_subject_ids[0]}") from exc


def _matching_ae_ids(
    ae_records: tuple[JsonRecord, ...],
    *,
    study_subject_id: str,
    visit_id: str,
) -> tuple[str, ...]:
    matched = {
        record.payload["event_id"]
        for record in ae_records
        if record.payload.get("study_subject_id") == study_subject_id
        and record.payload.get("related_visit_id") == visit_id
        and isinstance(record.payload.get("event_id"), str)
    }
    return tuple(sorted(matched))


def _matching_deviation_ids(
    deviation_records: tuple[JsonRecord, ...],
    *,
    study_subject_id: str,
    visit_id: str,
) -> tuple[str, ...]:
    matched = {
        str(record.payload["deviation_id"])
        for record in deviation_records
        if record.payload.get("study_subject_id") == study_subject_id and record.payload.get("visit_id") == visit_id
        and record.payload.get("deviation_id") is not None
    }
    return tuple(sorted(matched))


def _flag_counts(records: list[dict[str, object]], key: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    for record in records:
        for item in record[key]:
            counts[item] = counts.get(item, 0) + 1
    return dict(sorted(counts.items()))


def _device_inventory_summary(
    inventory_records: tuple[JsonRecord, ...],
    visit_payloads: tuple[dict[str, Any], ...],
) -> dict[str, object]:
    declared_ids = sorted(
        {
            item["site_device_id"]
            for record in inventory_records
            for item in (
                record.payload.get("devices", [])
                if isinstance(record.payload.get("devices"), list)
                else ([record.payload] if isinstance(record.payload, dict) else [])
            )
            if isinstance(item, dict) and isinstance(item.get("site_device_id"), str)
        }
    )
    observed_ids = sorted(
        {
            device["site_device_id"]
            for visit in visit_payloads
            for device in visit["device_metadata"]
            if isinstance(device.get("site_device_id"), str)
        }
    )
    return {
        "declared_site_device_ids": declared_ids,
        "observed_site_device_ids": observed_ids,
        "observed_device_ids_missing_from_inventory": sorted(set(observed_ids) - set(declared_ids)),
    }


def build_patient_longitudinal_bundle(
    bundle_dir: str | Path,
    *,
    patient_id: str | None = None,
    dry_run: bool = False,
) -> PilotBundleBuildOutputs:
    root = Path(bundle_dir)
    subject_profiles, subject_profile_path = _load_subject_profiles(root)
    visit_records = _load_json_records(root / "visits", required=True)
    ae_records = _load_json_records(root / "adverse_events", required=False)
    deviation_records = _load_deviation_records(root / "deviations")
    device_inventory_records = _load_device_inventory_records(root / "device_metadata")

    _validate_visit_records(root, visit_records)
    _validate_ae_records(root, ae_records)

    subject_profile = _selected_subject_profile(
        visit_records=visit_records,
        subject_profiles=subject_profiles,
        patient_id=patient_id,
    )
    study_subject_id = subject_profile["study_subject_id"]
    canonical_patient = canonical_patient_id(subject_profile)

    selected_visits = tuple(
        record for record in visit_records if record.payload.get("study_subject_id") == study_subject_id
    )
    if not selected_visits:
        raise ValueError(f"no visits found in bundle for study_subject_id={study_subject_id}")

    selected_ae = tuple(
        record for record in ae_records if record.payload.get("study_subject_id") == study_subject_id
    )
    selected_deviations = tuple(
        record for record in deviation_records if record.payload.get("study_subject_id") == study_subject_id
    )

    visit_payloads = [record.payload for record in selected_visits]
    patient_longitudinal = patient_longitudinal_from_pilot_visits(
        subject_profile=subject_profile,
        pilot_visits=visit_payloads,
    )
    patient_validation = validate_patient_payload(patient_longitudinal, schema_path=_patient_schema_path())
    if not patient_validation.valid:
        joined = "; ".join(f"{item.path}: {item.message}" for item in patient_validation.errors)
        raise ValueError(f"built patient_longitudinal payload failed schema validation: {joined}")

    normalized = normalize_patient_payload(patient_longitudinal)
    classification = classify_patient_regimes(normalized)

    visit_qc_records: list[dict[str, object]] = []
    blocked_visit_records: list[dict[str, object]] = []
    for record in sorted(
        selected_visits,
        key=lambda item: (item.payload["visit_date"], item.payload["visit_order"], item.payload["visit_id"]),
    ):
        qc_result = evaluate_pilot_visit_qc(record.payload)
        derived_flags = tuple(sorted(qc_result.derived_quality_flags))
        declared_flags = tuple(sorted(record.payload.get("quality_flags", [])))
        blocking_flags = tuple(sorted(flag for flag in derived_flags if flag in QUALITY_FLAGS_BLOCKING))
        nonblocking_flags = tuple(sorted(flag for flag in derived_flags if flag in QUALITY_FLAGS_NONBLOCKING))
        matched_ae_ids = _matching_ae_ids(selected_ae, study_subject_id=study_subject_id, visit_id=record.payload["visit_id"])
        matched_deviation_ids = _matching_deviation_ids(
            selected_deviations,
            study_subject_id=study_subject_id,
            visit_id=record.payload["visit_id"],
        )
        visit_entry = {
            "blocking_issue_codes": [item.code for item in qc_result.blocking_issues],
            "blocking_quality_flags": list(blocking_flags),
            "canonical_for_model_conditioned_use": qc_result.canonical_for_model_conditioned_use,
            "declared_quality_flags": list(declared_flags),
            "derived_quality_flags": list(derived_flags),
            "matched_adverse_event_ids": list(matched_ae_ids),
            "matched_deviation_ids": list(matched_deviation_ids),
            "missing_required_quality_flags": list(qc_result.missing_required_quality_flags),
            "nonblocking_issue_codes": [item.code for item in qc_result.nonblocking_issues],
            "nonblocking_quality_flags": list(nonblocking_flags),
            "source_record": _relative_to(root, Path(record.relative_path.split("#", 1)[0])),
            "status": qc_result.status,
            "study_subject_id": study_subject_id,
            "time_of_day_band": record.payload["refraction_context"]["time_of_day_band"],
            "treatment_source_of_adherence": record.payload["treatment_context"]["source_of_adherence"],
            "visit_date": record.payload["visit_date"],
            "visit_id": record.payload["visit_id"],
            "visit_order": record.payload["visit_order"],
        }
        visit_qc_records.append(visit_entry)
        if qc_result.status == "block":
            blocked_visit_records.append(visit_entry)

    unsupported_eyes = [
        {
            "confidence_flags": list(item.confidence_flags),
            "eye": item.eye,
            "fit_support_preview": None if item.fit_support_preview is None else item.to_json_dict()["fit_support_preview"],
            "inferable_parameters": list(item.inferable_parameters),
            "regime": item.regime,
            "unsupported_reason": item.unsupported_reason,
            "visit_count": item.visit_count,
        }
        for item in classification.eyes
        if not item.supported_for_individual_fit
    ]

    canonical_visit_count = sum(1 for item in visit_qc_records if item["canonical_for_model_conditioned_use"])
    qc_summary = {
        "canonical_fit_ready_for_any_eye": any(item.supported_for_individual_fit for item in classification.eyes),
        "classification": classification.to_json_dict(),
        "contract_version": "pilot-qc-summary-v1",
        "dry_run": dry_run,
        "patient_id": canonical_patient,
        "patient_longitudinal_schema_validation": patient_validation.to_json_dict(),
        "study_subject_id": study_subject_id,
        "summary": {
            "block_count": sum(1 for item in visit_qc_records if item["status"] == "block"),
            "blocking_quality_flag_counts": _flag_counts(visit_qc_records, "blocking_quality_flags"),
            "canonical_visit_count": canonical_visit_count,
            "nonblocking_quality_flag_counts": _flag_counts(visit_qc_records, "nonblocking_quality_flags"),
            "pass_count": sum(1 for item in visit_qc_records if item["status"] == "pass"),
            "unsupported_eye_count": len(unsupported_eyes),
            "visit_count": len(visit_qc_records),
            "warning_count": sum(1 for item in visit_qc_records if item["status"] == "warning"),
        },
        "visits": visit_qc_records,
    }

    blocked_cases = {
        "canonical_fit_ready_for_any_eye": any(item.supported_for_individual_fit for item in classification.eyes),
        "contract_version": "pilot-blocked-cases-v1",
        "dry_run": dry_run,
        "patient_id": canonical_patient,
        "study_subject_id": study_subject_id,
        "summary": {
            "blocked_visit_count": len(blocked_visit_records),
            "unsupported_eye_count": len(unsupported_eyes),
        },
        "blocked_visits": blocked_visit_records,
        "unsupported_eyes": unsupported_eyes,
    }

    bundle_manifest_payload = _load_json(root / subject_profile_path)
    provenance_manifest = {
        "builder_traceability": {
            "builder_module": "src/myopia_twin/io/pilot_bundle_builder.py",
            "cli_module": "src/myopia_twin/cli/build_patient_longitudinal.py",
            "patient_longitudinal_schema_path": str(_patient_schema_path()),
            "pilot_adverse_event_schema_path": str(_pilot_ae_schema_path()),
            "pilot_transform_module": "src/myopia_twin/io/pilot_transform.py",
            "pilot_visit_schema_path": str(_pilot_visit_schema_path()),
            "qc_rules_module": "src/myopia_twin/io/qc_rules.py",
        },
        "bundle_id": bundle_manifest_payload.get("bundle_id"),
        "bundle_root": str(root.resolve()),
        "bundle_status": (
            "has_blocked_cases"
            if blocked_visit_records or unsupported_eyes
            else "ready_for_canonical_patient_longitudinal"
        ),
        "contract_version": "pilot-provenance-manifest-v1",
        "counts": {
            "adverse_event_records": len(selected_ae),
            "deviation_records": len(selected_deviations),
            "device_inventory_records": len(device_inventory_records),
            "subject_profiles": len(subject_profiles),
            "visit_records": len(selected_visits),
        },
        "device_inventory_summary": _device_inventory_summary(device_inventory_records, tuple(visit_payloads)),
        "dry_run": dry_run,
        "input_files": {
            "adverse_events": sorted(
                {
                    _relative_to(root, Path(item.relative_path.split("#", 1)[0]))
                    for item in selected_ae
                }
            ),
            "deviations": sorted(
                {
                    _relative_to(root, Path(item.relative_path.split("#", 1)[0]))
                    for item in selected_deviations
                }
            ),
            "device_metadata": sorted(
                {
                    _relative_to(root, Path(item.relative_path.split("#", 1)[0]))
                    for item in device_inventory_records
                }
            ),
            "subject_profiles": [subject_profile_path],
            "visits": sorted(
                {
                    _relative_to(root, Path(item.relative_path.split("#", 1)[0]))
                    for item in selected_visits
                }
            ),
        },
        "matched_log_ids": {
            "adverse_event_ids": sorted(
                {
                    str(item.payload["event_id"])
                    for item in selected_ae
                    if item.payload.get("event_id") is not None
                }
            ),
            "deviation_ids": sorted(
                {
                    str(item.payload["deviation_id"])
                    for item in selected_deviations
                    if item.payload.get("deviation_id") is not None
                }
            ),
        },
        "patient_id": canonical_patient,
        "patient_longitudinal_schema_validation": patient_validation.to_json_dict(),
        "site_ids": sorted(
            {
                str(item.payload["site_id"])
                for item in selected_visits
                if item.payload.get("site_id") is not None
            }
        ),
        "study_subject_id": study_subject_id,
        "visit_ids": sorted(str(item.payload["visit_id"]) for item in selected_visits),
    }

    return PilotBundleBuildOutputs(
        patient_longitudinal=patient_longitudinal,
        qc_summary=qc_summary,
        blocked_cases=blocked_cases,
        provenance_manifest=provenance_manifest,
    )
