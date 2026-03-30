from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

from myopia_twin.data_registry.validators import validate_registry_file


REGISTRY_DOC_MANIFEST_START = "<!-- REGISTRY_SYNC_MANIFEST_START -->"
REGISTRY_DOC_MANIFEST_END = "<!-- REGISTRY_SYNC_MANIFEST_END -->"
PRIORITY_DOC_MANIFEST_START = "<!-- PRIORITY_SYNC_MANIFEST_START -->"
PRIORITY_DOC_MANIFEST_END = "<!-- PRIORITY_SYNC_MANIFEST_END -->"


@dataclass(frozen=True)
class RegistryDocSyncReport:
    valid: bool
    errors: tuple[str, ...]


def _extract_manifest(text: str, *, start_marker: str, end_marker: str) -> dict[str, object]:
    if start_marker not in text or end_marker not in text:
        raise ValueError(f"missing sync manifest markers: {start_marker} .. {end_marker}")
    after_start = text.split(start_marker, 1)[1]
    manifest_text = after_start.split(end_marker, 1)[0].strip()
    if not manifest_text:
        raise ValueError(f"empty sync manifest between markers: {start_marker} .. {end_marker}")
    return json.loads(manifest_text)


def load_registry_doc_manifest(path: str | Path) -> dict[str, object]:
    text = Path(path).read_text(encoding="utf-8")
    return _extract_manifest(
        text,
        start_marker=REGISTRY_DOC_MANIFEST_START,
        end_marker=REGISTRY_DOC_MANIFEST_END,
    )


def load_priority_doc_manifest(path: str | Path) -> dict[str, object]:
    text = Path(path).read_text(encoding="utf-8")
    return _extract_manifest(
        text,
        start_marker=PRIORITY_DOC_MANIFEST_START,
        end_marker=PRIORITY_DOC_MANIFEST_END,
    )


def validate_registry_doc_sync(repo_root: str | Path) -> RegistryDocSyncReport:
    root = Path(repo_root)
    registry = validate_registry_file(root / "data" / "external" / "registry.yaml", repo_root=root)
    registry_manifest = load_registry_doc_manifest(root / "docs" / "data" / "REAL_DATA_REGISTRY.md")
    priority_manifest = load_priority_doc_manifest(root / "docs" / "data" / "DATASET_PRIORITY_RANKING.md")

    registry_ids = [entry.dataset_id for entry in registry.entries]
    doc_registry_ids = list(registry_manifest.get("registry_dataset_ids", ()))
    doc_real_world = list(registry_manifest.get("real_world_priority_order", ()))
    doc_open_lane = list(registry_manifest.get("open_lane_priority_order", ()))
    priority_real_world = list(priority_manifest.get("lane_real_world_priority", ()))
    priority_open_lane = list(priority_manifest.get("lane_open_priority", ()))
    priority_executive_target = priority_manifest.get("executive_target")

    errors: list[str] = []
    if registry_ids != doc_registry_ids:
        errors.append(
            "registry dataset order/id drift between data/external/registry.yaml and REAL_DATA_REGISTRY.md"
        )
    if priority_real_world != doc_real_world:
        errors.append("real-world priority drift between REAL_DATA_REGISTRY.md and DATASET_PRIORITY_RANKING.md")
    if priority_open_lane != doc_open_lane:
        errors.append("open-lane priority drift between REAL_DATA_REGISTRY.md and DATASET_PRIORITY_RANKING.md")

    open_ids = [entry.dataset_id for entry in registry.entries if entry.access_type == "open"]
    if priority_open_lane != open_ids:
        errors.append("priority open-lane manifest does not match open entries in registry.yaml")

    real_world_expected = [dataset_id for dataset_id in registry_ids if dataset_id not in open_ids]
    if priority_real_world != real_world_expected:
        errors.append("priority real-world manifest does not match non-open entries in registry.yaml")

    if not priority_real_world:
        errors.append("priority manifest must list at least one real-world target")
    elif priority_executive_target != priority_real_world[0]:
        errors.append("executive target must match the first real-world priority target")

    return RegistryDocSyncReport(valid=not errors, errors=tuple(errors))
