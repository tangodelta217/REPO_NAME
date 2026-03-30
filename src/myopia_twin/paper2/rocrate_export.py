from __future__ import annotations

from dataclasses import dataclass
import json
from pathlib import Path
import shutil
from typing import Any, Literal

from myopia_twin.paper2.artifact_provenance import file_sha256
from myopia_twin.paper2.bundle_contract import validate_release_bundle_directory
from myopia_twin.paper2.release_builder import (
    PAPER2_ACCEPTANCE_SNAPSHOT_FILENAME,
    PAPER2_ACCEPTANCE_TABLE_FILENAME,
    PAPER2_RELEASE_CHECKSUMS_FILENAME,
    PAPER2_RELEASE_MANIFEST_FILENAME,
    PAPER2_THRESHOLD_NOTE_FILENAME,
)
from myopia_twin.paper2.release_bundle import (
    BUNDLE_ARTIFACT_MANIFEST_FILENAME,
    PAPER2_RELEASE_BUNDLE_CHECKSUMS_FILENAME,
    PAPER2_RELEASE_BUNDLE_MANIFEST_FILENAME,
    PAPER2_RELEASE_BUNDLE_SUMMARY_FILENAME,
)

RO_CRATE_METADATA_FILENAME = "ro-crate-metadata.json"
SurfaceKind = Literal["paper2_release_bundle", "paper2_governance_release"]

_REPO_ROOT = Path(__file__).resolve().parents[3]
_CONFORMANCE_CONTRACT_PATH = _REPO_ROOT / "data" / "contracts" / "paper2_release_surface_conformance_v1.json"
_RO_CRATE_CONTEXT = "https://w3id.org/ro/crate/1.1/context"


@dataclass(frozen=True)
class Paper2ROCrateExportResult:
    source_root: Path
    output_dir: Path
    surface_kind: SurfaceKind
    metadata_path: Path
    metadata_payload: dict[str, Any]


@dataclass(frozen=True)
class Paper2ReleaseSurfaceConformanceResult:
    release_bundle_root: Path
    governance_release_root: Path
    contract_version: str
    overall_status: str
    checks: tuple[dict[str, Any], ...]
    release_bundle_summary: dict[str, Any]
    governance_release_summary: dict[str, Any]


def _load_json(path: Path) -> dict[str, Any]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError(f"json_payload_invalid:not_object:{path}")
    return payload


def _encoding_format(path: Path) -> str:
    suffix = path.suffix.lower()
    if suffix == ".json":
        return "application/json"
    if suffix == ".md":
        return "text/markdown"
    if suffix == ".txt":
        return "text/plain"
    if suffix == ".csv":
        return "text/csv"
    if suffix == ".svg":
        return "image/svg+xml"
    return "application/octet-stream"


