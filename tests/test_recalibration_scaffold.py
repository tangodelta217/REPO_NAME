from __future__ import annotations

from pathlib import Path

from myopia_twin.population.recalibration_scaffold import (
    DEFAULT_RECALIBRATION_TEMPLATE_PATH,
    build_recalibration_report_placeholder,
    evaluate_recalibration_scaffold,
    load_recalibration_scaffold,
    load_recalibration_scaffold_payload,
)


def test_recalibration_template_loads_and_references_current_freeze() -> None:
    payload = load_recalibration_scaffold_payload()
    config = load_recalibration_scaffold()

    assert DEFAULT_RECALIBRATION_TEMPLATE_PATH.exists()
    assert payload["frozen_population_version"] == "population-v1"
    assert config.frozen_population_version == "population-v1"
    assert Path(config.frozen_population_path).exists()
    assert Path(config.frozen_population_lineage_path).exists()
    assert config.canonicality_filters.minimum_interpretable_visits_per_subject == 2
    assert config.canonicality_filters.preferred_interpretable_visits_per_subject == 3


def test_recalibration_scaffold_default_template_is_dry_run_only() -> None:
    assessment = evaluate_recalibration_scaffold(load_recalibration_scaffold())

    assert assessment.workflow_status == "dry_run_only"
    assert "site_device_qualification_not_closed" in assessment.blocked_by
    assert "local_device_inventory_not_resolved" in assessment.blocked_by
    assert "yaml_template_loadable" in assessment.already_operational
    assert assessment.recalibration_report_placeholder["workflow_status"] == "dry_run_only"


def test_recalibration_scaffold_detects_not_enough_data_even_with_prerequisites_closed() -> None:
    config = load_recalibration_scaffold()
    config = type(config)(
        **{
            **config.__dict__,
            "site_artifacts": type(config.site_artifacts)(
                site_device_qualification_closed=True,
                device_harmonization_policy_closed=True,
                pilot_site_starter_packet_closed=True,
                local_device_inventory_resolved=True,
                no_numeric_cross_device_correction_required=True,
            ),
            "data_readiness": type(config.data_readiness)(
                real_deidentified_dataset_attached=True,
                dataset_manifest_path="data/local/placeholder_manifest.json",
                declared_subject_count=3,
                declared_canonical_subject_count=1,
                minimum_interpretable_visits_observed=1,
                notes="Insufficient canonical coverage.",
            ),
        }
    )

    assessment = evaluate_recalibration_scaffold(config)

    assert assessment.workflow_status == "not_enough_data"
    assert assessment.prerequisites_satisfied
    assert assessment.recalibration_report_placeholder["workflow_status"] == "not_enough_data"


def test_recalibration_scaffold_can_report_ready_without_changing_priors() -> None:
    config = load_recalibration_scaffold()
    config = type(config)(
        **{
            **config.__dict__,
            "site_artifacts": type(config.site_artifacts)(
                site_device_qualification_closed=True,
                device_harmonization_policy_closed=True,
                pilot_site_starter_packet_closed=True,
                local_device_inventory_resolved=True,
                no_numeric_cross_device_correction_required=True,
            ),
            "data_readiness": type(config.data_readiness)(
                real_deidentified_dataset_attached=True,
                dataset_manifest_path="data/local/placeholder_manifest.json",
                declared_subject_count=12,
                declared_canonical_subject_count=10,
                minimum_interpretable_visits_observed=3,
                notes="Placeholder readiness scenario only.",
            ),
        }
    )

    assessment = evaluate_recalibration_scaffold(config)

    assert assessment.workflow_status == "ready_for_recalibration"
    assert assessment.prerequisites_satisfied
    assert "reference.L_em_family" in assessment.candidate_families_first_wave
    assert "nominal_population.beta_C_signature" in assessment.families_explicitly_not_first_wave
    assert "clinical_readiness" in assessment.prohibited_claims


def test_recalibration_report_placeholder_stays_planning_only() -> None:
    config = load_recalibration_scaffold()

    placeholder = build_recalibration_report_placeholder(
        config,
        workflow_status="dry_run_only",
        blocked_by=("site_device_qualification_not_closed",),
    )

    assert placeholder["contract_version"] == "recalibration-report-placeholder-v1"
    assert placeholder["workflow_status"] == "dry_run_only"
    assert "no population prior was recalibrated" in placeholder["notes"][0]
