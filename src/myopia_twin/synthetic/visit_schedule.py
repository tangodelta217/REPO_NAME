from __future__ import annotations

from dataclasses import dataclass
from random import Random

from myopia_twin.synthetic.priors import SyntheticRegime


@dataclass(frozen=True)
class ObservedVisitSpec:
    visit_index: int
    month_index: int
    regime: SyntheticRegime
    axial_length_observed: bool
    spherical_equivalent_observed: bool
    keratometry_observed: bool
    treatment_recorded: bool

    def to_json_dict(self) -> dict[str, object]:
        return {
            "axial_length_observed": self.axial_length_observed,
            "keratometry_observed": self.keratometry_observed,
            "month_index": self.month_index,
            "regime": self.regime,
            "spherical_equivalent_observed": self.spherical_equivalent_observed,
            "treatment_recorded": self.treatment_recorded,
            "visit_index": self.visit_index,
        }


def _schedule_library(total_months: int) -> dict[SyntheticRegime, tuple[tuple[int, ...], ...]]:
    terminal = total_months
    return {
        "A": ((0, 12, terminal), (0, 6, 18, terminal)),
        "B": ((0, 6, 12, terminal), (0, 9, 18, terminal)),
        "C": ((0, 6, 12, 24, terminal), (0, 6, 18, 24, terminal)),
        "D": ((0, 3, 6, 12, 24, terminal), (0, 6, 12, 18, 24, terminal)),
    }


def generate_visit_schedule(
    *,
    rng: Random,
    regime: SyntheticRegime,
    total_months: int,
    scenario_name: str,
) -> tuple[ObservedVisitSpec, ...]:
    templates = _schedule_library(total_months)[regime]
    month_offsets = list(templates[rng.randrange(len(templates))])
    if scenario_name in {"ortho_k_recent_washout", "stabilized_post_ortho_k", "cessation_stress_test"} and 18 not in month_offsets:
        month_offsets.append(18)
    month_offsets = sorted(set(offset for offset in month_offsets if 0 <= offset <= total_months))

    schedule: list[ObservedVisitSpec] = []
    for visit_index, month_index in enumerate(month_offsets):
        schedule.append(
            ObservedVisitSpec(
                visit_index=visit_index,
                month_index=month_index,
                regime=regime,
                axial_length_observed=regime in {"C", "D"},
                spherical_equivalent_observed=True,
                keratometry_observed=regime in {"B", "D"} or scenario_name.startswith("ortho_k") or scenario_name == "stabilized_post_ortho_k",
                treatment_recorded=regime == "D",
            )
        )
    return tuple(schedule)
