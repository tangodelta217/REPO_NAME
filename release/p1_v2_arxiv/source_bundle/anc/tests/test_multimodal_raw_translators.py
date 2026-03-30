from __future__ import annotations

import json
from pathlib import Path

import pytest

from myopia_twin.inference.profile_boxes import FeasibleBoxes, ParameterInterval
from myopia_twin.multimodal import (
    available_multimodal_raw_translators,
    apply_multimodal_restrictions,
    build_multimodal_risk_heads,
    get_multimodal_raw_translator,
    translate_multimodal_raw_sidecar,
)


_REPO_ROOT = Path(__file__).resolve().parents[1]
_EXAMPLES_DIR = _REPO_ROOT / "examples" / "multimodal_raw_sidecars"


def _base_boxes() -> FeasibleBoxes:
    return FeasibleBoxes(
        mu0_mm_per_month=ParameterInterval(lower=0.01, upper=0.04),
        q_eff_per_month=ParameterInterval(lower=0.10, upper=0.50),
        response_gain_mm_per_month=ParameterInterval(lower=0.00, upper=0.02),
        profile_class="envelope",
        mu0_width_ratio=0.666667,
        q_eff_width_ratio=0.689655,
        response_gain_width_ratio=0.666667,
        contraction_threshold_ratio=0.25,
        min_profile_gap_ratio=0.001,
        objective_gap_ratio=0.05,
    )


def _load_example(name: str) -> dict[str, object]:
    return json.loads((_EXAMPLES_DIR / name).read_text(encoding="utf-8"))


def test_registry_exposes_authorized_translators_and_lookup() -> None:
    assert available_multimodal_raw_translators() == (
        "summarized_choroid_oct_v1",
        "summarized_posterior_contour_v1",
    )
    assert get_multimodal_raw_translator("summarized_choroid_oct_v1")
    with pytest.raises(KeyError):
        get_multimodal_raw_translator("unknown_translator")


def test_summarized_choroid_translator_generates_research_only_hints_without_parameter_inference_claim() -> None:
    example = _load_example("summarized_choroid_sidecar_example.json")
    result = translate_multimodal_raw_sidecar(
        str(example["translator_id"]),
        dict(example["payload"]),
    )

    assert result.status == "supported"
    assert result.research_only is True
    assert result.non_causal is True
    assert result.translator_id == "summarized_choroid_oct_v1"
    assert result.canonicality_status_hint == "unchanged"
    assert [hint.parameter_name for hint in result.restriction_hints] == [
        "mu0_mm_per_month",
        "q_eff_per_month",
    ]
    assert "research_only_raw_translator_output" in result.disclaimers
    assert "translator_outputs_explicit_hints_not_fitted_core_parameters" in result.disclaimers
    assert result.risk_head_input_bundle.provided_modalities() == ("choroid_cvi",)

    restriction_result = apply_multimodal_restrictions(_base_boxes(), result.translated_bundle)
    assert restriction_result.status == "supported"
    assert restriction_result.contracted_boxes is not None
    assert restriction_result.contracted_boxes.mu0_mm_per_month == ParameterInterval(0.015, 0.04)
    assert restriction_result.contracted_boxes.q_eff_per_month == ParameterInterval(0.15, 0.45)
    assert restriction_result.contracted_boxes.response_gain_mm_per_month == ParameterInterval(0.00, 0.02)

    risk_heads = build_multimodal_risk_heads(result.risk_head_input_bundle)
    assert risk_heads.overall_status == "supported"


def test_posterior_contour_translator_emits_canonicality_hints_and_risk_inputs_without_restriction_hints() -> None:
    example = _load_example("summarized_posterior_contour_sidecar_example.json")
    result = translate_multimodal_raw_sidecar(
        str(example["translator_id"]),
        dict(example["payload"]),
    )

    assert result.status == "supported"
    assert result.restriction_hints == ()
    assert result.canonicality_status_hint == "restricted"
    assert result.canonicality_hints == ("posterior_contour_requires_structural_claim_review",)
    assert result.risk_head_input_bundle.provided_modalities() == ("posterior_contour",)

    restriction_result = apply_multimodal_restrictions(_base_boxes(), result.translated_bundle)
    assert restriction_result.status == "supported"
    assert restriction_result.canonicality_status == "restricted"
    assert "posterior_contour_requires_structural_claim_review" in restriction_result.restriction_reasons

    risk_heads = build_multimodal_risk_heads(result.risk_head_input_bundle)
    contour_head = next(item for item in risk_heads.heads if item.head_name == "posterior_contour_risk")
    assert contour_head.risk_tier == "high"


def test_translator_registry_respects_governance_gate(monkeypatch: pytest.MonkeyPatch) -> None:
    from myopia_twin.multimodal import translator_registry as registry_module

    monkeypatch.setattr(
        registry_module,
        "multimodal_raw_translator_authorized",
        lambda: False,
    )
    example = _load_example("summarized_choroid_sidecar_example.json")

    with pytest.raises(RuntimeError):
        translate_multimodal_raw_sidecar(
            str(example["translator_id"]),
            dict(example["payload"]),
        )


def test_translator_examples_exist_and_stay_deidentified() -> None:
    for path in (
        _EXAMPLES_DIR / "summarized_choroid_sidecar_example.json",
        _EXAMPLES_DIR / "summarized_posterior_contour_sidecar_example.json",
    ):
        payload = json.loads(path.read_text(encoding="utf-8"))
        assert "translator_id" in payload
        assert "payload" in payload
        assert "patient_name" not in json.dumps(payload)
