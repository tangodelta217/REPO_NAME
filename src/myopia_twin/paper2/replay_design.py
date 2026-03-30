from __future__ import annotations

import csv
from dataclasses import dataclass
import json
from pathlib import Path
from typing import Any

from myopia_twin.paper2.observed_treatment_replay import build_observed_treatment_replay_windows
from myopia_twin.paper2.treatment_provenance import derive_treatment_provenance, load_cohort_patient_contexts

_DEVICE_STRATA = ("same_device", "harmonized_device", "mixed_unharmonized")
_CYCLOPLEGIA_STRATA = ("cycloplegic_canonical", "noncanonical")
_ORTHO_K_STRATA = (
    "no_current_or_recent_ortho_k",
    "current_or_recent_ortho_k_with_complete_washout_and_no_contamination",
    "ortho_k_blocked_from_unlock",
)
_TRACKS = ("primary_D", "sensitivity_only")


def _write_json(path: Path, payload: dict[str, object]) -> None:
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")


def _write_csv(path: Path, rows: list[dict[str, object]], fieldnames: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


@dataclass(frozen=True)
class ReplayDesignTemplate:
    template_id: str
    source_patient_id: str
    source_eye: str
    source_patient_path: str
    site_id: str | None
    site_cluster_id: str
    freeze_scope: str
    regime: str
    horizon_months: int
    analysis_track: str
    device_stratum: str
    cycloplegia_stratum: str
    ortho_k_stratum: str
    fit_template_eligible: bool
    template_block_reason: str | None
    treatment_provenance_pattern: str
    switch_pattern: str
    adherence_pattern: str
    source_visit_indices: tuple[int, ...]
    visit_month_offsets: tuple[int, ...]
    visit_months_from_baseline: tuple[float, ...]
    visit_dates: tuple[str, ...]
    missing_axial_length_count: int
    missing_keratometry_count: int
    noncanonical_visit_count: int
    blocked_visit_pattern: str
    reason_codes: tuple[str, ...]

    def to_json_dict(self) -> dict[str, object]:
        return {
            "adherence_pattern": self.adherence_pattern,
            "analysis_track": self.analysis_track,
            "blocked_visit_pattern": self.blocked_visit_pattern,
            "cycloplegia_stratum": self.cycloplegia_stratum,
            "device_stratum": self.device_stratum,
            "fit_template_eligible": self.fit_template_eligible,
            "freeze_scope": self.freeze_scope,
            "horizon_months": self.horizon_months,
            "missing_axial_length_count": self.missing_axial_length_count,
            "missing_keratometry_count": self.missing_keratometry_count,
            "noncanonical_visit_count": self.noncanonical_visit_count,
            "ortho_k_stratum": self.ortho_k_stratum,
            "reason_codes": list(self.reason_codes),
            "regime": self.regime,
            "site_cluster_id": self.site_cluster_id,
            "site_id": self.site_id,
            "source_eye": self.source_eye,
            "source_patient_id": self.source_patient_id,
            "source_patient_path": self.source_patient_path,
            "source_visit_indices": list(self.source_visit_indices),
            "switch_pattern": self.switch_pattern,
            "template_block_reason": self.template_block_reason,
            "template_id": self.template_id,
            "treatment_provenance_pattern": self.treatment_provenance_pattern,
            "visit_dates": list(self.visit_dates),
            "visit_month_offsets": list(self.visit_month_offsets),
            "visit_months_from_baseline": list(self.visit_months_from_baseline),
        }


@dataclass(frozen=True)
class ReplayDesignOutputs:
    cohort_freeze_identifier: str
    design_identifier: str
    templates: tuple[ReplayDesignTemplate, ...]
    replay_design_cells: tuple[dict[str, object], ...]
    replay_design_manifest: dict[str, object]

    def write_output_dir(self, output_dir: str | Path) -> None:
        root = Path(output_dir)
        root.mkdir(parents=True, exist_ok=True)
        _write_json(root / "replay_design_manifest.json", self.replay_design_manifest)
        _write_csv(root / "replay_design_cells.csv", list(self.replay_design_cells), replay_design_cell_fieldnames())


def replay_design_cell_fieldnames() -> list[str]:
    return [
        "metric",
        "analysis_track",
        "regime",
        "horizon_months",
        "device_stratum",
        "cycloplegia_stratum",
        "ortho_k_stratum",
        "template_count",
        "fit_template_eligible_count",
        "blocked_template_count",
        "patient_count",
        "site_cluster_count",
        "empty_stratum",
    ]


def _load_json(path: str | Path) -> dict[str, Any]:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def _cohort_identifier(cohort_freeze_dir: str | Path) -> str:
    manifest = _load_json(Path(cohort_freeze_dir) / "cohort_freeze_manifest.json")
    return str(manifest.get("freeze_label") or manifest.get("freeze_scope") or Path(cohort_freeze_dir).name)


def _template_from_window(window, context) -> ReplayDesignTemplate:
    history = context.record.eye_history(window.eye)
    if window.evaluation_end_visit_index is None:
        selected_history = history
    else:
        selected_history = history[: int(window.evaluation_end_visit_index) + 1]
    source_visit_indices = tuple(item.visit_index for item in selected_history)
    visit_months = tuple(round(item.months_from_baseline, 6) for item in selected_history)
    visit_month_offsets = tuple(int(round(item.months_from_baseline)) for item in selected_history)
    template_eligible = (
        window.replay_eligibility_status == "replay_eligible"
        and window.device_stratum != "mixed_unharmonized"
    )
    treatment_pattern = f"switch={window.switch_pattern};adherence={window.adherence_pattern};strategy={window.observed_treatment_strategy}"
    blocked_visit_pattern = (
        "fit_template_eligible"
        if template_eligible
        else window.replay_eligibility_status
    )
    return ReplayDesignTemplate(
        template_id=f"{window.patient_id}:{window.eye}:{window.horizon_months}m",
        source_patient_id=window.patient_id,
        source_eye=window.eye,
        source_patient_path=str(context.patient_path.resolve()),
        site_id=context.site_id,
        site_cluster_id=context.site_cluster_id,
        freeze_scope=context.freeze_scope,
        regime=window.regime,
        horizon_months=window.horizon_months,
        analysis_track=window.analysis_track,
        device_stratum=window.device_stratum,
        cycloplegia_stratum=window.cycloplegia_stratum,
        ortho_k_stratum=window.ortho_k_stratum,
        fit_template_eligible=template_eligible,
        template_block_reason=(None if template_eligible else window.replay_eligibility_status),
        treatment_provenance_pattern=treatment_pattern,
        switch_pattern=window.switch_pattern,
        adherence_pattern=window.adherence_pattern,
        source_visit_indices=source_visit_indices,
        visit_month_offsets=visit_month_offsets,
        visit_months_from_baseline=visit_months,
        visit_dates=tuple(item.visit_date.isoformat() for item in selected_history),
        missing_axial_length_count=sum(1 for item in selected_history if item.axial_length_mm is None),
        missing_keratometry_count=sum(1 for item in selected_history if item.keratometry_D is None),
        noncanonical_visit_count=sum(
            1
            for item in selected_history
            if item.observational_metadata.refraction_context.refraction_class != "canonical"
            or item.observational_metadata.refraction_context.cycloplegia_status != "complete"
        ),
        blocked_visit_pattern=blocked_visit_pattern,
        reason_codes=tuple(sorted(set(window.reason_codes))),
    )


def _cell_rows(templates: tuple[ReplayDesignTemplate, ...]) -> tuple[dict[str, object], ...]:
    grouped: dict[tuple[str, str, int, str, str, str], list[ReplayDesignTemplate]] = {}
    for template in templates:
        grouped.setdefault(
            (
                template.analysis_track,
                template.regime,
                template.horizon_months,
                template.device_stratum,
                template.cycloplegia_stratum,
                template.ortho_k_stratum,
            ),
            [],
        ).append(template)

    rows: list[dict[str, object]] = []
    for track in _TRACKS:
        for regime in ("A", "B", "C", "D"):
            for horizon_months in (12, 24, 36):
                for device_stratum in _DEVICE_STRATA:
                    for cycloplegia_stratum in _CYCLOPLEGIA_STRATA:
                        for ortho_k_stratum in _ORTHO_K_STRATA:
                            items = grouped.get(
                                (
                                    track,
                                    regime,
                                    horizon_months,
                                    device_stratum,
                                    cycloplegia_stratum,
                                    ortho_k_stratum,
                                ),
                                [],
                            )
                            rows.append(
                                {
                                    "metric": "parameter_recovery_error",
                                    "analysis_track": track,
                                    "regime": regime,
                                    "horizon_months": horizon_months,
                                    "device_stratum": device_stratum,
                                    "cycloplegia_stratum": cycloplegia_stratum,
                                    "ortho_k_stratum": ortho_k_stratum,
                                    "template_count": len(items),
                                    "fit_template_eligible_count": sum(
                                        1 for item in items if item.fit_template_eligible
                                    ),
                                    "blocked_template_count": sum(
                                        1 for item in items if not item.fit_template_eligible
                                    ),
                                    "patient_count": len({item.source_patient_id for item in items}),
                                    "site_cluster_count": len({item.site_cluster_id for item in items}),
                                    "empty_stratum": len(items) == 0,
                                }
                            )
    return tuple(rows)


def build_replay_design(
    *,
    cohort_freeze_dir: str | Path,
) -> ReplayDesignOutputs:
    contexts = load_cohort_patient_contexts(cohort_freeze_dir)
    provenance_outputs = derive_treatment_provenance(cohort_freeze_dir)
    replay_windows = build_observed_treatment_replay_windows(provenance_outputs)
    context_lookup = {context.patient_id: context for context in contexts}
    templates = tuple(
        sorted(
            (
                _template_from_window(window, context_lookup[window.patient_id])
                for window in replay_windows.rows
                if window.regime in {"C", "D"}
            ),
            key=lambda item: (
                item.analysis_track,
                item.regime,
                item.horizon_months,
                item.device_stratum,
                item.source_patient_id,
                item.source_eye,
            ),
        )
    )
    cohort_identifier = _cohort_identifier(cohort_freeze_dir)
    design_identifier = f"{cohort_identifier}:replay-design-v1"
    cell_rows = _cell_rows(templates)
    manifest = {
        "contract_version": "paper2-replay-design-v1",
        "cohort_freeze_identifier": cohort_identifier,
        "design_identifier": design_identifier,
        "counts": {
            "template_count": len(templates),
            "fit_template_eligible_count": sum(1 for item in templates if item.fit_template_eligible),
            "blocked_template_count": sum(1 for item in templates if not item.fit_template_eligible),
            "replay_design_cell_count": len(cell_rows),
        },
        "invariants": {
            "mixed_unharmonized_not_fit_template_eligible": True,
            "empty_strata_not_collapsed": True,
            "real_fitted_parameters_never_truth": True,
            "same_device_and_harmonized_kept_separate": True,
            "primary_D_and_sensitivity_only_kept_separate": True,
        },
        "truth_generation_assumptions": {
            "baseline_age_years_and_visit_cadence_copied_from_template": True,
            "treatment_path_copied_from_template": True,
            "device_and_observational_metadata_patterns_copied_from_template": True,
            "frozen_population_layer_sampling_only": True,
            "real_fits_are_not_used_as_synthetic_truth": True,
        },
        "templates": [item.to_json_dict() for item in templates],
        "warning": "research_use_only_replay_design_for_parameter_recovery_not_a_threshold_approval",
    }
    return ReplayDesignOutputs(
        cohort_freeze_identifier=cohort_identifier,
        design_identifier=design_identifier,
        templates=templates,
        replay_design_cells=cell_rows,
        replay_design_manifest=manifest,
    )
