from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class OpenDatasetAdapterPlaceholder:
    dataset_id: str
    contract_version: str
    record_kind: str
    notes: str
    canonical_field_map: dict[str, str]

    def to_json_dict(self) -> dict[str, object]:
        return {
            "canonical_field_map": dict(self.canonical_field_map),
            "contract_version": self.contract_version,
            "dataset_id": self.dataset_id,
            "notes": self.notes,
            "record_kind": self.record_kind,
        }


OPEN_DATASET_ADAPTERS: dict[str, OpenDatasetAdapterPlaceholder] = {
    "gtes_derived_open_physiological_growth": OpenDatasetAdapterPlaceholder(
        dataset_id="gtes_derived_open_physiological_growth",
        contract_version="external-adapter-placeholder-v1",
        record_kind="derived_growth_reference_row",
        notes=(
            "Placeholder adapter only. This contract is for an open derived physiology summary, "
            "not for protected participant-level GTES records."
        ),
        canonical_field_map={
            "age_years": "age_years",
            "sex": "sex",
            "region_ethnicity": "region_ethnicity",
            "emmetropic_axial_length_mm": "emmetropic_axial_length_mm",
            "emmetropic_axial_growth_rate_mm_per_year": "emmetropic_axial_growth_rate_mm_per_year",
            "corneal_radius_mm_assumed": "corneal_radius_mm_assumed",
            "spherical_equivalent_assumed_D": "spherical_equivalent_assumed_D",
        },
    )
}


def adapter_placeholder(dataset_id: str) -> OpenDatasetAdapterPlaceholder:
    return OPEN_DATASET_ADAPTERS[dataset_id]
