from __future__ import annotations

from dataclasses import asdict, dataclass
import json
from pathlib import Path

from myopia_twin.model.minimal import (
    ChildParameterBox,
    ChildParams,
    PopulationParams,
    ReferenceCurves,
    synthetic_child_parameter_box,
    synthetic_population_params,
    synthetic_reference_curves,
)


@dataclass(frozen=True)
class FrozenPopulationLayer:
    """Versioned population-layer freeze for Paper 2 and MVP inference.

    The layer separates:
    1. nominal operating-point values used by code and synthetic simulation;
    2. admissible boxes used by constrained inference;
    3. alternative treatment signatures used for sensitivity analysis.
    """

    version: str
    scope: str
    reference: ReferenceCurves
    nominal_population: PopulationParams
    child_parameter_box: ChildParameterBox
    beta_C_sensitivity_library: dict[str, tuple[float, float, float, float, float]]
    notes: tuple[str, ...]

    def to_json_dict(self) -> dict[str, object]:
        return {
            "version": self.version,
            "scope": self.scope,
            "reference": asdict(self.reference),
            "nominal_population": asdict(self.nominal_population),
            "child_parameter_box": asdict(self.child_parameter_box),
            "beta_C_sensitivity_library": self.beta_C_sensitivity_library,
            "notes": list(self.notes),
        }

    def write_json(self, path: str | Path) -> None:
        target = Path(path)
        target.write_text(json.dumps(self.to_json_dict(), indent=2, ensure_ascii=False) + "\n")



def nominal_population_params_v1() -> PopulationParams:
    """Nominal population operating point for v1.

    This is a design-frozen prior set for software, not a validated normative
    clinical distribution.
    """

    return synthetic_population_params()



def nominal_child_params_v1(age0_years: float = 8.0) -> ChildParams:
    """Nominal child operating point for synthetic studies."""

    return ChildParams(
        mu0_mm_per_month=0.025,
        q_eff_per_month=0.20,
        response_gain_mm_per_month=0.010,
        age0_years=age0_years,
    )



def frozen_population_layer_v1() -> FrozenPopulationLayer:
    """Return the canonical frozen population layer for v1."""

    sensitivity_library = {
        "class_agnostic_default": (1.00, 1.00, 1.00, 1.00, 0.25),
        "weak_ranked_structural": (1.00, 0.90, 0.95, 0.95, 0.25),
        "no_environment_effect": (1.00, 1.00, 1.00, 1.00, 0.00),
    }
    return FrozenPopulationLayer(
        version="population-v1",
        scope="Typical pediatric axial myopia, ages 6-15, deterministic core.",
        reference=synthetic_reference_curves(),
        nominal_population=nominal_population_params_v1(),
        child_parameter_box=synthetic_child_parameter_box(),
        beta_C_sensitivity_library=sensitivity_library,
        notes=(
            "beta_C_signature is dimensionless and relative; absolute structural response is child-specific.",
            "beta_N_signature marks direct optical / corneal nuisance channels; orthokeratology is nonzero by design.",
            "The layer is frozen for Paper 2 synthetic studies and MVP constrained inference, not for external clinical validation.",
        ),
    )
