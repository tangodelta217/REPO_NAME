from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

TreatmentClass = Literal[
    "observation",
    "atropine",
    "myopia_control_spectacles",
    "multifocal_soft_cl",
    "orthokeratology",
    "combination",
    "unknown",
]


@dataclass(frozen=True)
class ControlInput:
    """Control variables applied during one simulation step."""

    treatment_class: TreatmentClass = "observation"
    atropine_concentration_percent: float = 0.0
    adherence: float = 1.0
    outdoor_hours_per_day: float = 2.0
    nearwork_hours_per_day: float = 2.0
