from __future__ import annotations

from pathlib import Path

from myopia_twin.io.patient_loader import normalize_patient_payload
from myopia_twin.io.pilot_bundle_builder import build_patient_longitudinal_bundle
from myopia_twin.io.regime_classifier import classify_patient_regimes
from myopia_twin.paper2.strata import build_horizon_cells


def _example_bundle() -> Path:
    return Path(__file__).resolve().parents[1] / "examples" / "raw_pilot_bundle_example"


def test_build_horizon_cells_preserves_empty_horizons_and_expected_strata() -> None:
    outputs = build_patient_longitudinal_bundle(_example_bundle())
    record = normalize_patient_payload(outputs.patient_longitudinal)
    classification = classify_patient_regimes(record)

    cells = build_horizon_cells(record, classification)

    assert len(cells) == 6
    horizons = {(cell.eye, cell.horizon_months) for cell in cells}
    assert horizons == {
        ("OD", 12),
        ("OD", 24),
        ("OD", 36),
        ("OS", 12),
        ("OS", 24),
        ("OS", 36),
    }

    od_12m = next(cell for cell in cells if cell.eye == "OD" and cell.horizon_months == 12)
    assert od_12m.regime == "D"
    assert od_12m.available is False
    assert od_12m.device_stratum == "same_device"
    assert od_12m.cycloplegia_stratum == "noncanonical"
    assert od_12m.ortho_k_stratum == "ortho_k_blocked_from_unlock"
    assert od_12m.fit_supported is False
    assert od_12m.unsupported_reason == "cycloplegia_incomplete"
    assert od_12m.source_visit_indices == (0, 1, 2)


def test_build_horizon_cells_marks_mixed_unharmonized_when_device_history_requires_it() -> None:
    outputs = build_patient_longitudinal_bundle(_example_bundle())
    patient_payload = outputs.patient_longitudinal
    patient_payload["visits"][1]["device_metadata"][0]["harmonization_status"] = "mixed_unharmonized"

    record = normalize_patient_payload(patient_payload)
    classification = classify_patient_regimes(record)
    cells = build_horizon_cells(record, classification)

    od_12m = next(cell for cell in cells if cell.eye == "OD" and cell.horizon_months == 12)
    assert od_12m.device_stratum == "mixed_unharmonized"
