from __future__ import annotations

from dataclasses import dataclass

from myopia_twin.experiments._paper2_benchmark import (
    BenchmarkCaseSpec,
    SyntheticDataset,
    VISIT_COUNTS,
    benchmark_patients,
    evaluate_case,
    summarize_by,
)


@dataclass(frozen=True)
class VisitAblationOutputs:
    case_rows: tuple[dict[str, object], ...]
    summary_rows: tuple[dict[str, object], ...]


def run_visit_ablation_benchmark(
    dataset: SyntheticDataset,
    *,
    max_patients_per_regime: int | None = None,
) -> VisitAblationOutputs:
    rows: list[dict[str, object]] = []
    for patient in benchmark_patients(dataset, max_patients_per_regime=max_patients_per_regime):
        for visit_count in VISIT_COUNTS:
            if visit_count > len(patient.visit_schedule):
                continue
            case = BenchmarkCaseSpec(
                slice_name="visit_ablation",
                case_id=f"visit-ablation-{patient.patient_id}-od-v{visit_count}",
                patient_id=patient.patient_id,
                eye="OD",
                visit_count=visit_count,
                adherence_mode=("known" if patient.regime == "D" else "not_recorded"),
            )
            rows.append(evaluate_case(dataset, case))

    width_by_patient: dict[str, float] = {}
    for row in rows:
        if int(row["visit_count"]) != 1:
            continue
        width = row.get("feasible_set_width_total")
        if width is not None:
            width_by_patient[str(row["patient_id"])] = float(width)

    enriched: list[dict[str, object]] = []
    for row in rows:
        base_width = width_by_patient.get(str(row["patient_id"]))
        width = row.get("feasible_set_width_total")
        contraction = None
        if base_width is not None and width is not None and base_width > 0.0:
            contraction = round(max(0.0, 1.0 - float(width) / base_width), 6)
        enriched.append(
            {
                **row,
                "feasible_set_contraction": contraction,
            }
        )

    summary = summarize_by(
        enriched,
        group_keys=("truth_regime", "visit_count"),
    )
    for row in summary:
        matching = [
            item["feasible_set_contraction"]
            for item in enriched
            if item["truth_regime"] == row["truth_regime"] and item["visit_count"] == row["visit_count"]
        ]
        contraction_values = [float(item) for item in matching if item is not None]
        row["mean_feasible_set_contraction"] = (
            None
            if not contraction_values
            else round(sum(contraction_values) / len(contraction_values), 6)
        )
    return VisitAblationOutputs(
        case_rows=tuple(enriched),
        summary_rows=tuple(summary),
    )
