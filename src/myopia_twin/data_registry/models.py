from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

AccessType = Literal["open", "on_request", "collaboration", "unknown"]
AvailabilityFlag = Literal["yes", "no", "partial", "unknown"]
LongitudinalityType = Literal[
    "longitudinal",
    "cross_sectional",
    "planned_longitudinal",
    "derived_summary",
    "unknown",
]
UtilityRating = Literal["high", "medium", "low", "no"]
AdapterStatus = Literal["placeholder_ready", "not_applicable", "target_only"]
SchemaStatus = Literal["placeholder_ready", "not_applicable", "target_only"]

ACCESS_TYPES: tuple[AccessType, ...] = ("open", "on_request", "collaboration", "unknown")
AVAILABILITY_FLAGS: tuple[AvailabilityFlag, ...] = ("yes", "no", "partial", "unknown")
LONGITUDINALITY_TYPES: tuple[LongitudinalityType, ...] = (
    "longitudinal",
    "cross_sectional",
    "planned_longitudinal",
    "derived_summary",
    "unknown",
)
UTILITY_RATINGS: tuple[UtilityRating, ...] = ("high", "medium", "low", "no")
ADAPTER_STATUSES: tuple[AdapterStatus, ...] = ("placeholder_ready", "not_applicable", "target_only")
SCHEMA_STATUSES: tuple[SchemaStatus, ...] = ("placeholder_ready", "not_applicable", "target_only")


@dataclass(frozen=True)
class DatasetUtilityProfile:
    priors: UtilityRating
    treatment_benchmarking: UtilityRating
    onset_premyopia: UtilityRating
    multimodal_restriction: UtilityRating
    external_validation: UtilityRating

    @classmethod
    def from_dict(cls, payload: dict[str, object]) -> "DatasetUtilityProfile":
        return cls(
            priors=str(payload["priors"]),  # type: ignore[arg-type]
            treatment_benchmarking=str(payload["treatment_benchmarking"]),  # type: ignore[arg-type]
            onset_premyopia=str(payload["onset_premyopia"]),  # type: ignore[arg-type]
            multimodal_restriction=str(payload["multimodal_restriction"]),  # type: ignore[arg-type]
            external_validation=str(payload["external_validation"]),  # type: ignore[arg-type]
        )

    def to_json_dict(self) -> dict[str, object]:
        return {
            "priors": self.priors,
            "treatment_benchmarking": self.treatment_benchmarking,
            "onset_premyopia": self.onset_premyopia,
            "multimodal_restriction": self.multimodal_restriction,
            "external_validation": self.external_validation,
        }


@dataclass(frozen=True)
class OpenDatasetContract:
    adapter_placeholder_module: str | None
    schema_placeholder_path: str | None
    adapter_status: AdapterStatus
    schema_status: SchemaStatus

    @classmethod
    def from_dict(cls, payload: dict[str, object] | None) -> "OpenDatasetContract":
        if payload is None:
            return cls(
                adapter_placeholder_module=None,
                schema_placeholder_path=None,
                adapter_status="not_applicable",
                schema_status="not_applicable",
            )
        return cls(
            adapter_placeholder_module=(
                None if payload.get("adapter_placeholder_module") is None else str(payload["adapter_placeholder_module"])
            ),
            schema_placeholder_path=(
                None if payload.get("schema_placeholder_path") is None else str(payload["schema_placeholder_path"])
            ),
            adapter_status=str(payload.get("adapter_status", "not_applicable")),  # type: ignore[arg-type]
            schema_status=str(payload.get("schema_status", "not_applicable")),  # type: ignore[arg-type]
        )

    def to_json_dict(self) -> dict[str, object]:
        return {
            "adapter_placeholder_module": self.adapter_placeholder_module,
            "adapter_status": self.adapter_status,
            "schema_placeholder_path": self.schema_placeholder_path,
            "schema_status": self.schema_status,
        }


@dataclass(frozen=True)
class DatasetAdapterContract:
    adapter_placeholder_module: str | None
    schema_placeholder_path: str | None
    ingestion_doc_path: str | None
    adapter_status: AdapterStatus
    schema_status: SchemaStatus

    @classmethod
    def from_dict(cls, payload: dict[str, object] | None) -> "DatasetAdapterContract":
        if payload is None:
            return cls(
                adapter_placeholder_module=None,
                schema_placeholder_path=None,
                ingestion_doc_path=None,
                adapter_status="target_only",
                schema_status="target_only",
            )
        return cls(
            adapter_placeholder_module=(
                None if payload.get("adapter_placeholder_module") is None else str(payload["adapter_placeholder_module"])
            ),
            schema_placeholder_path=(
                None if payload.get("schema_placeholder_path") is None else str(payload["schema_placeholder_path"])
            ),
            ingestion_doc_path=(
                None if payload.get("ingestion_doc_path") is None else str(payload["ingestion_doc_path"])
            ),
            adapter_status=str(payload.get("adapter_status", "target_only")),  # type: ignore[arg-type]
            schema_status=str(payload.get("schema_status", "target_only")),  # type: ignore[arg-type]
        )

    def to_json_dict(self) -> dict[str, object]:
        return {
            "adapter_placeholder_module": self.adapter_placeholder_module,
            "schema_placeholder_path": self.schema_placeholder_path,
            "ingestion_doc_path": self.ingestion_doc_path,
            "adapter_status": self.adapter_status,
            "schema_status": self.schema_status,
        }


