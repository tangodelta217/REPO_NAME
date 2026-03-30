from __future__ import annotations

from math import isclose

from myopia_twin.analysis.bootstrap import (
    BootstrapObservation,
    BootstrapSettings,
    bootstrap_metric_summaries,
)


def test_bootstrap_metric_summaries_are_reproducible_and_preserve_strata() -> None:
    observations = (
        BootstrapObservation(
            metric="AL_forecast_MAE_mm",
            analysis_track="scientific",
            patient_id="p1",
            eye="OD",
            regime="D",
            horizon_months=12,
            device_stratum="same_device",
            cycloplegia_stratum="cycloplegic_canonical",
            ortho_k_stratum="no_current_or_recent_ortho_k",
            value=0.10,
        ),
        BootstrapObservation(
            metric="AL_forecast_MAE_mm",
            analysis_track="scientific",
            patient_id="p2",
            eye="OS",
            regime="D",
            horizon_months=12,
            device_stratum="same_device",
            cycloplegia_stratum="cycloplegic_canonical",
            ortho_k_stratum="no_current_or_recent_ortho_k",
            value=0.20,
        ),
        BootstrapObservation(
            metric="AL_forecast_MAE_mm",
            analysis_track="scientific",
            patient_id="p3",
            eye="OD",
            regime="D",
            horizon_months=12,
            device_stratum="harmonized_device",
            cycloplegia_stratum="cycloplegic_canonical",
            ortho_k_stratum="no_current_or_recent_ortho_k",
            value=0.40,
        ),
    )
    settings = BootstrapSettings(random_seed=7, replicates=32)

    first = bootstrap_metric_summaries(observations, settings=settings)
    second = bootstrap_metric_summaries(observations, settings=settings)

    assert first == second
    assert settings.to_json_dict() == {
        "preserve_strata": True,
        "random_seed": 7,
        "replicates": 32,
        "resampling_unit": "eye_series",
    }
    assert {(item.device_stratum, item.sample_count) for item in first} == {
        ("same_device", 2),
        ("harmonized_device", 1),
    }

    same_device = next(item for item in first if item.device_stratum == "same_device")
    harmonized = next(item for item in first if item.device_stratum == "harmonized_device")
    assert isclose(same_device.observed_mean or 0.0, 0.15, abs_tol=1e-12)
    assert isclose(harmonized.observed_mean or 0.0, 0.40, abs_tol=1e-12)
