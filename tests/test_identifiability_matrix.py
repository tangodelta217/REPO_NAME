from myopia_twin.experiments.identifiability import (
    ExperimentCell,
    build_paper2_matrix,
    run_identifiability_experiment,
    run_identifiability_experiment_details,
)


def test_paper2_matrix_has_expected_size() -> None:
    matrix = build_paper2_matrix()
    assert len(matrix) == 64
    assert len(set(matrix)) == 64


def test_switch_regime_d_runs_with_required_outputs() -> None:
    summary, details = run_identifiability_experiment_details(
        cell=ExperimentCell(
            regime="D",
            observed_visits=4,
            treatment_pattern="switch",
            adherence_known=True,
        ),
        cohort_size=2,
        seed=5,
        grid_points=3,
        horizon_months=6,
    )

    assert summary.regime == "D"
    assert summary.observed_visits == 4
    assert "response_gain_mm_per_month" in summary.estimated_parameters
    assert summary.parameter_recovery_error >= 0.0
    assert summary.al_forecast_mae_mm >= 0.0
    assert summary.se_forecast_mae_D >= 0.0
    assert 0.0 <= summary.ranking_stability <= 1.0
    assert summary.low_confidence_rate == 0.0
    assert len(details) == 2


def test_regime_a_is_flagged_low_confidence() -> None:
    summary = run_identifiability_experiment(
        cell=ExperimentCell(
            regime="A",
            observed_visits=1,
            treatment_pattern="stable",
            adherence_known=False,
        ),
        cohort_size=1,
        seed=3,
        grid_points=3,
        horizon_months=6,
    )

    assert summary.low_confidence_rate == 1.0
    assert "degraded_structural_mode" in summary.low_confidence_flags
