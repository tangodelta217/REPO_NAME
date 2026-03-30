from __future__ import annotations

from dataclasses import dataclass

from myopia_twin.experiments._paper2_benchmark import (
    ADHERENCE_MODES,
    BenchmarkCaseSpec,
    DEVICE_MODES,
    CYCLOPLEGIA_MODES,
    SyntheticDataset,
    benchmark_patients,
    evaluate_case,
    summarize_by,
)


@dataclass(frozen=True)
class ProvenanceDegradationOutputs:
    case_rows: tuple[dict[str, object], ...]
    summary_rows: tuple[dict[str, object], ...]


def run_provenance_degradation_benchmark(
    dataset: SyntheticDataset,
    *,
    max_patients_per_regime: int | None = None,
) -> ProvenanceDegradationOutputs:
    rows: list[dict[str, object]] = []
    for patient in benchmark_patients(
        dataset,
        regimes=("C", "D"),
        max_patients_per_regime=max_patients_per_regime,
    ):
        truth_is_orthok = patient.scenario_name in {"ortho_k_recent_washout", "stable_ortho_k"}
        orthok_modes = ("truthful",) if truth_is_orthok else ("truthful", "contaminated")
        adherence_modes = ADHERENCE_MODES if patient.regime == "D" else ("not_recorded",)
        for device_mode in DEVICE_MODES:
            for cycloplegia_mode in CYCLOPLEGIA_MODES:
                for orthok_mode in orthok_modes:
                    for adherence_mode in adherence_modes:
                        case = BenchmarkCaseSpec(
                            slice_name="provenance_degradation",
                            case_id=(
                                f"prov-{patient.patient_id}-od-{device_mode}-{cycloplegia_mode}"
                                f"-{orthok_mode}-{adherence_mode}"
                            ),
                            patient_id=patient.patient_id,
                            eye="OD",
                            visit_count=min(4, len(patient.visit_schedule)),
                            device_mode=device_mode,
                            cycloplegia_mode=cycloplegia_mode,
                            ortho_k_mode=orthok_mode,
                            adherence_mode=adherence_mode,
                        )
                        rows.append(evaluate_case(dataset, case))

    for row in rows:
        row["ortho_k_semantics"] = (
            "contaminated"
            if bool(row["ortho_k_truth_contaminated"]) or row["ortho_k_mode"] == "contaminated"
            else "clean"
        )
    summary = summarize_by(
        rows,
        group_keys=("device_family", "cycloplegia_mode", "ortho_k_semantics", "adherence_mode"),
    )
    return ProvenanceDegradationOutputs(
        case_rows=tuple(rows),
        summary_rows=tuple(summary),
    )
