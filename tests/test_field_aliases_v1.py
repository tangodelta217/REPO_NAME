from __future__ import annotations

import json
from pathlib import Path

from myopia_twin.inference.constrained_fit import fit_constrained_eye
from myopia_twin.io.field_aliases import canonical_name, deprecated_aliases, load_field_aliases_config
from myopia_twin.io.patient_loader import load_patient_record
from myopia_twin.io.regime_classifier import classify_patient_regimes
from myopia_twin.report.fit_report import build_fit_report


ROOT = Path(__file__).resolve().parents[1]


def test_field_aliases_config_is_complete_and_linked() -> None:
    config = load_field_aliases_config()

    assert config["contract_version"] == "field-aliases-v1"
    assert (ROOT / config["policy_doc"]).exists()
    assert (ROOT / config["adr_doc"]).exists()

    parameter_aliases = config["aliases_by_scope"]["parameter_names"]
    assert parameter_aliases["xi"]["deprecated_aliases"] == ["response_gain_mm_per_month"]
    assert parameter_aliases["kappa_N"]["deprecated_aliases"] == ["optical_nuisance_scale_D"]
    assert parameter_aliases["beta_C"]["deprecated_aliases"] == ["beta_C_signature"]
    assert parameter_aliases["beta_N"]["deprecated_aliases"] == ["beta_N_signature"]

    assert canonical_name("parameter_names", "response_gain_mm_per_month") == "xi"
    assert canonical_name("parameter_names", "optical_nuisance_scale_D") == "kappa_N"
    assert deprecated_aliases("parameter_names", "beta_C") == ("beta_C_signature",)


def test_fit_report_exposes_canonical_parameter_names_with_deprecated_aliases() -> None:
    record = load_patient_record("examples/patient_longitudinal_minimal.json")
    classification = classify_patient_regimes(record)
    eye_classification = classification.eyes[0]
    history = record.eye_history(eye_classification.eye)
    fit_result = fit_constrained_eye(
        regime=eye_classification.regime,
        visits=tuple(item.to_constrained_fit_visit() for item in history),
        coarse_grid_points=5,
        refine_grid_points=5,
    )

    report = build_fit_report(
        patient_id=record.patient_id,
        eye=eye_classification.eye,
        observed_history=history,
        classification=eye_classification,
        fit_result=fit_result,
    )

    parameter_entries = {
        entry["name"]: entry
        for group in report["parameter_status"].values()
        for entry in group
    }

    assert "xi" in parameter_entries
    assert parameter_entries["xi"]["deprecated_aliases"] == ["response_gain_mm_per_month"]
    assert parameter_entries["kappa_N"]["deprecated_aliases"] == ["optical_nuisance_scale_D"]
    assert parameter_entries["beta_C"]["deprecated_aliases"] == ["beta_C_signature"]
    assert parameter_entries["beta_N"]["deprecated_aliases"] == ["beta_N_signature"]
    assert "response_gain_mm_per_month" not in parameter_entries


def test_field_alias_config_file_is_valid_json() -> None:
    payload = json.loads((ROOT / "config" / "field_aliases_v1.json").read_text(encoding="utf-8"))
    assert payload["contract_version"] == "field-aliases-v1"
