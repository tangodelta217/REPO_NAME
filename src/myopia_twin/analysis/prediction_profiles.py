from __future__ import annotations

from dataclasses import dataclass

from myopia_twin.analysis.profile_likelihood import (
    ProfileSearchSettings,
    build_profile_search_result,
    classify_profile_shape,
)
from myopia_twin.inference.constrained_fit import ConstrainedFitVisit


@dataclass(frozen=True)
class PredictionProfile:
    horizon_months: int
    best_prediction_axial_length_mm: float
    lower_gap_ratio: float | None
    upper_gap_ratio: float | None
    classification: str
    evaluated_point_count: int

    def to_row(self) -> dict[str, object]:
        return {
            "best_prediction_axial_length_mm": round(self.best_prediction_axial_length_mm, 6),
            "classification": self.classification,
            "evaluated_point_count": self.evaluated_point_count,
            "horizon_months": self.horizon_months,
            "lower_gap_ratio": None if self.lower_gap_ratio is None else round(self.lower_gap_ratio, 6),
            "upper_gap_ratio": None if self.upper_gap_ratio is None else round(self.upper_gap_ratio, 6),
        }


def _prediction_gap_ratios(
    *,
    evaluations,
    horizon_months: int,
    best_objective: float,
) -> tuple[float, float | None, float | None, int]:
    grouped: dict[float, float] = {}
    for evaluation in evaluations:
        prediction = evaluation.al_forecast_mm_by_horizon[horizon_months]
        current = grouped.get(prediction)
        if current is None or evaluation.objective_value < current:
            grouped[prediction] = evaluation.objective_value
    ordered = sorted(grouped.items())
    best_prediction, _ = min(ordered, key=lambda item: item[1])
    scale = max(1.0, best_objective)
    lower_gaps = [(objective - best_objective) / scale for value, objective in ordered if value < best_prediction]
    upper_gaps = [(objective - best_objective) / scale for value, objective in ordered if value > best_prediction]
    return (
        best_prediction,
        (min(lower_gaps) if lower_gaps else None),
        (min(upper_gaps) if upper_gaps else None),
        len(ordered),
    )


def profile_al_prediction_horizons(
    *,
    regime: str,
    visits: tuple[ConstrainedFitVisit, ...],
    settings: ProfileSearchSettings,
) -> tuple[PredictionProfile, ...]:
    search = build_profile_search_result(regime=regime, visits=visits, settings=settings)
    profiles: list[PredictionProfile] = []
    for horizon_months in (12, 24, 36):
        best_prediction, lower_gap, upper_gap, point_count = _prediction_gap_ratios(
            evaluations=search.evaluations,
            horizon_months=horizon_months,
            best_objective=search.best_objective,
        )
        profiles.append(
            PredictionProfile(
                horizon_months=horizon_months,
                best_prediction_axial_length_mm=best_prediction,
                lower_gap_ratio=lower_gap,
                upper_gap_ratio=upper_gap,
                classification=classify_profile_shape(
                    lower_gap,
                    upper_gap,
                    flat_gap_ratio=search.flat_gap_ratio,
                ),
                evaluated_point_count=point_count,
            )
        )
    return tuple(profiles)
