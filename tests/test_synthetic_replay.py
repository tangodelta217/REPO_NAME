from __future__ import annotations

import json
from pathlib import Path

from myopia_twin.paper2.replay_design import build_replay_design
from myopia_twin.paper2.synthetic_replay import generate_synthetic_replay

from tests.paper2_cohort_fixture import make_recovery_cohort_freeze


def _normalize_index_rows(rows: tuple[dict[str, object], ...]) -> list[dict[str, object]]:
    normalized = []
    for row in rows:
        normalized.append(
            {
                key: value
                for key, value in row.items()
                if key not in {"patient_longitudinal_json", "truth_json"}
            }
        )
    return normalized


def _load_json(path: str | Path) -> dict[str, object]:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def test_synthetic_replay_is_deterministic_and_truth_manifest_is_explicit(tmp_path) -> None:
    freeze_dir = make_recovery_cohort_freeze(tmp_path)
    design = build_replay_design(cohort_freeze_dir=freeze_dir)

    out_a = tmp_path / "out-a"
    out_b = tmp_path / "out-b"
    synth_a = generate_synthetic_replay(replay_design=design, output_dir=out_a, replicates=2, seed=7)
    synth_b = generate_synthetic_replay(replay_design=design, output_dir=out_b, replicates=2, seed=7)
    synth_a.write_output_dir(out_a)
    synth_b.write_output_dir(out_b)

    assert synth_a.synthetic_truth_manifest == synth_b.synthetic_truth_manifest
    assert synth_a.synthetic_generation_log_rows == synth_b.synthetic_generation_log_rows
    assert _normalize_index_rows(synth_a.synthetic_patient_index_rows) == _normalize_index_rows(
        synth_b.synthetic_patient_index_rows
    )
    assert (
        synth_a.synthetic_truth_manifest["truth_generation_assumptions"]["real_fits_never_used_as_truth"] is True
    )
    assert len(synth_a.synthetic_patient_index_rows) == len(design.templates) * 2

    for row_a, row_b in zip(synth_a.synthetic_patient_index_rows, synth_b.synthetic_patient_index_rows, strict=True):
        patient_a = _load_json(str(row_a["patient_longitudinal_json"]))
        patient_b = _load_json(str(row_b["patient_longitudinal_json"]))
        truth_a = _load_json(str(row_a["truth_json"]))
        truth_b = _load_json(str(row_b["truth_json"]))
        assert patient_a == patient_b
        assert truth_a == truth_b
        assert patient_a["patient_id"] == row_a["synthetic_patient_id"]
        assert truth_a["warning"] == "real_fitted_parameters_are_not_used_as_truth"
