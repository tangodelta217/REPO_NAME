from __future__ import annotations

from dataclasses import dataclass

from myopia_twin.experiments._paper2_benchmark import (
    ADHERENCE_MODES,
    BenchmarkCaseSpec,
    SyntheticDataset,
    benchmark_patients,
    evaluate_case,
    summarize_by,
)


@dataclass(frozen=True)
class RankingStabilityBenchmarkOutputs:
    case_rows: tuple[dict[str, object], ...]
    summary_rows: tuple[dict[str, object], ...]


def run_ranking_stability_benchmark(
    dataset: SyntheticDataset,
    *,
    max_patients_per_regime: int | None = None,
) -> RankingStabilityBenchmarkOutputs:
    rows: list[dict[str, object]] = []
    for patient in benchmark_patients(
        dataset,
        regimes=("C", "D"),
        max_patients_per_regime=max_patients_per_regime,
    ):
        adherence_modes = ADHERENCE_MODES if patient.regime == "D" else ("not_recorded",)
        for adherence_mode in adherence_modes:
            case = BenchmarkCaseSpec(
                slice_name="ranking_stability",
                case_id=f"ranking-{patient.patient_id}-od-{adherence_mode}",
                patient_id=patient.patient_id,
                eye="OD",
                visit_count=min(4, len(patient.visit_schedule)),
                adherence_mode=adherence_mode,
            )
            rows.append(evaluate_case(dataset, case))
    summary = summarize_by(
        rows,
        group_keys=("truth_treatment_pattern", "adherence_mode", "robust_status"),
    )
    return RankingStabilityBenchmarkOutputs(
        case_rows=tuple(rows),
        summary_rows=tuple(summary),
    )