def _sum_count_maps(maps: list[dict[str, object]]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for payload in maps:
        for key, value in payload.items():
            name = str(key)
            counts[name] = counts.get(name, 0) + int(value)
    return dict(sorted(counts.items()))


def _int_value(value: object) -> int:
    if value in (None, ""):
        return 0
    return int(value)


def load_paper2_release_surface_conformance_contract() -> dict[str, Any]:
    return _load_json(_CONFORMANCE_CONTRACT_PATH)


def detect_paper2_surface_kind(root: str | Path) -> SurfaceKind:
    target = Path(root)
    has_bundle = (target / PAPER2_RELEASE_BUNDLE_MANIFEST_FILENAME).exists()
    has_governance = (target / PAPER2_RELEASE_MANIFEST_FILENAME).exists()
    if has_bundle and has_governance:
        raise ValueError("paper2_surface_kind_ambiguous")
    if has_bundle:
        return "paper2_release_bundle"
    if has_governance:
        return "paper2_governance_release"
    raise ValueError("paper2_surface_kind_unknown")


def _bundle_surface_summary(root: Path) -> dict[str, Any]:
    manifest = validate_release_bundle_directory(
        root,
        manifest_filename=PAPER2_RELEASE_BUNDLE_MANIFEST_FILENAME,
        artifact_manifest_filename=BUNDLE_ARTIFACT_MANIFEST_FILENAME,
        checksums_filename=PAPER2_RELEASE_BUNDLE_CHECKSUMS_FILENAME,
    )
    existing = manifest.get("surface_conformance_summary")
    if isinstance(existing, dict):
        return dict(existing)

    bundle_manifests = [
        _load_json(root / str(bundle["manifest_path"]))
        for bundle in manifest.get("bundles", [])
    ]
    support_maps = [payload["support_summary"] for payload in bundle_manifests]
    abstention_maps = [payload["abstention_summary"] for payload in bundle_manifests]
    evaluation_counts = _sum_count_maps([payload["evaluation_status_counts"] for payload in abstention_maps])
    total_windows = sum(evaluation_counts.values())
    abstain = int(evaluation_counts.get("abstain", 0))
    gray_zone = int(evaluation_counts.get("gray_zone", 0))
    boundary = []
    for payload in bundle_manifests:
        for warning in payload.get("boundary_warnings", []):
            warning_text = str(warning)
            if warning_text not in boundary:
                boundary.append(warning_text)
    return {
        "summary_contract_version": "paper2-release-surface-conformance-summary-v1",
        "surface_id": "paper2_release_bundle",
        "model_version": manifest["model_version"],
        "priors_version": manifest["priors_version"],
        "release_gate_version": manifest["release_gate_version"],
        "provenance_summary": {
            "bundle_count": len(bundle_manifests),
            "source_context_revision_state": manifest["source_context"]["source_revision_state"],
            "source_context_revision_present": bool(manifest["source_context"].get("source_revision")),
        },
        "support_summary": {
            "bundle_count": len(bundle_manifests),
            "observed_visit_support_counts": _sum_count_maps(
                [payload["observed_visit_support_counts"] for payload in support_maps]
            ),
            "fit_support_status_counts": _sum_count_maps(
                [payload["fit_support_status_counts"] for payload in support_maps]
            ),
            "set_valued_support_status_counts": _sum_count_maps(
                [payload["set_valued_support_status_counts"] for payload in support_maps]
            ),
        },
        "abstention_summary": {
            "bundle_count": len(bundle_manifests),
            "evaluation_status_counts": evaluation_counts,
            "robust_status_counts": _sum_count_maps([payload["robust_status_counts"] for payload in abstention_maps]),
            "abstention_rate": None if total_windows == 0 else round(abstain / total_windows, 6),
            "gray_zone_rate": None if total_windows == 0 else round(gray_zone / total_windows, 6),
        },
        "research_boundary": boundary,
    }


def _governance_surface_summary(root: Path) -> dict[str, Any]:
    manifest = _load_json(root / PAPER2_RELEASE_MANIFEST_FILENAME)
    existing = manifest.get("surface_conformance_summary")
    if isinstance(existing, dict):
        return dict(existing)

    snapshot = _load_json(root / PAPER2_ACCEPTANCE_SNAPSHOT_FILENAME)
    ranking_rows: list[dict[str, str]] = []
    ranking_path = root / "ranking_bundle" / "ranking_stability_table.csv"
    if ranking_path.exists():
        lines = ranking_path.read_text(encoding="utf-8").splitlines()
        if lines:
            headers = lines[0].split(",")
            for line in lines[1:]:
                values = line.split(",")
                ranking_rows.append(dict(zip(headers, values)))
    evidence_counts: dict[str, int] = {}
    for row in snapshot.get("rows", []):
        if not isinstance(row, dict):
            continue
        state = str(row.get("evidence_state") or "missing")
        evidence_counts[state] = evidence_counts.get(state, 0) + 1
    total_windows = sum(_int_value(row.get("replay_window_count")) for row in ranking_rows)
    gray_zone_windows = sum(_int_value(row.get("robust_gray_zone_window_count")) for row in ranking_rows)
    abstain_windows = sum(_int_value(row.get("robust_abstain_window_count")) for row in ranking_rows)
    return {
        "summary_contract_version": "paper2-release-surface-conformance-summary-v1",
        "surface_id": "paper2_governance_release",
        "model_version": None,
        "priors_version": None,
        "release_gate_version": None,
        "provenance_summary": {
            "acceptance_warning": snapshot.get("warning"),
            "acceptance_warning_present": bool(snapshot.get("warning")),
            "threshold_note_warning_present": str(snapshot.get("warning") or "")
            in (root / PAPER2_THRESHOLD_NOTE_FILENAME).read_text(encoding="utf-8"),
            "included_artifact_count": len(manifest.get("included_artifacts", [])),
            "release_validation_mode": manifest.get("release_validation_mode"),
        },
        "support_summary": {
            "snapshot_status_counts": dict(snapshot.get("status_counts", {})),
            "evidence_state_counts": dict(sorted(evidence_counts.items())),
            "candidate_only_pending_governance_count": int(
                dict(snapshot.get("status_counts", {})).get("candidate_only_pending_governance", 0)
            ),
            "blocked_status_count": sum(
                count
                for status, count in dict(snapshot.get("status_counts", {})).items()
                if str(status).startswith("blocked_")
            ),
        },
        "abstention_summary": {
            "ranking_window_count": total_windows,
            "ranking_evaluable_window_count": sum(_int_value(row.get("evaluable_window_count")) for row in ranking_rows),
            "ranking_blocked_window_count": sum(_int_value(row.get("blocked_window_count")) for row in ranking_rows),
            "robust_gray_zone_window_count": gray_zone_windows,
            "robust_abstain_window_count": abstain_windows,
            "robust_gray_zone_rate": None if total_windows == 0 else round(gray_zone_windows / total_windows, 6),
            "robust_abstain_rate": None if total_windows == 0 else round(abstain_windows / total_windows, 6),
        },
        "research_boundary": [
            str(snapshot.get("warning") or ""),
            "paper2_governance_release_is_not_clinical_validation",
        ],
    }


def _required_relative_paths(root: Path, surface_kind: SurfaceKind) -> list[str]:
    if surface_kind == "paper2_release_bundle":
        manifest = _load_json(root / PAPER2_RELEASE_BUNDLE_MANIFEST_FILENAME)
        paths = [
            PAPER2_RELEASE_BUNDLE_MANIFEST_FILENAME,
            PAPER2_RELEASE_BUNDLE_SUMMARY_FILENAME,
            PAPER2_RELEASE_BUNDLE_CHECKSUMS_FILENAME,
        ]
        for bundle in manifest["bundles"]:
            paths.append(str(bundle["manifest_path"]))
            bundle_summary = Path(str(bundle["relative_path"])) / "bundle_summary.md"
            if (root / bundle_summary).exists():
                paths.append(bundle_summary.as_posix())
        return paths
    return [
        PAPER2_RELEASE_MANIFEST_FILENAME,
        PAPER2_RELEASE_CHECKSUMS_FILENAME,
        "paper2_acceptance_input_manifest.json",
        "paper2_acceptance_lineage_manifest.json",
        PAPER2_ACCEPTANCE_SNAPSHOT_FILENAME,
        PAPER2_ACCEPTANCE_TABLE_FILENAME,
        PAPER2_THRESHOLD_NOTE_FILENAME,
    ]


def _copy_surface_tree(source_root: Path, output_dir: Path, *, force_overwrite: bool) -> None:
    if output_dir.exists():
        if not force_overwrite:
            raise FileExistsError("existing_rocrate_output_requires_force_overwrite")
        shutil.rmtree(output_dir)
    shutil.copytree(source_root, output_dir)


def _file_entity(crate_root: Path, relative_path: str) -> dict[str, object]:
    target = crate_root / relative_path
    return {
        "@id": relative_path,
        "@type": "File",
        "name": target.name,
        "encodingFormat": _encoding_format(target),
        "contentSize": target.stat().st_size,
        "sha256": file_sha256(target),
    }


def build_paper2_rocrate_metadata(
    source_root: str | Path,
    *,
    surface_kind: SurfaceKind | None = None,
) -> dict[str, Any]:
    root = Path(source_root)
    resolved_kind = surface_kind or detect_paper2_surface_kind(root)
    contract = load_paper2_release_surface_conformance_contract()
    if resolved_kind == "paper2_release_bundle":
        manifest = _load_json(root / PAPER2_RELEASE_BUNDLE_MANIFEST_FILENAME)
        summary = _bundle_surface_summary(root)
        dataset_name = "Paper 2 Synthetic Release Bundle"
        description = "Research-only RO-Crate wrapper for the governed synthetic Paper 2 release bundle."
        published = manifest["generated_at_utc"]
    else:
        manifest = _load_json(root / PAPER2_RELEASE_MANIFEST_FILENAME)
        summary = _governance_surface_summary(root)
        dataset_name = "Paper 2 Governance Release Package"
        description = "Research-only RO-Crate wrapper for the governed Paper 2 acceptance release package."
        published = manifest["released_at_utc"]

    has_part = _required_relative_paths(root, resolved_kind)
    graph: list[dict[str, object]] = [
        {
            "@id": RO_CRATE_METADATA_FILENAME,
            "@type": "CreativeWork",
            "about": {"@id": "./"},
            "conformsTo": {"@id": "https://w3id.org/ro/crate/1.1"},
        },
        {
            "@id": "./",
            "@type": "Dataset",
            "name": dataset_name,
            "description": description,
            "datePublished": published,
            "version": summary["summary_contract_version"],
            "keywords": [
                "FAIR",
                "RO-Crate",
                "machine-actionable",
                "Paper 2",
                "research-only",
                "not-clinical-validation",
            ],
            "usageInfo": "research_artifact_packaging_only_not_clinical_validation",
            "conformsTo": [
                {"@id": "#paper2-rocrate-profile-v1"},
                {"@id": "#paper2-release-surface-conformance-v1"},
            ],
            "hasPart": [{"@id": relative_path} for relative_path in has_part],
        },
        {
            "@id": "#paper2-rocrate-profile-v1",
            "@type": "CreativeWork",
            "name": "Paper 2 RO-Crate Profile v1",
            "identifier": "docs/implementation/PAPER2_ROCRATE_PROFILE_v1.md",
        },
        {
            "@id": "#paper2-release-surface-conformance-v1",
            "@type": "CreativeWork",
            "name": "Paper 2 Release Surface Conformance v1",
            "identifier": "data/contracts/paper2_release_surface_conformance_v1.json",
            "version": contract["contract_version"],
        },
        {
            "@id": "#paper2-research-boundary",
            "@type": "CreativeWork",
            "name": "Research Boundary",
            "text": "research_artifact_packaging_only_not_clinical_validation",
        },
    ]
    graph.extend(_file_entity(root, relative_path) for relative_path in has_part)
    return {
        "@context": _RO_CRATE_CONTEXT,
        "@graph": graph,
        "paper2_surface_kind": resolved_kind,
        "paper2_surface_conformance_summary": summary,
    }


def export_paper2_rocrate(
    source_root: str | Path,
    *,
    output_dir: str | Path | None = None,
    surface_kind: SurfaceKind | None = None,
    force_overwrite: bool = False,
) -> Paper2ROCrateExportResult:
    source = Path(source_root)
    target = source if output_dir is None else Path(output_dir)
    if target != source:
        _copy_surface_tree(source, target, force_overwrite=force_overwrite)
    metadata_payload = build_paper2_rocrate_metadata(target, surface_kind=surface_kind)
    metadata_path = target / RO_CRATE_METADATA_FILENAME
    metadata_path.write_text(
        json.dumps(metadata_payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    return Paper2ROCrateExportResult(
        source_root=source,
        output_dir=target,
        surface_kind=metadata_payload["paper2_surface_kind"],
        metadata_path=metadata_path,
        metadata_payload=metadata_payload,
    )


def validate_paper2_rocrate_minimum(root: str | Path) -> dict[str, Any]:
    crate_root = Path(root)
    payload = _load_json(crate_root / RO_CRATE_METADATA_FILENAME)
    graph = payload.get("@graph")
    if not isinstance(graph, list):
        raise ValueError("paper2_rocrate_invalid:graph_not_list")
    entities = {
        str(item.get("@id")): item
        for item in graph
        if isinstance(item, dict) and isinstance(item.get("@id"), str)
    }
    dataset = entities.get("./")
    if not isinstance(dataset, dict):
        raise ValueError("paper2_rocrate_invalid:missing_root_dataset")
    has_part = dataset.get("hasPart")
    if not isinstance(has_part, list) or not has_part:
        raise ValueError("paper2_rocrate_invalid:missing_has_part")
    part_ids = []
    for item in has_part:
        if not isinstance(item, dict) or not isinstance(item.get("@id"), str):
            raise ValueError("paper2_rocrate_invalid:has_part_entry")
        relative_path = item["@id"]
        part_ids.append(relative_path)
        if not (crate_root / relative_path).exists():
            raise ValueError(f"paper2_rocrate_invalid:missing_part:{relative_path}")
    if RO_CRATE_METADATA_FILENAME not in entities:
        raise ValueError("paper2_rocrate_invalid:missing_metadata_descriptor")
    return {
        "crate_root": crate_root,
        "part_count": len(part_ids),
        "part_ids": tuple(part_ids),
    }


def evaluate_paper2_release_surface_conformance(
    *,
    release_bundle_root: str | Path,
    governance_release_root: str | Path,
) -> Paper2ReleaseSurfaceConformanceResult:
    contract = load_paper2_release_surface_conformance_contract()
    bundle_root = Path(release_bundle_root)
    governance_root = Path(governance_release_root)
    bundle_summary = _bundle_surface_summary(bundle_root)
    governance_summary = _governance_surface_summary(governance_root)

    checks: list[dict[str, Any]] = []

    def _add_check(check_id: str, status: str, detail: str, **extra: object) -> None:
        checks.append({"check_id": check_id, "status": status, "detail": detail, **extra})

    for field in ("model_version", "priors_version", "release_gate_version"):
        left_value = bundle_summary.get(field)
        right_value = governance_summary.get(field)
        _add_check(
            f"shared_{field}",
            "pass" if left_value == right_value and left_value is not None else "fail",
            "shared_version_tuple_must_match",
            left_value=left_value,
            right_value=right_value,
        )

    bundle_provenance = dict(bundle_summary.get("provenance_summary", {}))
    governance_provenance = dict(governance_summary.get("provenance_summary", {}))
    _add_check(
        "bundle_provenance_minimum",
        "pass"
        if bundle_provenance.get("bundle_count")
        and bundle_provenance.get("source_context_revision_state") in {"available", "unavailable"}
        else "fail",
        "bundle_release_must_expose_source_context_state_and_bundle_count",
        observed=bundle_provenance,
    )
    governance_manifest = _load_json(governance_root / PAPER2_RELEASE_MANIFEST_FILENAME)
    _add_check(
        "governance_provenance_minimum",
        "pass"
        if governance_provenance.get("acceptance_warning_present")
        and governance_manifest.get("collection_manifest_sha256")
        and governance_manifest.get("lineage_manifest_sha256")
        else "fail",
        "governance_release_must_expose_acceptance_warning_and_lineage_hashes",
        observed=governance_provenance,
    )

    checksum_lines = (bundle_root / PAPER2_RELEASE_BUNDLE_CHECKSUMS_FILENAME).read_text(encoding="utf-8").splitlines()
    governance_checksum_lines = (governance_root / PAPER2_RELEASE_CHECKSUMS_FILENAME).read_text(encoding="utf-8").splitlines()
    _add_check(
        "checksums_present_both",
        "pass"
        if checksum_lines
        and governance_checksum_lines
        and any(
            item.get("artifact_role") == "checksum_manifest"
            for item in governance_manifest.get("included_artifacts", [])
            if isinstance(item, dict)
        )
        else "fail",
        "both_surfaces_must_expose_checksum_inventory",
        bundle_checksum_entries=len(checksum_lines),
        governance_checksum_entries=len(governance_checksum_lines),
    )

    bundle_support = dict(bundle_summary.get("support_summary", {}))
    governance_support = dict(governance_summary.get("support_summary", {}))
    _add_check(
        "support_surface_coherent",
        "pass"
        if bundle_support.get("observed_visit_support_counts")
        and governance_support.get("snapshot_status_counts")
        and governance_support.get("evidence_state_counts")
        else "fail",
        "both_surfaces_must_expose_nonempty_support_summaries",
        bundle_support=bundle_support,
        governance_support=governance_support,
    )

    bundle_abstention = dict(bundle_summary.get("abstention_summary", {}))
    governance_abstention = dict(governance_summary.get("abstention_summary", {}))
    governance_total = _int_value(governance_abstention.get("ranking_window_count"))
    governance_accounted = (
        _int_value(governance_abstention.get("ranking_evaluable_window_count"))
        + _int_value(governance_abstention.get("ranking_blocked_window_count"))
    )
    _add_check(
        "abstention_surface_coherent",
        "pass"
        if bundle_abstention.get("evaluation_status_counts")
        and governance_total >= governance_accounted
        and governance_total >= _int_value(governance_abstention.get("robust_gray_zone_window_count"))
        else "fail",
        "both_surfaces_must_expose_coherent_abstention_summaries",
        bundle_abstention=bundle_abstention,
        governance_abstention=governance_abstention,
    )

    bundle_boundary = set(str(item) for item in bundle_summary.get("research_boundary", []))
    governance_boundary = set(str(item) for item in governance_summary.get("research_boundary", []))
    _add_check(
        "research_only_boundary_present",
        "pass"
        if any("research" in item for item in bundle_boundary) and any("research" in item for item in governance_boundary)
        else "fail",
        "both_surfaces_must_remain_research_only",
        bundle_boundary=sorted(bundle_boundary),
        governance_boundary=sorted(governance_boundary),
    )

    overall_status = "conformant" if all(item["status"] == "pass" for item in checks) else "drift_detected"
    return Paper2ReleaseSurfaceConformanceResult(
        release_bundle_root=bundle_root,
        governance_release_root=governance_root,
        contract_version=str(contract["contract_version"]),
        overall_status=overall_status,
        checks=tuple(checks),
        release_bundle_summary=bundle_summary,
        governance_release_summary=governance_summary,
    )
