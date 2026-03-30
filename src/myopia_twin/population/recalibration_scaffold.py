from __future__ import annotations

from dataclasses import dataclass
from json import JSONDecodeError, loads
from pathlib import Path
from typing import Any, Literal

from myopia_twin.governance.prior_lineage import load_frozen_population_lineage
from myopia_twin.governance.release_posture import context_of_use_status
from myopia_twin.population.frozen import frozen_population_layer_v1

RecalibrationWorkflowStatus = Literal["not_enough_data", "dry_run_only", "ready_for_recalibration"]

_REPO_ROOT = Path(__file__).resolve().parents[3]
DEFAULT_RECALIBRATION_TEMPLATE_PATH = (
    _REPO_ROOT / "configs" / "recalibration" / "population_recalibration_template.yaml"
)


@dataclass(frozen=True)
class SiteArtifactClosure:
    site_device_qualification_closed: bool
    device_harmonization_policy_closed: bool
    pilot_site_starter_packet_closed: bool
    local_device_inventory_resolved: bool
    no_numeric_cross_device_correction_required: bool


@dataclass(frozen=True)
class CanonicalityFilters:
    require_axial_length: bool
    require_provenance_closed: bool
    exclude_mixed_device_unharmonized: bool
    exclude_washout_incomplete: bool
    exclude_ortho_k_optical_contamination: bool
    require_complete_cycloplegia_for_ser: bool
    same_device_same_software_preferred: bool
    minimum_interpretable_visits_per_subject: int
    preferred_interpretable_visits_per_subject: int


@dataclass(frozen=True)
class DataReadiness:
    real_deidentified_dataset_attached: bool
    dataset_manifest_path: str | None
    declared_subject_count: int
    declared_canonical_subject_count: int
    minimum_interpretable_visits_observed: int
    notes: str


@dataclass(frozen=True)
class RecalibrationScaffoldConfig:
    scaffold_version: str
    frozen_population_version: str
    frozen_population_path: str
    frozen_population_lineage_path: str
    required_context_of_use: str
    intent: str
    site_artifacts: SiteArtifactClosure
    canonicality_filters: CanonicalityFilters
    data_readiness: DataReadiness
    candidate_families_first_wave: tuple[str, ...]
    families_explicitly_not_first_wave: tuple[str, ...]
    prohibited_claims: tuple[str, ...]


@dataclass(frozen=True)
class RecalibrationScaffoldAssessment:
    workflow_status: RecalibrationWorkflowStatus
    blocked_by: tuple[str, ...]
    prerequisites_satisfied: bool
    real_data_required: tuple[str, ...]
    already_operational: tuple[str, ...]
    candidate_families_first_wave: tuple[str, ...]
    families_explicitly_not_first_wave: tuple[str, ...]
    prohibited_claims: tuple[str, ...]
    recalibration_report_placeholder: dict[str, Any]


def _load_yaml_or_json(path: str | Path) -> dict[str, Any]:
    source = Path(path)
    text = source.read_text(encoding="utf-8")
    try:
        payload = loads(text)
    except JSONDecodeError:
        try:
            import yaml
        except ImportError as exc:
            raise ValueError("recalibration YAML requires PyYAML when not JSON-compatible") from exc
        payload = yaml.safe_load(text)
    if not isinstance(payload, dict):
        raise TypeError("recalibration scaffold must deserialize to an object")
    return payload


def load_recalibration_scaffold_payload(
    path: str | Path = DEFAULT_RECALIBRATION_TEMPLATE_PATH,
) -> dict[str, Any]:
    return _load_yaml_or_json(path)


def _site_artifacts_from_payload(payload: dict[str, Any]) -> SiteArtifactClosure:
    return SiteArtifactClosure(
        site_device_qualification_closed=bool(payload["site_device_qualification_closed"]),
        device_harmonization_policy_closed=bool(payload["device_harmonization_policy_closed"]),
        pilot_site_starter_packet_closed=bool(payload["pilot_site_starter_packet_closed"]),
        local_device_inventory_resolved=bool(payload["local_device_inventory_resolved"]),
        no_numeric_cross_device_correction_required=bool(payload["no_numeric_cross_device_correction_required"]),
    )


def _canonicality_filters_from_payload(payload: dict[str, Any]) -> CanonicalityFilters:
    return CanonicalityFilters(
        require_axial_length=bool(payload["require_axial_length"]),
        require_provenance_closed=bool(payload["require_provenance_closed"]),
        exclude_mixed_device_unharmonized=bool(payload["exclude_mixed_device_unharmonized"]),
        exclude_washout_incomplete=bool(payload["exclude_washout_incomplete"]),
        exclude_ortho_k_optical_contamination=bool(payload["exclude_ortho_k_optical_contamination"]),
        require_complete_cycloplegia_for_ser=bool(payload["require_complete_cycloplegia_for_ser"]),
        same_device_same_software_preferred=bool(payload["same_device_same_software_preferred"]),
        minimum_interpretable_visits_per_subject=int(payload["minimum_interpretable_visits_per_subject"]),
        preferred_interpretable_visits_per_subject=int(payload["preferred_interpretable_visits_per_subject"]),
    )


def _data_readiness_from_payload(payload: dict[str, Any]) -> DataReadiness:
    return DataReadiness(
        real_deidentified_dataset_attached=bool(payload["real_deidentified_dataset_attached"]),
        dataset_manifest_path=None if payload.get("dataset_manifest_path") is None else str(payload["dataset_manifest_path"]),
        declared_subject_count=int(payload["declared_subject_count"]),
        declared_canonical_subject_count=int(payload["declared_canonical_subject_count"]),
        minimum_interpretable_visits_observed=int(payload["minimum_interpretable_visits_observed"]),
        notes=str(payload["notes"]),
    )


