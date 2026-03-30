from __future__ import annotations

from datetime import date
from importlib.util import find_spec
from json import JSONDecodeError, loads
from pathlib import Path

from myopia_twin.data_registry.models import (
    ACCESS_TYPES,
    ADAPTER_STATUSES,
    AVAILABILITY_FLAGS,
    LONGITUDINALITY_TYPES,
    SCHEMA_STATUSES,
    UTILITY_RATINGS,
    DatasetRegistry,
    DatasetRegistryEntry,
)


def _module_name(module_ref: str) -> str:
    return module_ref.split(":", 1)[0]


def _module_exists(module_ref: str) -> bool:
    return find_spec(_module_name(module_ref)) is not None


def load_registry_payload(path: str | Path) -> dict[str, object]:
    source = Path(path)
    text = source.read_text(encoding="utf-8")
    try:
        payload = loads(text)
    except JSONDecodeError:
        try:
            import yaml
        except ImportError as exc:
            raise ValueError(
                "registry.yaml is not JSON-compatible and PyYAML is unavailable"
            ) from exc
        payload = yaml.safe_load(text)
    if not isinstance(payload, dict):
        raise TypeError("registry payload must deserialize to an object")
    return payload


def _validate_entry(
    entry: DatasetRegistryEntry,
    *,
    repo_root: Path | None,
) -> list[str]:
    issues: list[str] = []
    if entry.access_type not in ACCESS_TYPES:
        issues.append(f"{entry.dataset_id}:invalid_access_type")
    if entry.longitudinality not in LONGITUDINALITY_TYPES:
        issues.append(f"{entry.dataset_id}:invalid_longitudinality")
    for field_name, value in (
        ("axial_length", entry.axial_length),
        ("cycloplegic_ser", entry.cycloplegic_ser),
        ("keratometry_or_corneal_data", entry.keratometry_or_corneal_data),
        ("treatment_provenance", entry.treatment_provenance),
        ("multimodal_imaging", entry.multimodal_imaging),
    ):
        if value not in AVAILABILITY_FLAGS:
            issues.append(f"{entry.dataset_id}:invalid_availability:{field_name}")
    for field_name, value in entry.utility.to_json_dict().items():
        if value not in UTILITY_RATINGS:
            issues.append(f"{entry.dataset_id}:invalid_utility:{field_name}")
    if not entry.source_urls:
        issues.append(f"{entry.dataset_id}:missing_sources")
    adapter_contract = entry.adapter_contract
    if adapter_contract.adapter_status not in ADAPTER_STATUSES:
        issues.append(f"{entry.dataset_id}:invalid_adapter_contract_status")
    if adapter_contract.schema_status not in SCHEMA_STATUSES:
        issues.append(f"{entry.dataset_id}:invalid_adapter_contract_schema_status")
    if adapter_contract.adapter_status == "placeholder_ready" and not adapter_contract.adapter_placeholder_module:
        issues.append(f"{entry.dataset_id}:adapter_contract_module_missing")
    if adapter_contract.adapter_placeholder_module and not _module_exists(adapter_contract.adapter_placeholder_module):
        issues.append(f"{entry.dataset_id}:adapter_contract_module_not_importable")
    if adapter_contract.schema_status == "placeholder_ready" and not adapter_contract.schema_placeholder_path:
        issues.append(f"{entry.dataset_id}:adapter_contract_schema_missing")
    if repo_root is not None and adapter_contract.schema_placeholder_path:
        if not (repo_root / adapter_contract.schema_placeholder_path).exists():
            issues.append(f"{entry.dataset_id}:adapter_contract_schema_not_found")
    if repo_root is not None and adapter_contract.ingestion_doc_path:
        if not (repo_root / adapter_contract.ingestion_doc_path).exists():
            issues.append(f"{entry.dataset_id}:ingestion_doc_not_found")
    if entry.access_type == "open":
        contract = entry.open_dataset_contract
        if contract.adapter_status not in ADAPTER_STATUSES:
            issues.append(f"{entry.dataset_id}:invalid_adapter_status")
        if contract.schema_status not in SCHEMA_STATUSES:
            issues.append(f"{entry.dataset_id}:invalid_schema_status")
        if contract.adapter_status != "placeholder_ready":
            issues.append(f"{entry.dataset_id}:open_missing_adapter_placeholder")
        if contract.schema_status != "placeholder_ready":
            issues.append(f"{entry.dataset_id}:open_missing_schema_placeholder")
        if not contract.adapter_placeholder_module:
            issues.append(f"{entry.dataset_id}:adapter_placeholder_module_missing")
        elif not _module_exists(contract.adapter_placeholder_module):
            issues.append(f"{entry.dataset_id}:adapter_placeholder_module_not_importable")
        if not contract.schema_placeholder_path:
            issues.append(f"{entry.dataset_id}:schema_placeholder_path_missing")
        if repo_root is not None and contract.schema_placeholder_path:
            if not (repo_root / contract.schema_placeholder_path).exists():
                issues.append(f"{entry.dataset_id}:schema_placeholder_not_found")
    return issues


def validate_registry_payload(
    payload: dict[str, object],
    *,
    repo_root: str | Path | None = None,
) -> DatasetRegistry:
    registry = DatasetRegistry.from_dict(payload)
    issues: list[str] = []
    if not registry.registry_version.strip():
        issues.append("registry_version_missing")
    try:
        date.fromisoformat(registry.curated_on)
    except ValueError:
        issues.append("curated_on_invalid")
    if not registry.entries:
        issues.append("registry_entries_missing")
    seen_ids: set[str] = set()
    root_path = None if repo_root is None else Path(repo_root)
    for entry in registry.entries:
        if entry.dataset_id in seen_ids:
            issues.append(f"duplicate_dataset_id:{entry.dataset_id}")
        seen_ids.add(entry.dataset_id)
        issues.extend(_validate_entry(entry, repo_root=root_path))
    if issues:
        raise ValueError("; ".join(sorted(issues)))
    return registry


def validate_registry_file(
    path: str | Path,
    *,
    repo_root: str | Path | None = None,
) -> DatasetRegistry:
    return validate_registry_payload(
        load_registry_payload(path),
        repo_root=repo_root,
    )
