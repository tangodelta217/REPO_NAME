from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys

from myopia_twin.experiments._paper2_benchmark import build_paper2_benchmark_dataset, coverage_matrix_rows
from myopia_twin.experiments.misspecification import run_misspecification_benchmark
from myopia_twin.experiments.provenance_degradation import run_provenance_degradation_benchmark
from myopia_twin.experiments.ranking_stability import run_ranking_stability_benchmark
from myopia_twin.experiments.recovery import run_recovery_benchmark
from myopia_twin.experiments.visit_ablation import run_visit_ablation_benchmark


def _benchmark_rows():
    dataset = build_paper2_benchmark_dataset(seed=2026)
    recovery = run_recovery_benchmark(dataset, max_patients_per_regime=1)
    visit_ablation = run_visit_ablation_benchmark(dataset, max_patients_per_regime=1)
    provenance = run_provenance_degradation_benchmark(dataset, max_patients_per_regime=1)
    misspecification = run_misspecification_benchmark(dataset)
    ranking = run_ranking_stability_benchmark(dataset, max_patients_per_regime=1)
    return (
        dataset,
        list(recovery.case_rows)
        + list(visit_ablation.case_rows)
        + list(provenance.case_rows)
        + list(misspecification.case_rows)
        + list(ranking.case_rows),
        provenance,
        misspecification,
    )


def test_run_paper2_benchmark_cli_dry_run_reports_counts() -> None:
    completed = subprocess.run(
        [
            sys.executable,
            "-m",
            "myopia_twin.cli.run_paper2_benchmark",
            "--dry-run",
            "--max-patients-per-regime",
            "1",
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    payload = json.loads(completed.stdout)

    assert payload["status"] == "dry_run_ok"
    assert payload["coverage_cell_count"] > 0
    assert payload["total_case_count"] >= (
        payload["recovery_cases"]
        + payload["visit_ablation_cases"]
        + payload["provenance_cases"]
        + payload["misspecification_cases"]
        + payload["ranking_cases"]
    )


def test_run_paper2_benchmark_cli_writes_expected_outputs(tmp_path: Path) -> None:
    output_dir = tmp_path / "paper2-benchmark"
    subprocess.run(
        [
            sys.executable,
            "-m",
            "myopia_twin.cli.run_paper2_benchmark",
            "--output-dir",
            str(output_dir),
            "--max-patients-per-regime",
            "1",
        ],
        check=True,
        capture_output=True,
        text=True,
    )

    expected = {
        "paper2_benchmark_manifest.json",
        "paper2_benchmark_dataset_summary.json",
        "paper2_benchmark_coverage_matrix.csv",
        "paper2_benchmark_overall_summary.csv",
        "paper2_recovery_case_results.csv",
        "paper2_visit_ablation_case_results.csv",
        "paper2_provenance_degradation_case_results.csv",
        "paper2_misspecification_case_results.csv",
        "paper2_ranking_stability_case_results.csv",
        "paper2_benchmark_summary.md",
    }
    assert expected.issubset({path.name for path in output_dir.iterdir()})
    assert (output_dir / "figures" / "abstention_rate_by_regime.svg").exists()
    assert (output_dir / "figures" / "al_forecast_mae_by_visit_count.svg").exists()
    assert (output_dir / "figures" / "ranking_stability_by_adherence.svg").exists()

    summary = (output_dir / "paper2_benchmark_summary.md").read_text(encoding="utf-8")
    assert "research_use_only_model_stress_not_clinical_validation" in summary
    assert "does not validate clinically" in summary


def test_benchmark_coverage_spans_required_axes() -> None:
    _, rows, _, _ = _benchmark_rows()
    coverage = coverage_matrix_rows(rows)

    assert {row["regime"] for row in coverage} == {"A", "B", "C", "D"}
    assert {int(row["visit_count"]) for row in coverage} == {1, 2, 3, 4}
    assert {row["device_family"] for row in coverage} == {"same_device", "mixed_device"}
    assert {row["cycloplegia_mode"] for row in coverage} == {"cycloplegic", "noncycloplegic"}
    assert {row["ortho_k_semantics"] for row in coverage} == {"clean", "contaminated"}
    assert {row["treatment_pattern"] for row in coverage} == {"stable", "switch"}
    assert {"known", "noisy", "unknown"}.issubset({row["adherence_mode"] for row in coverage})


def test_provenance_and_misspecification_keep_abstention_and_false_claim_checks_explicit() -> None:
    _, _, provenance, misspecification = _benchmark_rows()

    contaminated_rows = [
        row
        for row in provenance.case_rows
        if row["ortho_k_mode"] == "contaminated" or row["ortho_k_truth_contaminated"] is True
    ]
    assert contaminated_rows
    assert any(row["ser_channel_support"] != "supported" for row in contaminated_rows)
    assert all("false_claim_prevention_passed" in row for row in contaminated_rows)
    assert any(row["orthok_disentanglement_passed"] is True for row in contaminated_rows)

    families = {row["misspecification_family"] for row in misspecification.case_rows}
    assert families == {
        "orthok_contamination_hidden_as_native",
        "rebound_hidden_as_stable",
        "stabilized_post_washout_overblocked",
        "truthful_reference",
    }
    assert any(row["evaluation_status"] == "abstain" for row in misspecification.case_rows)
