from __future__ import annotations

import csv
import json
from pathlib import Path

from myopia_twin.paper2.acceptance_input_assembler import assemble_paper2_acceptance_input
from myopia_twin.paper2.acceptance_snapshot import build_acceptance_snapshot
from myopia_twin.paper2.artifact_provenance import (
    file_sha256,
    make_input_artifact,
    make_upstream_manifest,
    write_artifact_bundle_provenance,
)


def _write_csv(path: Path, fieldnames: list[str], rows: list[dict[str, object]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def _analysis_bundle_dir(analysis_root: Path) -> Path:
    return analysis_root / "analysis_bundle"


def _ranking_bundle_dir(analysis_root: Path) -> Path:
    return analysis_root / "ranking_bundle"


def _synthetic_recovery_bundle_dir(analysis_root: Path) -> Path:
    return analysis_root / "synthetic_recovery_bundle"


def _write_analysis_bundle_provenance(freeze_dir: Path, bundle_dir: Path) -> None:
    write_artifact_bundle_provenance(
        bundle_kind="paper2_analysis_bundle",
        producer_id="myopia_twin.cli.run_paper2_analysis",
        entrypoint="pytest fixture builder",
        argv=["tests/test_paper2_acceptance_snapshot.py"],
        output_root=bundle_dir,
        parameter_payload={"fixture": "paper2_acceptance_snapshot", "version": 1},
        input_artifacts=[
            make_input_artifact(
                artifact_kind="freeze_manifest",
                role="fixture_freeze_manifest",
                required=True,
                logical_id="freeze_manifest.json",
                sha256_hex=file_sha256(freeze_dir / "freeze_manifest.json"),
            )
        ],
        output_artifact_specs=[
            ("bootstrap_settings_manifest", "bootstrap_settings_manifest.json"),
            ("profile_likelihood_settings_manifest", "profile_likelihood_settings_manifest.json"),
            ("al_forecast_metrics", "al_forecast_metrics.csv"),
            ("se_forecast_metrics", "se_forecast_metrics.csv"),
            ("low_confidence_summary", "low_confidence_summary.csv"),
            ("identifiability_summary", "identifiability_summary.csv"),
        ],
        upstream_manifests=[
            make_upstream_manifest(
                artifact_kind="freeze_manifest",
                logical_id="freeze-001",
                relative_path="freeze_manifest.json",
            )
        ],
        source_root=Path.cwd(),
    )


def _write_ranking_bundle_provenance(freeze_dir: Path, bundle_dir: Path) -> None:
    write_artifact_bundle_provenance(
        bundle_kind="paper2_ranking_bundle",
        producer_id="myopia_twin.cli.run_paper2_ranking",
        entrypoint="pytest fixture builder",
        argv=["tests/test_paper2_acceptance_snapshot.py"],
        output_root=bundle_dir,
        parameter_payload={"fixture": "paper2_acceptance_snapshot", "version": 1, "bundle": "ranking"},
        input_artifacts=[
            make_input_artifact(
                artifact_kind="freeze_manifest",
                role="fixture_freeze_manifest",
                required=True,
                logical_id="freeze_manifest.json",
                sha256_hex=file_sha256(freeze_dir / "freeze_manifest.json"),
            )
        ],
        output_artifact_specs=[
            ("treatment_provenance_manifest", "treatment_provenance_manifest.json"),
            ("ranking_stability_table", "ranking_stability_table.csv"),
            ("ranking_block_reasons", "ranking_block_reasons.csv"),
        ],
        upstream_manifests=[
            make_upstream_manifest(
                artifact_kind="freeze_manifest",
                logical_id="freeze-001",
                relative_path="freeze_manifest.json",
            )
        ],
        source_root=Path.cwd(),
    )


def _write_synthetic_recovery_bundle_provenance(freeze_dir: Path, bundle_dir: Path) -> None:
    write_artifact_bundle_provenance(
        bundle_kind="paper2_synthetic_recovery_bundle",
        producer_id="myopia_twin.cli.run_paper2_synthetic_recovery",
        entrypoint="pytest fixture builder",
        argv=["tests/test_paper2_acceptance_snapshot.py"],
        output_root=bundle_dir,
        parameter_payload={"fixture": "paper2_acceptance_snapshot", "version": 1, "bundle": "recovery"},
        input_artifacts=[
            make_input_artifact(
                artifact_kind="freeze_manifest",
                role="fixture_freeze_manifest",
                required=True,
                logical_id="freeze_manifest.json",
                sha256_hex=file_sha256(freeze_dir / "freeze_manifest.json"),
            )
        ],
        output_artifact_specs=[
            ("replay_design_manifest", "replay_design_manifest.json"),
            ("synthetic_truth_manifest", "synthetic_truth_manifest.json"),
            ("synthetic_recovery_results", "synthetic_recovery_results.csv"),
            ("parameter_recovery_error", "parameter_recovery_error.csv"),
            ("recovery_block_reasons", "recovery_block_reasons.csv"),
        ],
        upstream_manifests=[
            make_upstream_manifest(
                artifact_kind="freeze_manifest",
                logical_id="freeze-001",
                relative_path="freeze_manifest.json",
            )
        ],
        source_root=Path.cwd(),
    )


def _fixture_dirs(tmp_path) -> tuple[Path, Path]:
    freeze_dir = tmp_path / "freeze"
    analysis_dir = tmp_path / "analysis"
    analysis_bundle_dir = _analysis_bundle_dir(analysis_dir)
    ranking_bundle_dir = _ranking_bundle_dir(analysis_dir)
    synthetic_recovery_bundle_dir = _synthetic_recovery_bundle_dir(analysis_dir)
    freeze_dir.mkdir()
    analysis_dir.mkdir()
    analysis_bundle_dir.mkdir()
    ranking_bundle_dir.mkdir()
    synthetic_recovery_bundle_dir.mkdir()

    (freeze_dir / "freeze_manifest.json").write_text(
        json.dumps(
            {
                "freeze_label": "freeze-001",
                "global_flags": {
                    "adjudication_complete": True,
                    "chronology_failure_detected": False,
                    "phi_contamination_detected": False,
                },
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    _write_csv(
        freeze_dir / "adjudication_table.csv",
        ["entity_level", "entity_id", "status"],
        [{"entity_level": "visit", "entity_id": "v1", "status": "included_for_unlock"}],
    )
    _write_csv(
        freeze_dir / "analysis_population_table.csv",
        ["metric", "analysis_track", "regime", "horizon_months", "device_stratum", "total_count", "empty_stratum"],
        [
            {
                "metric": "AL_forecast_MAE_mm",
                "analysis_track": "scientific",
                "regime": "D",
                "horizon_months": 12,
                "device_stratum": "same_device",
                "total_count": 3,
                "empty_stratum": False,
            }
        ],
    )
    _write_csv(
        freeze_dir / "exclusion_log.csv",
        ["entity_level", "entity_id", "status"],
        [{"entity_level": "metric_analysis_set", "entity_id": "x1", "status": "included_descriptive_only"}],
    )

    (analysis_bundle_dir / "bootstrap_settings_manifest.json").write_text(
        json.dumps({"settings": {"replicates": 32, "random_seed": 5}}, indent=2) + "\n",
        encoding="utf-8",
    )
    (analysis_bundle_dir / "profile_likelihood_settings_manifest.json").write_text(
        json.dumps({"settings": {"flat_gap_ratio": 0.05}}, indent=2) + "\n",
        encoding="utf-8",
    )
    _write_csv(
        analysis_bundle_dir / "al_forecast_metrics.csv",
        [
            "metric",
            "analysis_track",
            "regime",
            "horizon_months",
            "device_stratum",
            "cycloplegia_stratum",
            "ortho_k_stratum",
            "sample_count",
            "mean_absolute_error",
            "bootstrap_mean_absolute_error",
            "bootstrap_min_absolute_error",
            "bootstrap_max_absolute_error",
        ],
        [
            {
                "metric": "AL_forecast_MAE_mm",
                "analysis_track": "scientific",
                "regime": "D",
                "horizon_months": 12,
                "device_stratum": "same_device",
                "cycloplegia_stratum": "cycloplegic_canonical",
                "ortho_k_stratum": "no_current_or_recent_ortho_k",
                "sample_count": 3,
                "mean_absolute_error": 0.04,
                "bootstrap_mean_absolute_error": 0.05,
                "bootstrap_min_absolute_error": 0.03,
                "bootstrap_max_absolute_error": 0.07,
            },
            {
                "metric": "AL_forecast_MAE_mm",
                "analysis_track": "scientific",
                "regime": "D",
                "horizon_months": 12,
                "device_stratum": "harmonized_device",
                "cycloplegia_stratum": "cycloplegic_canonical",
                "ortho_k_stratum": "no_current_or_recent_ortho_k",
                "sample_count": 1,
                "mean_absolute_error": 0.06,
                "bootstrap_mean_absolute_error": 0.06,
                "bootstrap_min_absolute_error": 0.06,
                "bootstrap_max_absolute_error": 0.06,
            },
        ],
    )
    _write_csv(
        analysis_bundle_dir / "se_forecast_metrics.csv",
        [
            "metric",
            "analysis_track",
            "regime",
            "horizon_months",
            "device_stratum",
            "cycloplegia_stratum",
            "ortho_k_stratum",
            "sample_count",
            "mean_absolute_error",
            "bootstrap_mean_absolute_error",
            "bootstrap_min_absolute_error",
            "bootstrap_max_absolute_error",
        ],
        [
            {
                "metric": "SE_forecast_MAE_D",
                "analysis_track": "scientific",
                "regime": "D",
                "horizon_months": 12,
                "device_stratum": "same_device",
                "cycloplegia_stratum": "cycloplegic_canonical",
                "ortho_k_stratum": "no_current_or_recent_ortho_k",
                "sample_count": 2,
                "mean_absolute_error": 0.12,
                "bootstrap_mean_absolute_error": 0.13,
                "bootstrap_min_absolute_error": 0.11,
                "bootstrap_max_absolute_error": 0.15,
            },
        ],
    )
    _write_csv(
        analysis_bundle_dir / "low_confidence_summary.csv",
        [
            "analysis_track",
            "regime",
            "horizon_months",
            "device_stratum",
            "cycloplegia_stratum",
            "ortho_k_stratum",
            "sample_count",
            "low_confidence_count",
            "low_confidence_rate",
            "bootstrap_mean_rate",
            "bootstrap_min_rate",
            "bootstrap_max_rate",
        ],
        [
            {
                "analysis_track": "operational",
                "regime": "D",
                "horizon_months": 0,
                "device_stratum": "same_device",
                "cycloplegia_stratum": "noncanonical",
                "ortho_k_stratum": "ortho_k_blocked_from_unlock",
                "sample_count": 2,
                "low_confidence_count": 2,
                "low_confidence_rate": 1.0,
                "bootstrap_mean_rate": 1.0,
                "bootstrap_min_rate": 1.0,
                "bootstrap_max_rate": 1.0,
            },
            {
                "analysis_track": "scientific",
                "regime": "D",
                "horizon_months": 12,
                "device_stratum": "same_device",
                "cycloplegia_stratum": "cycloplegic_canonical",
                "ortho_k_stratum": "no_current_or_recent_ortho_k",
                "sample_count": 2,
                "low_confidence_count": 1,
                "low_confidence_rate": 0.5,
                "bootstrap_mean_rate": 0.5,
                "bootstrap_min_rate": 0.0,
                "bootstrap_max_rate": 1.0,
            },
        ],
    )
    _write_csv(
        analysis_bundle_dir / "identifiability_summary.csv",
        [
            "patient_id",
            "eye",
            "regime",
            "training_end_visit_index",
            "analysis_object",
            "name",
            "horizon_months",
            "device_stratum",
            "cycloplegia_stratum",
            "ortho_k_stratum",
            "classification",
            "best_value",
            "lower_gap_ratio",
            "upper_gap_ratio",
            "low_confidence_reasons",
            "identifiability_warnings",
        ],
        [
            {
                "patient_id": "p1",
                "eye": "OD",
                "regime": "D",
                "training_end_visit_index": 2,
                "analysis_object": "parameter_profile",
                "name": "mu0_mm_per_month",
                "horizon_months": 0,
                "device_stratum": "same_device",
                "cycloplegia_stratum": "cycloplegic_canonical",
                "ortho_k_stratum": "no_current_or_recent_ortho_k",
                "classification": "bounded",
                "best_value": 0.02,
                "lower_gap_ratio": 0.07,
                "upper_gap_ratio": 0.08,
                "low_confidence_reasons": "",
                "identifiability_warnings": "",
            },
            {
                "patient_id": "p1",
                "eye": "OD",
                "regime": "D",
                "training_end_visit_index": 2,
                "analysis_object": "prediction_profile",
                "name": "AL_forecast",
                "horizon_months": 12,
                "device_stratum": "same_device",
                "cycloplegia_stratum": "cycloplegic_canonical",
                "ortho_k_stratum": "no_current_or_recent_ortho_k",
                "classification": "one_sided_flat",
                "best_value": 23.7,
                "lower_gap_ratio": 0.02,
                "upper_gap_ratio": 0.08,
                "low_confidence_reasons": "",
                "identifiability_warnings": "",
            },
        ],
    )
    (ranking_bundle_dir / "treatment_provenance_manifest.json").write_text(
        json.dumps(
            {
                "contract_version": "paper2-treatment-provenance-v1",
                "cohort_freeze_identifier": "freeze-001",
                "counts": {
                    "episode_count": 4,
                    "eye_series_count": 4,
                    "patient_count": 2,
                    "provenance_complete_eye_series_count": 2,
                },
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    (synthetic_recovery_bundle_dir / "replay_design_manifest.json").write_text(
        json.dumps(
            {
                "contract_version": "paper2-replay-design-v1",
                "cohort_freeze_identifier": "freeze-001",
                "design_identifier": "freeze-001:replay-design-v1",
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    (synthetic_recovery_bundle_dir / "synthetic_truth_manifest.json").write_text(
        json.dumps(
            {
                "contract_version": "paper2-synthetic-truth-manifest-v1",
                "cohort_freeze_identifier": "freeze-001",
                "replay_design_identifier": "freeze-001:replay-design-v1",
                "truth_generation_assumptions": {"real_fits_never_used_as_truth": True},
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    _write_csv(
        ranking_bundle_dir / "ranking_stability_table.csv",
        [
            "metric",
            "analysis_track",
            "regime",
            "horizon_months",
            "device_stratum",
            "replay_window_count",
            "evaluable_window_count",
            "blocked_window_count",
            "ranking_stability_mean",
            "ranking_stability_min",
            "ranking_stability_max",
            "unsupported_counterfactual_count",
            "prior_dominated_signal_count",
            "adherence_ambiguous_count",
            "insufficient_switching_information_count",
            "confounding_sensitive_count",
            "no_evaluable_counterfactual_window_count",
            "empty_stratum",
        ],
        [
            {
                "metric": "ranking_stability",
                "analysis_track": "primary_D",
                "regime": "D",
                "horizon_months": 12,
                "device_stratum": "same_device",
                "replay_window_count": 2,
                "evaluable_window_count": 2,
                "blocked_window_count": 0,
                "ranking_stability_mean": 0.75,
                "ranking_stability_min": 0.5,
                "ranking_stability_max": 1.0,
                "unsupported_counterfactual_count": 0,
                "prior_dominated_signal_count": 0,
                "adherence_ambiguous_count": 0,
                "insufficient_switching_information_count": 0,
                "confounding_sensitive_count": 2,
                "no_evaluable_counterfactual_window_count": 0,
                "empty_stratum": False,
            },
            {
                "metric": "ranking_stability",
                "analysis_track": "primary_D",
                "regime": "D",
                "horizon_months": 12,
                "device_stratum": "harmonized_device",
                "replay_window_count": 1,
                "evaluable_window_count": 1,
                "blocked_window_count": 0,
                "ranking_stability_mean": 0.5,
                "ranking_stability_min": 0.5,
                "ranking_stability_max": 0.5,
                "unsupported_counterfactual_count": 0,
                "prior_dominated_signal_count": 0,
                "adherence_ambiguous_count": 0,
                "insufficient_switching_information_count": 0,
                "confounding_sensitive_count": 1,
                "no_evaluable_counterfactual_window_count": 0,
                "empty_stratum": False,
            },
            {
                "metric": "ranking_stability",
                "analysis_track": "primary_D",
                "regime": "D",
                "horizon_months": 12,
                "device_stratum": "mixed_unharmonized",
                "replay_window_count": 2,
                "evaluable_window_count": 0,
                "blocked_window_count": 2,
                "ranking_stability_mean": "",
                "ranking_stability_min": "",
                "ranking_stability_max": "",
                "unsupported_counterfactual_count": 0,
                "prior_dominated_signal_count": 0,
                "adherence_ambiguous_count": 0,
                "insufficient_switching_information_count": 0,
                "confounding_sensitive_count": 0,
                "no_evaluable_counterfactual_window_count": 0,
                "empty_stratum": False,
            },
            {
                "metric": "ranking_stability",
                "analysis_track": "sensitivity_only",
                "regime": "D",
                "horizon_months": 12,
                "device_stratum": "same_device",
                "replay_window_count": 2,
                "evaluable_window_count": 0,
                "blocked_window_count": 2,
                "ranking_stability_mean": "",
                "ranking_stability_min": "",
                "ranking_stability_max": "",
                "unsupported_counterfactual_count": 0,
                "prior_dominated_signal_count": 2,
                "adherence_ambiguous_count": 2,
                "insufficient_switching_information_count": 1,
                "confounding_sensitive_count": 2,
                "no_evaluable_counterfactual_window_count": 0,
                "empty_stratum": False,
            },
        ],
    )
    _write_csv(
        ranking_bundle_dir / "ranking_block_reasons.csv",
        [
            "replay_window_id",
            "patient_id",
            "eye",
            "regime",
            "horizon_months",
            "analysis_track",
            "device_stratum",
            "cycloplegia_stratum",
            "ortho_k_stratum",
            "observed_treatment_strategy",
            "training_cut",
            "evaluation_cut",
            "switch_pattern",
            "adherence_pattern",
            "replay_eligibility_status",
            "ranking_case_status",
            "ranking_stability",
            "unsupported_counterfactual",
            "prior_dominated_signal",
            "adherence_ambiguous",
            "insufficient_switching_information",
            "confounding_sensitive",
            "no_evaluable_counterfactual_window",
            "reason_codes",
            "replay_ranking_order",
            "evaluation_ranking_order",
        ],
        [
            {
                "replay_window_id": "rw-1",
                "patient_id": "p-rank-1",
                "eye": "OD",
                "regime": "D",
                "horizon_months": 12,
                "analysis_track": "primary_D",
                "device_stratum": "same_device",
                "cycloplegia_stratum": "cycloplegic_canonical",
                "ortho_k_stratum": "no_current_or_recent_ortho_k",
                "observed_treatment_strategy": "observation->atropine",
                "training_cut": "2@2025-01-01",
                "evaluation_cut": "3@2026-01-01",
                "switch_pattern": "single_switch",
                "adherence_pattern": "known",
                "replay_eligibility_status": "replay_eligible",
                "ranking_case_status": "evaluable",
                "ranking_stability": 1.0,
                "unsupported_counterfactual": False,
                "prior_dominated_signal": False,
                "adherence_ambiguous": False,
                "insufficient_switching_information": False,
                "confounding_sensitive": True,
                "no_evaluable_counterfactual_window": False,
                "reason_codes": "",
                "replay_ranking_order": "obs;low_dose_atropine",
                "evaluation_ranking_order": "obs;low_dose_atropine",
            },
            {
                "replay_window_id": "rw-2",
                "patient_id": "p-rank-2",
                "eye": "OS",
                "regime": "D",
                "horizon_months": 12,
                "analysis_track": "primary_D",
                "device_stratum": "same_device",
                "cycloplegia_stratum": "cycloplegic_canonical",
                "ortho_k_stratum": "no_current_or_recent_ortho_k",
                "observed_treatment_strategy": "observation->atropine",
                "training_cut": "2@2025-01-01",
                "evaluation_cut": "3@2026-01-01",
                "switch_pattern": "single_switch",
                "adherence_pattern": "known",
                "replay_eligibility_status": "replay_eligible",
                "ranking_case_status": "evaluable",
                "ranking_stability": 0.5,
                "unsupported_counterfactual": False,
                "prior_dominated_signal": False,
                "adherence_ambiguous": False,
                "insufficient_switching_information": False,
                "confounding_sensitive": True,
                "no_evaluable_counterfactual_window": False,
                "reason_codes": "",
                "replay_ranking_order": "obs;ortho_k",
                "evaluation_ranking_order": "obs;low_dose_atropine",
            },
            {
                "replay_window_id": "rw-3",
                "patient_id": "p-rank-3",
                "eye": "OD",
                "regime": "D",
                "horizon_months": 12,
                "analysis_track": "primary_D",
                "device_stratum": "harmonized_device",
                "cycloplegia_stratum": "cycloplegic_canonical",
                "ortho_k_stratum": "no_current_or_recent_ortho_k",
                "observed_treatment_strategy": "observation->atropine",
                "training_cut": "2@2025-01-01",
                "evaluation_cut": "3@2026-01-01",
                "switch_pattern": "single_switch",
                "adherence_pattern": "known",
                "replay_eligibility_status": "replay_eligible",
                "ranking_case_status": "evaluable",
                "ranking_stability": 0.5,
                "unsupported_counterfactual": False,
                "prior_dominated_signal": False,
                "adherence_ambiguous": False,
                "insufficient_switching_information": False,
                "confounding_sensitive": True,
                "no_evaluable_counterfactual_window": False,
                "reason_codes": "",
                "replay_ranking_order": "obs;low_dose_atropine",
                "evaluation_ranking_order": "obs;ortho_k",
            },
            {
                "replay_window_id": "rw-4",
                "patient_id": "p-rank-4",
                "eye": "OD",
                "regime": "D",
                "horizon_months": 12,
                "analysis_track": "primary_D",
                "device_stratum": "mixed_unharmonized",
                "cycloplegia_stratum": "cycloplegic_canonical",
                "ortho_k_stratum": "no_current_or_recent_ortho_k",
                "observed_treatment_strategy": "observation->atropine",
                "training_cut": "2@2025-01-01",
                "evaluation_cut": "3@2026-01-01",
                "switch_pattern": "single_switch",
                "adherence_pattern": "known",
                "replay_eligibility_status": "blocked_mixed_unharmonized",
                "ranking_case_status": "blocked",
                "ranking_stability": "",
                "unsupported_counterfactual": False,
                "prior_dominated_signal": False,
                "adherence_ambiguous": False,
                "insufficient_switching_information": False,
                "confounding_sensitive": False,
                "no_evaluable_counterfactual_window": False,
                "reason_codes": "mixed_unharmonized_device",
                "replay_ranking_order": "",
                "evaluation_ranking_order": "",
            },
            {
                "replay_window_id": "rw-5",
                "patient_id": "p-rank-5",
                "eye": "OS",
                "regime": "D",
                "horizon_months": 12,
                "analysis_track": "primary_D",
                "device_stratum": "mixed_unharmonized",
                "cycloplegia_stratum": "cycloplegic_canonical",
                "ortho_k_stratum": "no_current_or_recent_ortho_k",
                "observed_treatment_strategy": "observation->atropine",
                "training_cut": "2@2025-01-01",
                "evaluation_cut": "3@2026-01-01",
                "switch_pattern": "single_switch",
                "adherence_pattern": "known",
                "replay_eligibility_status": "blocked_mixed_unharmonized",
                "ranking_case_status": "blocked",
                "ranking_stability": "",
                "unsupported_counterfactual": False,
                "prior_dominated_signal": False,
                "adherence_ambiguous": False,
                "insufficient_switching_information": False,
                "confounding_sensitive": False,
                "no_evaluable_counterfactual_window": False,
                "reason_codes": "mixed_unharmonized_device",
                "replay_ranking_order": "",
                "evaluation_ranking_order": "",
            },
        ],
    )
    _write_csv(
        synthetic_recovery_bundle_dir / "parameter_recovery_error.csv",
        [
            "metric",
            "analysis_track",
            "regime",
            "horizon_months",
            "device_stratum",
            "sample_count",
            "evaluable_count",
            "blocked_count",
            "mean_parameter_recovery_error",
            "min_parameter_recovery_error",
            "max_parameter_recovery_error",
            "empty_stratum",
        ],
        [
            {
                "metric": "parameter_recovery_error",
                "analysis_track": "primary_D",
                "regime": "D",
                "horizon_months": 12,
                "device_stratum": "same_device",
                "sample_count": 4,
                "evaluable_count": 4,
                "blocked_count": 0,
                "mean_parameter_recovery_error": 0.42,
                "min_parameter_recovery_error": 0.3,
                "max_parameter_recovery_error": 0.55,
                "empty_stratum": False,
            },
            {
                "metric": "parameter_recovery_error",
                "analysis_track": "primary_D",
                "regime": "D",
                "horizon_months": 12,
                "device_stratum": "harmonized_device",
                "sample_count": 2,
                "evaluable_count": 2,
                "blocked_count": 0,
                "mean_parameter_recovery_error": 0.28,
                "min_parameter_recovery_error": 0.11,
                "max_parameter_recovery_error": 0.54,
                "empty_stratum": False,
            },
            {
                "metric": "parameter_recovery_error",
                "analysis_track": "primary_D",
                "regime": "D",
                "horizon_months": 12,
                "device_stratum": "mixed_unharmonized",
                "sample_count": 2,
                "evaluable_count": 0,
                "blocked_count": 2,
                "mean_parameter_recovery_error": "",
                "min_parameter_recovery_error": "",
                "max_parameter_recovery_error": "",
                "empty_stratum": False,
            },
            {
                "metric": "parameter_recovery_error",
                "analysis_track": "sensitivity_only",
                "regime": "C",
                "horizon_months": 12,
                "device_stratum": "same_device",
                "sample_count": 2,
                "evaluable_count": 2,
                "blocked_count": 0,
                "mean_parameter_recovery_error": 0.18,
                "min_parameter_recovery_error": 0.1,
                "max_parameter_recovery_error": 0.25,
                "empty_stratum": False,
            },
        ],
    )
    _write_csv(
        synthetic_recovery_bundle_dir / "synthetic_recovery_results.csv",
        [
            "synthetic_patient_id",
            "template_id",
            "analysis_track",
            "regime",
            "horizon_months",
            "device_stratum",
            "recovery_support_status",
            "recovery_block_reason",
            "parameter_recovery_error",
            "truth_mu0_mm_per_month",
            "truth_q_eff_per_month",
            "truth_response_gain_mm_per_month",
            "estimated_mu0_mm_per_month",
            "estimated_q_eff_per_month",
            "estimated_response_gain_mm_per_month",
            "low_confidence_reasons",
            "identifiability_warnings",
        ],
        [
            {
                "synthetic_patient_id": "sp-1",
                "template_id": "t-1",
                "analysis_track": "primary_D",
                "regime": "D",
                "horizon_months": 12,
                "device_stratum": "same_device",
                "recovery_support_status": "evaluable",
                "recovery_block_reason": "",
                "parameter_recovery_error": 0.3,
                "truth_mu0_mm_per_month": 0.02,
                "truth_q_eff_per_month": 0.2,
                "truth_response_gain_mm_per_month": 0.01,
                "estimated_mu0_mm_per_month": 0.021,
                "estimated_q_eff_per_month": 0.19,
                "estimated_response_gain_mm_per_month": 0.011,
                "low_confidence_reasons": "",
                "identifiability_warnings": "",
            },
            {
                "synthetic_patient_id": "sp-2",
                "template_id": "t-2",
                "analysis_track": "primary_D",
                "regime": "D",
                "horizon_months": 12,
                "device_stratum": "same_device",
                "recovery_support_status": "evaluable",
                "recovery_block_reason": "",
                "parameter_recovery_error": 0.54,
                "truth_mu0_mm_per_month": 0.02,
                "truth_q_eff_per_month": 0.2,
                "truth_response_gain_mm_per_month": 0.01,
                "estimated_mu0_mm_per_month": 0.019,
                "estimated_q_eff_per_month": 0.18,
                "estimated_response_gain_mm_per_month": 0.013,
                "low_confidence_reasons": "",
                "identifiability_warnings": "",
            },
            {
                "synthetic_patient_id": "sp-3",
                "template_id": "t-3",
                "analysis_track": "primary_D",
                "regime": "D",
                "horizon_months": 12,
                "device_stratum": "harmonized_device",
                "recovery_support_status": "evaluable",
                "recovery_block_reason": "",
                "parameter_recovery_error": 0.28,
                "truth_mu0_mm_per_month": 0.02,
                "truth_q_eff_per_month": 0.2,
                "truth_response_gain_mm_per_month": 0.01,
                "estimated_mu0_mm_per_month": 0.021,
                "estimated_q_eff_per_month": 0.19,
                "estimated_response_gain_mm_per_month": 0.011,
                "low_confidence_reasons": "",
                "identifiability_warnings": "",
            },
            {
                "synthetic_patient_id": "sp-4",
                "template_id": "t-4",
                "analysis_track": "primary_D",
                "regime": "D",
                "horizon_months": 12,
                "device_stratum": "mixed_unharmonized",
                "recovery_support_status": "blocked",
                "recovery_block_reason": "blocked_mixed_unharmonized",
                "parameter_recovery_error": "",
                "truth_mu0_mm_per_month": 0.02,
                "truth_q_eff_per_month": 0.2,
                "truth_response_gain_mm_per_month": 0.01,
                "estimated_mu0_mm_per_month": "",
                "estimated_q_eff_per_month": "",
                "estimated_response_gain_mm_per_month": "",
                "low_confidence_reasons": "",
                "identifiability_warnings": "",
            },
            {
                "synthetic_patient_id": "sp-5",
                "template_id": "t-5",
                "analysis_track": "sensitivity_only",
                "regime": "C",
                "horizon_months": 12,
                "device_stratum": "same_device",
                "recovery_support_status": "evaluable",
                "recovery_block_reason": "",
                "parameter_recovery_error": 0.18,
                "truth_mu0_mm_per_month": 0.02,
                "truth_q_eff_per_month": 0.2,
                "truth_response_gain_mm_per_month": 0.0,
                "estimated_mu0_mm_per_month": 0.021,
                "estimated_q_eff_per_month": 0.19,
                "estimated_response_gain_mm_per_month": 0.0,
                "low_confidence_reasons": "",
                "identifiability_warnings": "",
            },
        ],
    )
    _write_csv(
        synthetic_recovery_bundle_dir / "recovery_block_reasons.csv",
        [
            "synthetic_patient_id",
            "template_id",
            "analysis_track",
            "regime",
            "horizon_months",
            "device_stratum",
            "recovery_block_reason",
            "source_reason",
        ],
        [
            {
                "synthetic_patient_id": "sp-4",
                "template_id": "t-4",
                "analysis_track": "primary_D",
                "regime": "D",
                "horizon_months": 12,
                "device_stratum": "mixed_unharmonized",
                "recovery_block_reason": "blocked_mixed_unharmonized",
                "source_reason": "template_design",
            }
        ],
    )
    _write_analysis_bundle_provenance(freeze_dir, analysis_bundle_dir)
    _write_ranking_bundle_provenance(freeze_dir, ranking_bundle_dir)
    _write_synthetic_recovery_bundle_provenance(freeze_dir, synthetic_recovery_bundle_dir)
    assemble_paper2_acceptance_input(
        analysis_bundle=analysis_bundle_dir,
        ranking_bundle=ranking_bundle_dir,
        synthetic_recovery_bundle=synthetic_recovery_bundle_dir,
        output_root=analysis_dir,
    )
    return freeze_dir, analysis_dir


def _build_snapshot(freeze_dir: Path, analysis_dir: Path):
    analysis_bundle_dir = _analysis_bundle_dir(analysis_dir)
    ranking_bundle_dir = _ranking_bundle_dir(analysis_dir)
    synthetic_recovery_bundle_dir = _synthetic_recovery_bundle_dir(analysis_dir)
    return build_acceptance_snapshot(
        freeze_manifest_path=freeze_dir / "freeze_manifest.json",
        adjudication_table_path=freeze_dir / "adjudication_table.csv",
        analysis_population_table_path=freeze_dir / "analysis_population_table.csv",
        exclusion_log_path=freeze_dir / "exclusion_log.csv",
        bootstrap_settings_manifest_path=analysis_bundle_dir / "bootstrap_settings_manifest.json",
        profile_likelihood_settings_manifest_path=analysis_bundle_dir / "profile_likelihood_settings_manifest.json",
        al_forecast_metrics_path=analysis_bundle_dir / "al_forecast_metrics.csv",
        se_forecast_metrics_path=analysis_bundle_dir / "se_forecast_metrics.csv",
        low_confidence_summary_path=analysis_bundle_dir / "low_confidence_summary.csv",
        identifiability_summary_path=analysis_bundle_dir / "identifiability_summary.csv",
        ranking_stability_table_path=ranking_bundle_dir / "ranking_stability_table.csv",
        ranking_block_reasons_path=ranking_bundle_dir / "ranking_block_reasons.csv",
        treatment_provenance_manifest_path=ranking_bundle_dir / "treatment_provenance_manifest.json",
        parameter_recovery_error_path=synthetic_recovery_bundle_dir / "parameter_recovery_error.csv",
        synthetic_recovery_results_path=synthetic_recovery_bundle_dir / "synthetic_recovery_results.csv",
        recovery_block_reasons_path=synthetic_recovery_bundle_dir / "recovery_block_reasons.csv",
        replay_design_manifest_path=synthetic_recovery_bundle_dir / "replay_design_manifest.json",
        synthetic_truth_manifest_path=synthetic_recovery_bundle_dir / "synthetic_truth_manifest.json",
        config_path="config/paper2_acceptance_v1.json",
    )


def test_acceptance_snapshot_blocks_missing_thresholds_without_auto_pass(tmp_path) -> None:
    freeze_dir, analysis_dir = _fixture_dirs(tmp_path)
    snapshot = _build_snapshot(freeze_dir, analysis_dir)

    lookup = {
        (row.metric, row.track, row.regime, row.horizon_months, row.device_stratum): row
        for row in snapshot.rows
    }
    recovery_primary_same = lookup[("parameter_recovery_error", "primary_D", "D", 12, "same_device")]
    al_same = lookup[("AL_forecast_MAE_mm", "scientific", "D", 12, "same_device")]
    al_harmonized = lookup[("AL_forecast_MAE_mm", "scientific", "D", 12, "harmonized_device")]
    al_mixed = lookup[("AL_forecast_MAE_mm", "scientific", "D", 12, "mixed_unharmonized")]
    low_conf_operational = lookup[("low_confidence_rate", "operational", "D", 0, "same_device")]
    ranking_primary = lookup[("ranking_stability", "primary_D", "D", 12, "same_device")]
    ranking_mixed = lookup[("ranking_stability", "primary_D", "D", 12, "mixed_unharmonized")]
    ranking_sensitivity = lookup[("ranking_stability", "sensitivity_only", "D", 12, "same_device")]

    assert snapshot.freeze_identifier == "freeze-001"
    assert recovery_primary_same.status == "candidate_only_pending_governance"
    assert recovery_primary_same.evidence_state == "evaluable"
    assert recovery_primary_same.denominator == 4
    assert recovery_primary_same.threshold_value is None
    assert al_same.status == "candidate_only_pending_governance"
    assert al_same.denominator == 3
    assert al_harmonized.status == "blocked_profile_audit_missing"
    assert al_mixed.status == "blocked_not_supported_by_design"
    assert low_conf_operational.status == "candidate_only_pending_governance"
    assert ranking_primary.status == "candidate_only_pending_governance"
    assert ranking_primary.evidence_state == "evaluable"
    assert ranking_mixed.evidence_state == "blocked"
    assert ranking_mixed.status != "candidate_only_pending_governance"
    assert ranking_sensitivity.track == "sensitivity_only"
    assert "producer_id=myopia_twin.cli.run_paper2_ranking" in ranking_primary.artifact_summary
    assert "bundle_contract_id=paper2.ranking_bundle_contract.v1" in ranking_primary.artifact_summary
    assert "collection_contract_id=paper2.acceptance_input_collection.v1" in ranking_primary.artifact_summary
    assert "lineage_contract_id=paper2.acceptance_lineage.v1" in ranking_primary.artifact_summary
    assert "lineage_validation=valid" in ranking_primary.artifact_summary
    assert "run_family_id=" in ranking_primary.artifact_summary
    assert "bundle_slot=ranking_bundle" in ranking_primary.artifact_summary
    assert "source_revision_state=unavailable" in ranking_primary.artifact_summary
    assert "schema_id=paper2.parameter_recovery_error.schema" in recovery_primary_same.artifact_summary
    assert "schema_id=paper2.ranking_stability_table.schema" in ranking_primary.artifact_summary
    assert all(row.status != "pass" for row in snapshot.rows)


def test_acceptance_snapshot_marks_empty_cells_explicitly(tmp_path) -> None:
    freeze_dir, analysis_dir = _fixture_dirs(tmp_path)
    snapshot = _build_snapshot(freeze_dir, analysis_dir)

    row = next(
        item
        for item in snapshot.rows
        if item.metric == "SE_forecast_MAE_D"
        and item.track == "scientific"
        and item.regime == "A"
        and item.horizon_months == 24
        and item.device_stratum == "same_device"
    )
    assert row.status == "blocked_no_evaluable_cell"
    assert row.denominator == 0
    assert row.evidence_state == "empty"


def test_acceptance_snapshot_marks_missing_ranking_artifact_explicitly(tmp_path) -> None:
    freeze_dir, analysis_dir = _fixture_dirs(tmp_path)
    (_ranking_bundle_dir(analysis_dir) / "ranking_stability_table.csv").unlink()
    snapshot = _build_snapshot(freeze_dir, analysis_dir)

    row = next(
        item
        for item in snapshot.rows
        if item.metric == "ranking_stability"
        and item.track == "primary_D"
        and item.regime == "D"
        and item.horizon_months == 12
        and item.device_stratum == "same_device"
    )
    assert row.evidence_state == "missing_artifact"
    assert "ranking_stability_table.csv" in row.artifact_summary
    assert row.status == "blocked_pending_governance"


def test_acceptance_snapshot_marks_insufficient_recovery_contract_explicitly(tmp_path) -> None:
    freeze_dir, analysis_dir = _fixture_dirs(tmp_path)
    (_synthetic_recovery_bundle_dir(analysis_dir) / "synthetic_truth_manifest.json").write_text(
        json.dumps({"contract_version": "wrong-version"}, indent=2) + "\n",
        encoding="utf-8",
    )
    snapshot = _build_snapshot(freeze_dir, analysis_dir)

    row = next(
        item
        for item in snapshot.rows
        if item.metric == "parameter_recovery_error"
        and item.track == "primary_D"
        and item.regime == "D"
        and item.horizon_months == 12
        and item.device_stratum == "same_device"
    )
    assert row.evidence_state == "insufficient_evidence"
    assert "kind=synthetic_truth_manifest" in row.artifact_summary
    assert row.status == "blocked_pending_governance"


def test_acceptance_snapshot_marks_not_run_artifacts_explicitly(tmp_path) -> None:
    freeze_dir, analysis_dir = _fixture_dirs(tmp_path)
    _write_csv(
        _ranking_bundle_dir(analysis_dir) / "ranking_stability_table.csv",
        [
            "metric",
            "analysis_track",
            "regime",
            "horizon_months",
            "device_stratum",
            "replay_window_count",
            "evaluable_window_count",
            "blocked_window_count",
            "ranking_stability_mean",
            "ranking_stability_min",
            "ranking_stability_max",
            "unsupported_counterfactual_count",
            "prior_dominated_signal_count",
            "adherence_ambiguous_count",
            "insufficient_switching_information_count",
            "confounding_sensitive_count",
            "no_evaluable_counterfactual_window_count",
            "empty_stratum",
        ],
        [],
    )
    _write_csv(
        _ranking_bundle_dir(analysis_dir) / "ranking_block_reasons.csv",
        [
            "replay_window_id",
            "analysis_track",
            "regime",
            "horizon_months",
            "device_stratum",
            "ranking_case_status",
        ],
        [],
    )
    _write_ranking_bundle_provenance(freeze_dir, _ranking_bundle_dir(analysis_dir))
    assemble_paper2_acceptance_input(
        analysis_bundle=_analysis_bundle_dir(analysis_dir),
        ranking_bundle=_ranking_bundle_dir(analysis_dir),
        synthetic_recovery_bundle=_synthetic_recovery_bundle_dir(analysis_dir),
        output_root=analysis_dir,
        force_overwrite=True,
    )
    snapshot = _build_snapshot(freeze_dir, analysis_dir)

    row = next(
        item
        for item in snapshot.rows
        if item.metric == "ranking_stability"
        and item.track == "primary_D"
        and item.regime == "D"
        and item.horizon_months == 12
        and item.device_stratum == "same_device"
    )
    assert row.evidence_state == "not_run"
    assert row.status == "blocked_pending_governance"


def test_acceptance_snapshot_marks_missing_provenance_as_insufficient_evidence(tmp_path) -> None:
    freeze_dir, analysis_dir = _fixture_dirs(tmp_path)
    (_ranking_bundle_dir(analysis_dir) / "artifact_bundle_provenance.json").unlink()
    snapshot = _build_snapshot(freeze_dir, analysis_dir)

    row = next(
        item
        for item in snapshot.rows
        if item.metric == "ranking_stability"
        and item.track == "primary_D"
        and item.regime == "D"
        and item.horizon_months == 12
        and item.device_stratum == "same_device"
    )
    assert row.evidence_state == "insufficient_evidence"
    assert "provenance_file_not_found" in row.artifact_summary
    assert row.status == "blocked_pending_governance"


def test_acceptance_snapshot_marks_missing_lineage_manifest_as_insufficient_evidence(tmp_path) -> None:
    freeze_dir, analysis_dir = _fixture_dirs(tmp_path)
    (analysis_dir / "paper2_acceptance_lineage_manifest.json").unlink()
    snapshot = _build_snapshot(freeze_dir, analysis_dir)

    row = next(
        item
        for item in snapshot.rows
        if item.metric == "parameter_recovery_error"
        and item.track == "primary_D"
        and item.regime == "D"
        and item.horizon_months == 12
        and item.device_stratum == "same_device"
    )
    assert row.evidence_state == "insufficient_evidence"
    assert "lineage_validation=insufficient_evidence" in row.artifact_summary
    assert row.status == "blocked_pending_governance"
