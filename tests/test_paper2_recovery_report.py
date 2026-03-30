from __future__ import annotations

from myopia_twin.analysis.parameter_recovery import run_parameter_recovery_analysis
from myopia_twin.paper2.replay_design import build_replay_design
from myopia_twin.paper2.synthetic_replay import generate_synthetic_replay
from myopia_twin.report.paper2_recovery_report import build_paper2_recovery_report

from tests.paper2_cohort_fixture import make_recovery_cohort_freeze


def test_recovery_report_is_explicitly_research_only_and_unapproved(tmp_path) -> None:
    freeze_dir = make_recovery_cohort_freeze(tmp_path, freeze_label="recovery-report-demo")
    design = build_replay_design(cohort_freeze_dir=freeze_dir)
    output_dir = tmp_path / "analysis"
    design.write_output_dir(output_dir)
    synthetic = generate_synthetic_replay(replay_design=design, output_dir=output_dir, replicates=1, seed=3)
    synthetic.write_output_dir(output_dir)
    result_rows, table_rows, block_rows = run_parameter_recovery_analysis(synthetic_output_dir=output_dir)

    report = build_paper2_recovery_report(
        cohort_freeze_identifier="recovery-report-demo",
        replay_design_manifest=design.replay_design_manifest,
        synthetic_truth_manifest=synthetic.synthetic_truth_manifest,
        synthetic_recovery_rows=list(result_rows),
        parameter_recovery_rows=list(table_rows),
        recovery_block_rows=list(block_rows),
    )

    assert "research_use_only_not_validated_for_care" in report
    assert "real_fitted_parameters_are_never_used_as_truth" in report
    assert "no_threshold_is_modified_or_approved_by_this_report" in report
    assert "same_device and harmonized_device remain separated throughout." in report
    assert "primary_D and sensitivity_only remain separated throughout." in report
    assert "cohort_freeze_identifier: `recovery-report-demo`" in report
    assert f"replay_design_identifier: `{design.design_identifier}`" in report
