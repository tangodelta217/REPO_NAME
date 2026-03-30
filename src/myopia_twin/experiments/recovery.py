from __future__ import annotations

from dataclasses import dataclass

from myopia_twin.experiments._paper2_benchmark import (
    BenchmarkCaseSpec,
    SyntheticDataset,
    benchmark_patients,
    evaluate_case,
    summarize_by,
)


@dataclass(frozen=True)
class RecoveryBenchmarkOutputs:
    case_rows: tuple[dict[str, object], ...]
    summary_rows: tuple[dict[str, object], ...]


def run_recovery_benchmark(
    dataset: SyntheticDataset,
    *,
    max_patients_per_regime: int | None = None,
) -> RecoveryBenchmarkOutputs:
    rows: list[dict[str, object]] = []
    for patient in benchmark_patients(dataset, max_patients_per_regime=max_patients_per_regime):
        case = BenchmarkCaseSpec(
            slice_name="recovery",
            case_id=f"recovery-{patient.patient_id}-od-v4",
            patient_id=patient.patient_id,
            eye="OD",
            visit_count=min(4, len(patient.visit_schedule)),
            adherence_mode=("known" if patient.regime == "D" else "not_recorded"),
        )
        rows.append(evaluate_case(dataset, case))
    summary = summarize_by(
        rows,
        group_keys=("truth_regime", "truth_treatment_pattern"),
    )
    return RecoveryBenchmarkOutputs(
        case_rows=tuple(rows),
        summary_rows=tuple(summary),
    )
