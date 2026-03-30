from __future__ import annotations

from myopia_twin.inference.constrained_fit import ConstrainedFitResult
from myopia_twin.inference.set_valued import SetValuedFitResult
from myopia_twin.io.patient_loader import NormalizedEyeVisit
from myopia_twin.io.regime_classifier import EyeRegimeClassification
from myopia_twin.reporting.output_contract import build_counterfactual_output_contract
from myopia_twin.reporting.render_markdown import render_counterfactual_output_markdown


def build_counterfactual_report(
    patient_id: str,
    eye: str,
    observed_history: tuple[NormalizedEyeVisit, ...],
    classification: EyeRegimeClassification,
    fit_result: ConstrainedFitResult | None,
    beta_c_library_key: str = "class_agnostic_default",
    horizon_months: int = 12,
    set_valued_fit_result: SetValuedFitResult | None = None,
    admissible_objective_gap_ratio: float = 0.05,
) -> dict[str, object]:
    """Deprecated compatibility shim to the canonical reporting/output contract."""

    return build_counterfactual_output_contract(
        patient_id=patient_id,
        eye=eye,
        observed_history=observed_history,
        classification=classification,
        fit_result=fit_result,
        beta_c_library_key=beta_c_library_key,
        horizon_months=horizon_months,
        set_valued_fit_result=set_valued_fit_result,
        admissible_objective_gap_ratio=admissible_objective_gap_ratio,
    )


def render_counterfactual_report_markdown(report: dict[str, object]) -> str:
    return render_counterfactual_output_markdown(report)
