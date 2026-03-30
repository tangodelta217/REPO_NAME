from __future__ import annotations

from dataclasses import dataclass
from typing import Literal, Optional

EyeLabel = Literal["OD", "OS"]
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
class VisitEyeMeasurement:
    eye: EyeLabel
    spherical_equivalent_cycloplegic_D: float
    axial_length_mm: Optional[float] = None
    cycloplegia_flag: Optional[bool] = True
    keratometry_D: Optional[float] = None


@dataclass(frozen=True)
class TreatmentStatus:
    treatment_class: TreatmentClass = "observation"
    atropine_concentration_percent: Optional[float] = None
    adherence_band: Literal["low", "medium", "high", "unknown"] = "unknown"
    outdoor_hours_per_day: Optional[float] = None
    nearwork_hours_per_day: Optional[float] = None


@dataclass(frozen=True)
class PatientProfile:
    patient_id: str
    sex: Literal["female", "male", "other", "unknown"]
    age_years: float
    parental_myopia_count: int = 0
    ethnicity_bucket: Optional[str] = None
