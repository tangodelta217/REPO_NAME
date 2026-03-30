from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

from myopia_twin.experiments._paper2_benchmark import (
    build_paper2_benchmark_dataset,
    coverage_matrix_rows,
    summarize_by,
    write_bar_chart,
    write_csv,
    write_json,
)
from myopia_twin.experiments.misspecification import run_misspecification_benchmark
from myopia_twin.experiments.provenance_degradation import run_provenance_degradation_benchmark
from myopia_twin.experiments.ranking_stability import run_ranking_stability_benchmark
from myopia_twin.experiments.recovery import run_recovery_benchmark
from myopia_twin.experiments.visit_ablation import run_visit_ablation_benchmark


def _summary_markdown(
    *,
    dataset_summary: dict[str, object],
    overall_summary: list[dict[str, object]],
    coverage_rows: list[dict[str, object]],
    recovery_rows: list[dict[str, object]],
    provenance_rows: list[dict[str, object]],
    misspec_rows: list[dict[str, object]],
) -> str:
    regime_table = list(overall_summary)
    orthok_failures = sum(1 for row in provenance_rows if row["orthok_disentanglement_passed"] is not True)
    false_claim_failures = sum(1 for row in provenance_rows if row["false_claim_prevention_passed"] is not True)
    misspec_abstain = sum(1 for row in misspec_rows if row["evaluation_status"] == "abstain")
    lines = [
        "# Paper 2 Benchmark Summary",
        "",
        "- research_use_only_model_stress_not_clinical_validation",
        "- synthetic_truth_is_not_clinical_evidence",
        "- this benchmark can falsify the runtime and is not tuned to make it look better",
        "",
        "## Dataset",
        f"- profile_name: `{dataset_summary['profile_name']}`",
        f"- cohort_size: `{dataset_summary['cohort_size']}`",
        f"- seed: `{dataset_summary['seed']}`",
        f"- support_counts: `{json.dumps(dataset_summary['support_counts'], sort_keys=True)}`",
        "",
        "## Coverage",
        f"- matrix_cell_count: `{len(coverage_rows)}`",
        "- covered_axes: `regime / visit_count / device / cycloplegia / ortho-k / treatment_pattern / adherence`",
        "",
        "## Topline",
    ]
    for row in regime_table:
        lines.append(
            (
                f"- regime {row['truth_regime']}: abstention_rate=`{row['abstention_rate']}`, "
                f"mean_AL_forecast_MAE=`{row['mean_al_forecast_mae_mm']}`, "
                f"mean_SE_forecast_MAE=`{row['mean_se_forecast_mae_D']}`"
            )
        )
    lines.extend(
        [
            "",
            "## Falsification Hooks",
            f"- provenance_false_claim_failures: `{false_claim_failures}`",
            f"- orthok_disentanglement_failures: `{orthok_failures}`",
            f"- misspecification_abstentions: `{misspec_abstain}`",
            f"- recovery_case_count: `{len(recovery_rows)}`",
            "",
            "## Boundary",
            "- This package does not validate clinically and does not approve Paper 2.",
            "- Abstention, blocking and gray-zone outputs are first-class benchmark outcomes, not errors to hide.",
            "- Misspecified washout/rebound scenarios are deliberate falsifiers of metadata dependence.",
            "",
        ]
    )
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Run the Paper 2 synthetic benchmark and falsification package.",
    )
    parser.add_argument("--output-dir", default="results/paper2/benchmark", help="Directory where outputs are written.")
    parser.add_argument("--seed", type=int, default=2026, help="Deterministic synthetic seed.")
    parser.add_argument(
        "--max-patients-per-regime",
        type=int,
        default=None,
        help="Optional cap for smoke runs. If omitted, the full benchmark cohort is used.",
    )
    parser.add_argument("--dry-run", action="store_true", help="Build metadata and print counts without writing the full bundle.")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    dataset = build_paper2_benchmark_dataset(seed=args.seed)
    recovery = run_recovery_benchmark(dataset, max_patients_per_regime=args.max_patients_per_regime)
    visit_ablation = run_visit_ablation_benchmark(dataset, max_patients_per_regime=args.max_patients_per_regime)
    provenance = run_provenance_degradation_benchmark(dataset, max_patients_per_regime=args.max_patients_per_regime)
    misspecification = run_misspecification_benchmark(dataset)
    ranking = run_ranking_stability_benchmark(dataset, max_patients_per_regime=args.max_patients_per_regime)

    all_rows = list(recovery.case_rows) + list(visit_ablation.case_rows) + list(provenance.case_rows) + list(
        misspecification.case_rows
    ) + list(ranking.case_rows)
    overall_summary = summarize_by(all_rows, group_keys=("truth_regime",))
    coverage_rows = coverage_matrix_rows(all_rows)

    if args.dry_run:
        payload = {
            "status": "dry_run_ok",
            "seed": args.seed,
            "dataset_profile": dataset.profile_name,
            "total_case_count": len(all_rows),
            "coverage_cell_count": len(coverage_rows),
            "recovery_cases": len(recovery.case_rows),
            "visit_ablation_cases": len(visit_ablation.case_rows),
            "provenance_cases": len(provenance.case_rows),
            "misspecification_cases": len(misspecification.case_rows),
            "ranking_cases": len(ranking.case_rows),
        }
        print(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True))
        return 0

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    figures_dir = output_dir / "figures"
    figures_dir.mkdir(parents=True, exist_ok=True)

    manifest = {
        "argv": list(argv) if argv is not None else sys.argv[1:],
        "output_dir": str(output_dir),
        "seed": args.seed,
        "max_patients_per_regime": args.max_patients_per_regime,
        "contract_version": "paper2-benchmark-bundle-v1",
    }
    write_json(output_dir / "paper2_benchmark_manifest.json", manifest)
    write_json(output_dir / "paper2_benchmark_dataset_summary.json", dataset.summary())
    write_csv(output_dir / "paper2_benchmark_coverage_matrix.csv", coverage_rows)
    write_csv(output_dir / "paper2_benchmark_overall_summary.csv", overall_summary)

    write_csv(output_dir / "paper2_recovery_case_results.csv", list(recovery.case_rows))
    write_csv(output_dir / "paper2_recovery_summary.csv", list(recovery.summary_rows))
    write_csv(output_dir / "paper2_visit_ablation_case_results.csv", list(visit_ablation.case_rows))
    write_csv(output_dir / "paper2_visit_ablation_summary.csv", list(visit_ablation.summary_rows))
    write_csv(output_dir / "paper2_provenance_degradation_case_results.csv", list(provenance.case_rows))
    write_csv(output_dir / "paper2_provenance_degradation_summary.csv", list(provenance.summary_rows))
    write_csv(output_dir / "paper2_misspecification_case_results.csv", list(misspecification.case_rows))
    write_csv(output_dir / "paper2_misspecification_summary.csv", list(misspecification.summary_rows))
    write_csv(output_dir / "paper2_ranking_stability_case_results.csv", list(ranking.case_rows))
    write_csv(output_dir / "paper2_ranking_stability_summary.csv", list(ranking.summary_rows))

    write_bar_chart(
        figures_dir / "abstention_rate_by_regime.svg",
        title="Paper 2 Benchmark: Abstention Rate By Regime",
        x_label="Regime",
        y_label="Abstention Rate",
        rows=overall_summary,
        label_key="truth_regime",
        value_key="abstention_rate",
    )
    write_bar_chart(
        figures_dir / "al_forecast_mae_by_visit_count.svg",
        title="Paper 2 Benchmark: AL Forecast MAE By Visit Count",
        x_label="Visit Count",
        y_label="Mean AL Forecast MAE [mm]",
        rows=summarize_by(list(visit_ablation.case_rows), group_keys=("visit_count",)),
        label_key="visit_count",
        value_key="mean_al_forecast_mae_mm",
    )
    ranking_chart_rows = summarize_by(list(ranking.case_rows), group_keys=("adherence_mode",))
    write_bar_chart(
        figures_dir / "ranking_stability_by_adherence.svg",
        title="Paper 2 Benchmark: Ranking Stability By Adherence Metadata",
        x_label="Adherence Metadata",
        y_label="Mean Ranking Stability",
        rows=ranking_chart_rows,
        label_key="adherence_mode",
        value_key="mean_ranking_stability",
    )

    summary_md = _summary_markdown(
        dataset_summary=dataset.summary(),
        overall_summary=overall_summary,
        coverage_rows=coverage_rows,
        recovery_rows=list(recovery.case_rows),
        provenance_rows=list(provenance.case_rows),
        misspec_rows=list(misspecification.case_rows),
    )
    (output_dir / "paper2_benchmark_summary.md").write_text(summary_md, encoding="utf-8")

    for name in (
        "paper2_benchmark_manifest.json",
        "paper2_benchmark_dataset_summary.json",
        "paper2_benchmark_coverage_matrix.csv",
        "paper2_benchmark_overall_summary.csv",
        "paper2_recovery_case_results.csv",
        "paper2_recovery_summary.csv",
        "paper2_visit_ablation_case_results.csv",
        "paper2_visit_ablation_summary.csv",
        "paper2_provenance_degradation_case_results.csv",
        "paper2_provenance_degradation_summary.csv",
        "paper2_misspecification_case_results.csv",
        "paper2_misspecification_summary.csv",
        "paper2_ranking_stability_case_results.csv",
        "paper2_ranking_stability_summary.csv",
        "paper2_benchmark_summary.md",
        "figures/abstention_rate_by_regime.svg",
        "figures/al_forecast_mae_by_visit_count.svg",
        "figures/ranking_stability_by_adherence.svg",
    ):
        print(f"wrote {output_dir / name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
