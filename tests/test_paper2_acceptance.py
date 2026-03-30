import json
from pathlib import Path

from myopia_twin.experiments.acceptance import (
    build_manifest,
    evaluate_summaries_against_config,
    load_acceptance_config,
    load_identifiability_cli_output,
    run_acceptance_suite,
)
from myopia_twin.experiments.identifiability import build_paper2_matrix, run_paper2_matrix


def test_paper2_acceptance_is_blocked_when_thresholds_are_missing() -> None:
    config = load_acceptance_config()

    report, summaries = run_acceptance_suite(config)

    assert len(summaries) == 64
    assert len(report.manifest.entries) == 64
    assert report.overall_status == "blocked"
    assert set(report.by_regime) == {"A", "B", "C", "D"}
    assert set(report.by_scenario) == {
        "stable__adherence_known",
        "stable__adherence_unknown",
        "switch__adherence_known",
        "switch__adherence_unknown",
    }
    assert "missing_threshold_for_parameter_recovery_error" in report.blocking_todos
    assert all(item.status == "blocked" for item in report.cell_results)
    assert any("missing_threshold_for_ranking_stability" in item.reasons for item in report.cell_results)


def test_acceptance_can_evaluate_existing_identifiability_cli_output(tmp_path) -> None:
    config = load_acceptance_config()
    experiment_config = dict(config["experiment_config"])
    summaries = run_paper2_matrix(
        cohort_size=experiment_config["cohort_size"],
        seed=experiment_config["seed"],
        forecast_visits=experiment_config["forecast_visits"],
        visit_interval_months=experiment_config["visit_interval_months"],
        beta_c_library_key=experiment_config["beta_c_library_key"],
        measurement_noise_al_mm=experiment_config["measurement_noise_al_mm"],
        measurement_noise_se_D=experiment_config["measurement_noise_se_D"],
        measurement_noise_keratometry_D=experiment_config["measurement_noise_keratometry_D"],
        grid_points=experiment_config["grid_points"],
        horizon_months=experiment_config["horizon_months"],
    )
    payload = {
        "mode": "identifiability",
        "config": experiment_config,
        "matrix_size": len(build_paper2_matrix()),
        "summaries": [
            {
                "regime": item.regime,
                "observed_visits": item.observed_visits,
                "treatment_pattern": item.treatment_pattern,
                "adherence_known": item.adherence_known,
                "cohort_size": item.cohort_size,
                "beta_c_library_key": item.beta_c_library_key,
                "parameter_recovery_error": item.parameter_recovery_error,
                "al_forecast_mae_mm": item.al_forecast_mae_mm,
                "se_forecast_mae_D": item.se_forecast_mae_D,
                "ranking_stability": item.ranking_stability,
                "low_confidence_rate": item.low_confidence_rate,
                "low_confidence_flags": item.low_confidence_flags,
                "estimated_parameters": list(item.estimated_parameters),
                "frozen_parameters": list(item.frozen_parameters),
            }
            for item in summaries
        ],
    }
    path = Path(tmp_path) / "identifiability_results.json"
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    loaded_payload, loaded_summaries = load_identifiability_cli_output(path)
    report = evaluate_summaries_against_config(
        loaded_summaries,
        build_manifest(loaded_payload["config"]),
        config,
    )

    assert loaded_payload["mode"] == "identifiability"
    assert len(loaded_summaries) == 64
    assert report.overall_status == "blocked"
