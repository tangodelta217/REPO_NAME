from __future__ import annotations

import csv
from dataclasses import dataclass
from datetime import date, timedelta
import json
from pathlib import Path
from random import Random
from typing import Any

from myopia_twin.model.minimal import (
    ChildParams,
    ControlVector,
    MinimalState,
    PopulationParams,
    canonical_step,
    emmetropic_axial_length,
    initialize_state,
    non_axial_reference_D,
    observe_spherical_equivalent,
)
from myopia_twin.model.symbols import horizon_month_start_ages, resolve_keratometry_D
from myopia_twin.paper2.replay_design import ReplayDesignOutputs
from myopia_twin.synthetic.cohort import population_with_beta_c_library, treatment_to_control_vector


def _write_json(path: Path, payload: dict[str, object]) -> None:
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")


def _write_csv(path: Path, rows: list[dict[str, object]], fieldnames: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def _load_json(path: str | Path) -> dict[str, Any]:
    return json.loads(Path(path).read_text(encoding="utf-8"))


@dataclass(frozen=True)
class SyntheticReplayOutputs:
    synthetic_truth_manifest: dict[str, object]
    synthetic_patient_index_rows: tuple[dict[str, object], ...]
    synthetic_generation_log_rows: tuple[dict[str, object], ...]

    def write_output_dir(self, output_dir: str | Path) -> None:
        root = Path(output_dir)
        root.mkdir(parents=True, exist_ok=True)
        _write_json(root / "synthetic_truth_manifest.json", self.synthetic_truth_manifest)
        _write_csv(root / "synthetic_patient_index.csv", list(self.synthetic_patient_index_rows), synthetic_patient_index_fieldnames())
        _write_csv(root / "synthetic_generation_log.csv", list(self.synthetic_generation_log_rows), synthetic_generation_log_fieldnames())


def synthetic_patient_index_fieldnames() -> list[str]:
    return [
        "synthetic_patient_id",
        "patient_longitudinal_json",
        "truth_json",
        "template_id",
        "source_patient_id",
        "source_eye",
        "site_id",
        "site_cluster_id",
        "freeze_scope",
        "regime",
        "horizon_months",
        "analysis_track",
        "device_stratum",
        "cycloplegia_stratum",
        "ortho_k_stratum",
        "fit_template_eligible",
        "template_block_reason",
        "replicate_index",
        "truth_mu0_mm_per_month",
        "truth_q_eff_per_month",
        "truth_response_gain_mm_per_month",
    ]


def synthetic_generation_log_fieldnames() -> list[str]:
    return [
        "synthetic_patient_id",
        "template_id",
        "replicate_index",
        "generation_status",
        "fit_template_eligible",
        "template_block_reason",
        "regime",
        "horizon_months",
        "analysis_track",
        "device_stratum",
        "cycloplegia_stratum",
        "ortho_k_stratum",
        "treatment_provenance_pattern",
        "blocked_visit_pattern",
        "visit_month_offsets",
        "reason_codes",
    ]


def _sample_child_params(rng: Random, *, age0_years: float, box) -> ChildParams:
    return ChildParams(
        mu0_mm_per_month=rng.uniform(box.mu0_min_mm_per_month, box.mu0_max_mm_per_month),
        q_eff_per_month=rng.uniform(box.q_eff_min_per_month, box.q_eff_max_per_month),
        response_gain_mm_per_month=rng.uniform(
            box.response_gain_min_mm_per_month,
            box.response_gain_max_mm_per_month,
        ),
        age0_years=age0_years,
    )


def _initial_state(
    *,
    rng: Random,
    age_years: float,
    keratometry_D: float,
    child: ChildParams,
    population: PopulationParams,
    control: ControlVector,
) -> MinimalState:
    l_em = emmetropic_axial_length(age_years, population.reference)
    axial_length_mm = l_em + rng.uniform(0.10, 1.10)
    refractive_reference = non_axial_reference_D(age_years, keratometry_D, population)
    refractive_offset_D = refractive_reference + rng.uniform(-0.50, 0.50)
    inhibition_mm_per_month = (
        child.q_eff_per_month * (axial_length_mm - l_em)
        + child.response_gain_mm_per_month * sum(
            left * right for left, right in zip(population.beta_C_signature, control.as_tuple())
        )
    )
    return MinimalState(
        axial_length_mm=axial_length_mm,
        inhibition_mm_per_month=inhibition_mm_per_month,
        refractive_offset_D=refractive_offset_D,
    )


def _synthetic_dob(first_visit_date: date, baseline_age_years: float) -> str:
    days = int(round(baseline_age_years * 365.2425))
    return (first_visit_date - timedelta(days=days)).isoformat()


def _adherence_effective(raw_treatment: dict[str, Any] | None) -> float:
    if not raw_treatment or raw_treatment.get("class") in (None, "observation", "unknown"):
        return 1.0
    band = raw_treatment.get("adherence_band")
    if band == "low":
        return 0.33
    if band == "medium":
        return 0.66
    return 1.0


def _rollout_template(
    *,
    source_payload: dict[str, Any],
    source_eye: str,
    source_visit_indices: tuple[int, ...],
    visit_month_offsets: tuple[int, ...],
    child: ChildParams,
    population: PopulationParams,
    rng: Random,
) -> list[dict[str, Any]]:
    source_visits = [source_payload["visits"][index] for index in source_visit_indices]
    first_visit = source_visits[0]
    first_eye = next(item for item in first_visit["eyes"] if item["eye"] == source_eye)
    baseline_date = date.fromisoformat(first_visit["visit_date"])
    baseline_age_years = child.age0_years
    baseline_keratometry = resolve_keratometry_D(
        observed_keratometry_D=first_eye.get("keratometry_D"),
        reference_keratometry_D=population.reference.keratometry_reference_D,
    )
    baseline_control = treatment_to_control_vector(
        first_visit.get("treatment", {}).get("class", "observation") if first_visit.get("treatment") else "observation",
        _adherence_effective(first_visit.get("treatment")),
    )
    state = _initial_state(
        rng=rng,
        age_years=baseline_age_years,
        keratometry_D=baseline_keratometry,
        child=child,
        population=population,
        control=baseline_control,
    )
    output_visits: list[dict[str, Any]] = []
    current_month = visit_month_offsets[0]
    current_age_years = baseline_age_years

    for position, source_visit in enumerate(source_visits):
        eye_measurement = next(item for item in source_visit["eyes"] if item["eye"] == source_eye)
        visit_payload = {
            key: json.loads(json.dumps(value))
            for key, value in source_visit.items()
            if key != "eyes"
        }
        visit_payload["eyes"] = [
            {
                "eye": source_eye,
                "axial_length_mm": None if eye_measurement.get("axial_length_mm") is None else round(state.axial_length_mm, 6),
                "spherical_equivalent_cycloplegic_D": round(observe_spherical_equivalent(state, population), 6),
                "cycloplegia_flag": eye_measurement.get("cycloplegia_flag"),
                "keratometry_D": None
                if eye_measurement.get("keratometry_D") is None
                else round(
                    resolve_keratometry_D(
                        observed_keratometry_D=eye_measurement.get("keratometry_D"),
                        reference_keratometry_D=population.reference.keratometry_reference_D,
                    ),
                    6,
                ),
            }
        ]
        output_visits.append(visit_payload)
        if position == len(source_visits) - 1:
            break
        next_month = visit_month_offsets[position + 1]
        months_delta = max(0, next_month - current_month)
        treatment = source_visit.get("treatment")
        treatment_class = "observation" if not treatment else treatment.get("class", "observation")
        control = treatment_to_control_vector(treatment_class, _adherence_effective(treatment))
        keratometry = resolve_keratometry_D(
            observed_keratometry_D=eye_measurement.get("keratometry_D"),
            reference_keratometry_D=population.reference.keratometry_reference_D,
        )
        for step_age_years in horizon_month_start_ages(current_age_years, months_delta):
            state = canonical_step(
                state=state,
                control=control,
                age_years=step_age_years,
                keratometry_D=keratometry,
                child=child,
                population=population,
            )
        current_age_years += months_delta / 12.0
        current_month = next_month
    return output_visits


def generate_synthetic_replay(
    *,
    replay_design: ReplayDesignOutputs,
    output_dir: str | Path,
    replicates: int,
    seed: int,
    beta_c_library_key: str = "class_agnostic_default",
) -> SyntheticReplayOutputs:
    if replicates < 1:
        raise ValueError("replicates must be positive")
    root = Path(output_dir)
    root.mkdir(parents=True, exist_ok=True)
    patients_dir = root / "synthetic_patients"
    truth_dir = root / "synthetic_truth"
    patients_dir.mkdir(parents=True, exist_ok=True)
    truth_dir.mkdir(parents=True, exist_ok=True)

    rng = Random(seed)
    layer, population = population_with_beta_c_library(beta_c_library_key)
    patient_index_rows: list[dict[str, object]] = []
    generation_log_rows: list[dict[str, object]] = []

    for template in replay_design.templates:
        source_payload = _load_json(template.source_patient_path)
        first_source_visit = source_payload["visits"][template.source_visit_indices[0]]
        baseline_date = date.fromisoformat(first_source_visit["visit_date"])
        baseline_age_years = max(6.0, min(15.0, 0.0 + template.visit_month_offsets[0] / 12.0))
        # Preserve source baseline age from synthetic DOB-free template using visit_date and original DOB when available.
        if source_payload.get("date_of_birth"):
            dob = date.fromisoformat(str(source_payload["date_of_birth"]))
            baseline_age_years = (baseline_date - dob).days / 365.2425
        for replicate_index in range(1, replicates + 1):
            child = _sample_child_params(rng, age0_years=baseline_age_years, box=layer.child_parameter_box)
            synthetic_patient_id = (
                f"synthetic-{template.source_patient_id}-{template.source_eye}-{template.horizon_months}m-r{replicate_index:03d}"
                .replace(":", "-")
            )
            synthetic_visits = _rollout_template(
                source_payload=source_payload,
                source_eye=template.source_eye,
                source_visit_indices=template.source_visit_indices,
                visit_month_offsets=template.visit_month_offsets,
                child=child,
                population=population,
                rng=rng,
            )
            synthetic_payload = {
                "patient_id": synthetic_patient_id,
                "date_of_birth": _synthetic_dob(baseline_date, baseline_age_years),
                "sex": source_payload.get("sex", "unknown"),
                "ethnicity_bucket": source_payload.get("ethnicity_bucket"),
                "parental_myopia_count": source_payload.get("parental_myopia_count", 0),
                "visits": synthetic_visits,
            }
            patient_json_path = patients_dir / f"{synthetic_patient_id}.json"
            truth_json_path = truth_dir / f"{synthetic_patient_id}.json"
            patient_json_path.write_text(json.dumps(synthetic_payload, indent=2) + "\n", encoding="utf-8")
            truth_json_path.write_text(
                json.dumps(
                    {
                        "contract_version": "paper2-synthetic-truth-v1",
                        "synthetic_patient_id": synthetic_patient_id,
                        "source_template_id": template.template_id,
                        "truth_child_params": {
                            "mu0_mm_per_month": round(child.mu0_mm_per_month, 6),
                            "q_eff_per_month": round(child.q_eff_per_month, 6),
                            "response_gain_mm_per_month": round(child.response_gain_mm_per_month, 6),
                            "age0_years": round(child.age0_years, 6),
                        },
                        "warning": "real_fitted_parameters_are_not_used_as_truth",
                    },
                    indent=2,
                )
                + "\n",
                encoding="utf-8",
            )
            patient_index_rows.append(
                {
                    "synthetic_patient_id": synthetic_patient_id,
                    "patient_longitudinal_json": str(patient_json_path.resolve()),
                    "truth_json": str(truth_json_path.resolve()),
                    "template_id": template.template_id,
                    "source_patient_id": template.source_patient_id,
                    "source_eye": template.source_eye,
                    "site_id": template.site_id or "",
                    "site_cluster_id": template.site_cluster_id,
                    "freeze_scope": template.freeze_scope,
                    "regime": template.regime,
                    "horizon_months": template.horizon_months,
                    "analysis_track": template.analysis_track,
                    "device_stratum": template.device_stratum,
                    "cycloplegia_stratum": template.cycloplegia_stratum,
                    "ortho_k_stratum": template.ortho_k_stratum,
                    "fit_template_eligible": template.fit_template_eligible,
                    "template_block_reason": template.template_block_reason or "",
                    "replicate_index": replicate_index,
                    "truth_mu0_mm_per_month": round(child.mu0_mm_per_month, 6),
                    "truth_q_eff_per_month": round(child.q_eff_per_month, 6),
                    "truth_response_gain_mm_per_month": round(child.response_gain_mm_per_month, 6),
                }
            )
            generation_log_rows.append(
                {
                    "synthetic_patient_id": synthetic_patient_id,
                    "template_id": template.template_id,
                    "replicate_index": replicate_index,
                    "generation_status": "generated",
                    "fit_template_eligible": template.fit_template_eligible,
                    "template_block_reason": template.template_block_reason or "",
                    "regime": template.regime,
                    "horizon_months": template.horizon_months,
                    "analysis_track": template.analysis_track,
                    "device_stratum": template.device_stratum,
                    "cycloplegia_stratum": template.cycloplegia_stratum,
                    "ortho_k_stratum": template.ortho_k_stratum,
                    "treatment_provenance_pattern": template.treatment_provenance_pattern,
                    "blocked_visit_pattern": template.blocked_visit_pattern,
                    "visit_month_offsets": ";".join(str(item) for item in template.visit_month_offsets),
                    "reason_codes": ";".join(template.reason_codes),
                }
            )

    patient_index_rows = sorted(
        patient_index_rows,
        key=lambda item: (
            str(item["analysis_track"]),
            str(item["regime"]),
            int(item["horizon_months"]),
            str(item["device_stratum"]),
            str(item["synthetic_patient_id"]),
        ),
    )
    generation_log_rows = sorted(
        generation_log_rows,
        key=lambda item: (
            str(item["analysis_track"]),
            str(item["regime"]),
            int(item["horizon_months"]),
            str(item["device_stratum"]),
            str(item["synthetic_patient_id"]),
        ),
    )
    truth_manifest = {
        "contract_version": "paper2-synthetic-truth-manifest-v1",
        "cohort_freeze_identifier": replay_design.cohort_freeze_identifier,
        "replay_design_identifier": replay_design.design_identifier,
        "beta_c_library_key": beta_c_library_key,
        "seed": seed,
        "replicates": replicates,
        "counts": {
            "synthetic_patient_count": len(patient_index_rows),
            "generation_log_rows": len(generation_log_rows),
            "fit_template_eligible_patient_count": sum(1 for row in patient_index_rows if row["fit_template_eligible"]),
        },
        "truth_generation_assumptions": {
            "truth_latent_parameters_sampled_from_frozen_child_parameter_box": True,
            "real_fits_never_used_as_truth": True,
            "device_and_observational_metadata_patterns_copied_from_templates": True,
            "no_measurement_noise_added_in_this_pipeline": True,
            "treatment_path_preserved_from_template": True,
        },
        "output_files": {
            "synthetic_patient_index_csv": "synthetic_patient_index.csv",
            "synthetic_generation_log_csv": "synthetic_generation_log.csv",
        },
        "warning": "research_use_only_synthetic_truth_for_parameter_recovery_not_a_threshold_approval",
    }
    return SyntheticReplayOutputs(
        synthetic_truth_manifest=truth_manifest,
        synthetic_patient_index_rows=tuple(patient_index_rows),
        synthetic_generation_log_rows=tuple(generation_log_rows),
    )