@dataclass(frozen=True)
class DatasetRegistryEntry:
    dataset_id: str
    display_name: str
    aliases: tuple[str, ...]
    access_type: AccessType
    population: str
    longitudinality: LongitudinalityType
    axial_length: AvailabilityFlag
    cycloplegic_ser: AvailabilityFlag
    keratometry_or_corneal_data: AvailabilityFlag
    treatment_provenance: AvailabilityFlag
    multimodal_imaging: AvailabilityFlag
    country_or_site: str
    utility: DatasetUtilityProfile
    curation_notes: str
    source_urls: tuple[str, ...]
    adapter_contract: DatasetAdapterContract
    open_dataset_contract: OpenDatasetContract

    @classmethod
    def from_dict(cls, payload: dict[str, object]) -> "DatasetRegistryEntry":
        return cls(
            dataset_id=str(payload["dataset_id"]),
            display_name=str(payload["display_name"]),
            aliases=tuple(str(item) for item in payload.get("aliases", ())),
            access_type=str(payload["access_type"]),  # type: ignore[arg-type]
            population=str(payload["population"]),
            longitudinality=str(payload["longitudinality"]),  # type: ignore[arg-type]
            axial_length=str(payload["axial_length"]),  # type: ignore[arg-type]
            cycloplegic_ser=str(payload["cycloplegic_ser"]),  # type: ignore[arg-type]
            keratometry_or_corneal_data=str(payload["keratometry_or_corneal_data"]),  # type: ignore[arg-type]
            treatment_provenance=str(payload["treatment_provenance"]),  # type: ignore[arg-type]
            multimodal_imaging=str(payload["multimodal_imaging"]),  # type: ignore[arg-type]
            country_or_site=str(payload["country_or_site"]),
            utility=DatasetUtilityProfile.from_dict(payload["utility"]),  # type: ignore[arg-type]
            curation_notes=str(payload["curation_notes"]),
            source_urls=tuple(str(item) for item in payload.get("source_urls", ())),
            adapter_contract=DatasetAdapterContract.from_dict(
                payload.get("adapter_contract")  # type: ignore[arg-type]
            ),
            open_dataset_contract=OpenDatasetContract.from_dict(
                payload.get("open_dataset_contract")  # type: ignore[arg-type]
            ),
        )

    def to_json_dict(self) -> dict[str, object]:
        return {
            "dataset_id": self.dataset_id,
            "display_name": self.display_name,
            "aliases": list(self.aliases),
            "access_type": self.access_type,
            "population": self.population,
            "longitudinality": self.longitudinality,
            "axial_length": self.axial_length,
            "cycloplegic_ser": self.cycloplegic_ser,
            "keratometry_or_corneal_data": self.keratometry_or_corneal_data,
            "treatment_provenance": self.treatment_provenance,
            "multimodal_imaging": self.multimodal_imaging,
            "country_or_site": self.country_or_site,
            "utility": self.utility.to_json_dict(),
            "curation_notes": self.curation_notes,
            "source_urls": list(self.source_urls),
            "adapter_contract": self.adapter_contract.to_json_dict(),
            "open_dataset_contract": self.open_dataset_contract.to_json_dict(),
        }


@dataclass(frozen=True)
class DatasetRegistry:
    registry_version: str
    curated_on: str
    notes: tuple[str, ...]
    entries: tuple[DatasetRegistryEntry, ...]

    @classmethod
    def from_dict(cls, payload: dict[str, object]) -> "DatasetRegistry":
        return cls(
            registry_version=str(payload["registry_version"]),
            curated_on=str(payload["curated_on"]),
            notes=tuple(str(item) for item in payload.get("notes", ())),
            entries=tuple(
                DatasetRegistryEntry.from_dict(item)
                for item in payload.get("entries", ())  # type: ignore[arg-type]
            ),
        )

    def entry_by_id(self, dataset_id: str) -> DatasetRegistryEntry:
        for entry in self.entries:
            if entry.dataset_id == dataset_id:
                return entry
        raise KeyError(f"unknown dataset_id: {dataset_id}")

    def to_json_dict(self) -> dict[str, object]:
        return {
            "registry_version": self.registry_version,
            "curated_on": self.curated_on,
            "notes": list(self.notes),
            "entries": [entry.to_json_dict() for entry in self.entries],
        }