def load_recalibration_scaffold(
    path: str | Path = DEFAULT_RECALIBRATION_TEMPLATE_PATH,
) -> RecalibrationScaffoldConfig:
    payload = load_recalibration_scaffold_payload(path)
    return RecalibrationScaffoldConfig(
        scaffold_version=str(payload["scaffold_version"]),
        frozen_population_version=str(payload["frozen_population_version"]),
        frozen_population_path=str(payload["frozen_population_path"]),
        frozen_population_lineage_path=str(payload["frozen_population_lineage_path"]),
        required_context_of_use=str(payload["required_context_of_use"]),
        intent=str(payload["intent"]),
        site_artifacts=_site_artifacts_from_payload(dict(payload["site_artifacts"])),
        canonicality_filters=_canonicality_filters_from_payload(dict(payload["canonicality_filters"])),
        data_readiness=_data_readiness_from_payload(dict(payload["data_readiness"])),
        candidate_families_first_wave=tuple(str(item) for item in payload["candidate_families_first_wave"]),
        families_explicitly_not_first_wave=tuple(
            str(item) for item in payload["families_explicitly_not_first_wave"]
        ),
        prohibited_claims=tuple(str(item) for item in payload["prohibited_claims"]),
    )


def _artifact_blockers(config: RecalibrationScaffoldConfig) -> list[str]:
    blockers: list[str] = []
    if not Path(_REPO_ROOT / config.frozen_population_path).exists():
        blockers.append("frozen_population_manifest_missing")
    if not Path(_REPO_ROOT / config.frozen_population_lineage_path).exists():
        blockers.append("frozen_population_lineage_missing")
    if not config.site_artifacts.site_device_qualification_closed:
        blockers.append("site_device_qualification_not_closed")
    if not config.site_artifacts.device_harmonization_policy_closed:
        blockers.append("device_harmonization_policy_not_closed")
    if not config.site_artifacts.pilot_site_starter_packet_closed:
        blockers.append("pilot_site_starter_packet_not_closed")
    if not config.site_artifacts.local_device_inventory_resolved:
        blockers.append("local_device_inventory_not_resolved")
    if not config.site_artifacts.no_numeric_cross_device_correction_required:
        blockers.append("cross_device_numeric_correction_dependency_present")
    if context_of_use_status(config.required_context_of_use) == "blocked":
        blockers.append("required_context_of_use_blocked")
    return blockers


def build_recalibration_report_placeholder(
    config: RecalibrationScaffoldConfig,
    *,
    workflow_status: RecalibrationWorkflowStatus,
    blocked_by: tuple[str, ...],
) -> dict[str, Any]:
    layer = frozen_population_layer_v1()
    lineage = load_frozen_population_lineage()
    return {
        "contract_version": "recalibration-report-placeholder-v1",
        "workflow_status": workflow_status,
        "intent": config.intent,
        "frozen_population_version": config.frozen_population_version,
        "frozen_population_layer_runtime_version": layer.version,
        "required_context_of_use": config.required_context_of_use,
        "current_context_of_use_status": context_of_use_status(config.required_context_of_use),
        "lineage_contract_version": lineage.contract_version,
        "blocked_by": list(blocked_by),
        "candidate_families_first_wave": list(config.candidate_families_first_wave),
        "families_explicitly_not_first_wave": list(config.families_explicitly_not_first_wave),
        "prohibited_claims": list(config.prohibited_claims),
        "notes": [
            "This is a planning placeholder only; no population prior was recalibrated.",
            "Synthetic data cannot be treated as external validation or local recalibration evidence.",
            "A real deidentified canonical cohort is still required before any recalibration step can proceed.",
        ],
    }


def evaluate_recalibration_scaffold(
    config: RecalibrationScaffoldConfig,
) -> RecalibrationScaffoldAssessment:
    blocked_by = _artifact_blockers(config)
    prerequisites_satisfied = not blocked_by
    readiness = config.data_readiness
    minimum_visits = config.canonicality_filters.minimum_interpretable_visits_per_subject

    if not readiness.real_deidentified_dataset_attached:
        workflow_status: RecalibrationWorkflowStatus = "dry_run_only"
    elif (
        readiness.declared_subject_count <= 0
        or readiness.declared_canonical_subject_count <= 0
        or readiness.minimum_interpretable_visits_observed < minimum_visits
    ):
        workflow_status = "not_enough_data"
    elif prerequisites_satisfied:
        workflow_status = "ready_for_recalibration"
    else:
        workflow_status = "dry_run_only"

    real_data_required = (
        "real_deidentified_longitudinal_cohort",
        "canonical_subject_level_qc_summary",
        "per_subject_interpretable_visit_coverage",
        "site_locked_device_and_harmonization_artifacts",
    )
    already_operational = (
        "frozen_population_layer_loadable",
        "frozen_population_lineage_loadable",
        "yaml_template_loadable",
        "readiness_state_evaluation",
        "recalibration_report_placeholder",
    )
    placeholder = build_recalibration_report_placeholder(
        config,
        workflow_status=workflow_status,
        blocked_by=tuple(blocked_by),
    )
    return RecalibrationScaffoldAssessment(
        workflow_status=workflow_status,
        blocked_by=tuple(blocked_by),
        prerequisites_satisfied=prerequisites_satisfied,
        real_data_required=real_data_required,
        already_operational=already_operational,
        candidate_families_first_wave=config.candidate_families_first_wave,
        families_explicitly_not_first_wave=config.families_explicitly_not_first_wave,
        prohibited_claims=config.prohibited_claims,
        recalibration_report_placeholder=placeholder,
    )
