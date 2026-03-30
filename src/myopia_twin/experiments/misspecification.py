from __future__ import annotations

from dataclasses import dataclass

from myopia_twin.experiments._paper2_benchmark import (
    BenchmarkCaseSpec,
    SyntheticDataset,
    evaluate_case,
    summarize_by,
)


@dataclass(frozen=True)
class MisspecificationOutputs:
    case_rows: tuple[dict[str, object], ...]
    summary_rows: tuple[dict[str, object], ...]


def _patient_by_scenario(dataset: SyntheticDataset, scenario_name: str):
    for patient in dataset.patients:
        if patient.scenario_name == scenario_name:
            return patient
    raise KeyError(f"missing synthetic patient for scenario {scenario_name}")


def run_misspecification_benchmark(dataset: SyntheticDataset) -> MisspecificationOutputs:
    recent_washout = _patient_by_scenario(dataset, "ortho_k_recent_washout")
    stabilized_post = _patient_by_scenario(dataset, "stabilized_post_ortho_k")
    cessation = _patient_by_scenario(dataset, "cessation_stress_test")

    cases = (
        BenchmarkCaseSpec(
            slice_name="misspecification",
            case_id=f"misspec-{recent_washout.patient_id}-od-truthful-washout",
            patient_id=recent_washout.patient_id,
            eye="OD",
            visit_count=min(4, len(recent_washout.visit_schedule)),
            adherence_mode="not_recorded",
        ),
        BenchmarkCaseSpec(
            slice_name="misspecification",
            case_id=f"misspec-{recent_washout.patient_id}-od-misspecified-native",
            patient_id=recent_washout.patient_id,
            eye="OD",
            visit_count=min(4, len(recent_washout.visit_schedule)),
            ortho_k_mode="misspecified_native",
            adherence_mode="not_recorded",
        ),
        BenchmarkCaseSpec(
            slice_name="misspecification",
            case_id=f"misspec-{stabilized_post.patient_id}-od-truthful-stabilized",
            patient_id=stabilized_post.patient_id,
            eye="OD",
            visit_count=min(4, len(stabilized_post.visit_schedule)),
            adherence_mode="not_recorded",
        ),
        BenchmarkCaseSpec(
            slice_name="misspecification",
            case_id=f"misspec-{stabilized_post.patient_id}-od-overblocked-washout",
            patient_id=stabilized_post.patient_id,
            eye="OD",
            visit_count=min(4, len(stabilized_post.visit_schedule)),
            ortho_k_mode="contaminated",
            adherence_mode="not_recorded",
        ),
        BenchmarkCaseSpec(
            slice_name="misspecification",
            case_id=f"misspec-{cessation.patient_id}-od-truthful-cessation",
            patient_id=cessation.patient_id,
            eye="OD",
            visit_count=min(4, len(cessation.visit_schedule)),
            adherence_mode="known",
        ),
        BenchmarkCaseSpec(
            slice_name="misspecification",
            case_id=f"misspec-{cessation.patient_id}-od-stable-mask",
            patient_id=cessation.patient_id,
            eye="OD",
            visit_count=min(4, len(cessation.visit_schedule)),
            adherence_mode="known",
            metadata_mode="stable_mask",
        ),
    )
    rows = [evaluate_case(dataset, case) for case in cases]
    for row in rows:
        if row["metadata_mode"] == "stable_mask":
            row["misspecification_family"] = "rebound_hidden_as_stable"
        elif row["ortho_k_mode"] == "misspecified_native":
            row["misspecification_family"] = "orthok_contamination_hidden_as_native"
        elif row["ortho_k_mode"] == "contaminated":
            row["misspecification_family"] = "stabilized_post_washout_overblocked"
        else:
            row["misspecification_family"] = "truthful_reference"
    summary = summarize_by(
        rows,
        group_keys=("misspecification_family",),
    )
    return MisspecificationOutputs(
        case_rows=tuple(rows),
        summary_rows=tuple(summary),
    )
