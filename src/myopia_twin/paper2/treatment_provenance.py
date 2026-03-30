from __future__ import annotations

import csv
from dataclasses import dataclass
import json
from pathlib import Path
from typing import Any

from myopia_twin.io.patient_loader import NormalizedEyeVisit, NormalizedPatientRecord, normalize_patient_payload
from myopia_twin.io.patient_schema import load_patient_payload


def _load_json(path: str | Path) -> dict[str, Any]:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def _load_csv(path: str | Path) -> list[dict[str, str]]:
    with Path(path).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


@dataclass(frozen=True)
class CohortPatientContext:
    patient_id: str
    site_id: str | None
    site_cluster_id: str
    freeze_scope: str
    patient_path: Path
    qc_summary_path: Path
    record: NormalizedPatientRecord
    qc_summary: dict[str, Any]


@dataclass(frozen=True)
class TreatmentEpisode:
    episode_id: str
    patient_id: str
    eye: str
    site_id: str | None
    site_cluster_id: str
    freeze_scope: str
    treatment_class: str
    exposure_start: str
    exposure_stop: str
    adherence_status: str
    adherence_evidence_source: str
    switch_event: bool
    washout_status: str
    contamination_status: str
    provenance_completeness_flag: bool
    reason_codes: tuple[str, ...]
    source_visit_indices: tuple[int, ...]
    source_visit_dates: tuple[str, ...]

    def to_json_dict(self) -> dict[str, object]:
        return {
            "adherence_evidence_source": self.adherence_evidence_source,
            "adherence_status": self.adherence_status,
            "contamination_status": self.contamination_status,
            "episode_id": self.episode_id,
            "exposure_start": self.exposure_start,
            "exposure_stop": self.exposure_stop,
            "eye": self.eye,
            "freeze_scope": self.freeze_scope,
            "patient_id": self.patient_id,
            "provenance_completeness_flag": self.provenance_completeness_flag,
            "reason_codes": list(self.reason_codes),
            "site_cluster_id": self.site_cluster_id,
            "site_id": self.site_id,
            "source_visit_dates": list(self.source_visit_dates),
            "source_visit_indices": list(self.source_visit_indices),
            "switch_event": self.switch_event,
            "treatment_class": self.treatment_class,
            "washout_status": self.washout_status,
        }


@dataclass(frozen=True)
class EyeSeriesTreatmentProvenance:
    patient_id: str
    eye: str
    site_id: str | None
    site_cluster_id: str
    freeze_scope: str
    regime_hint: str
    switch_count: int
    provenance_completeness_flag: bool
    reason_codes: tuple[str, ...]
    episodes: tuple[TreatmentEpisode, ...]

    def to_json_dict(self) -> dict[str, object]:
        return {
            "eye": self.eye,
            "episodes": [item.to_json_dict() for item in self.episodes],
            "freeze_scope": self.freeze_scope,
            "patient_id": self.patient_id,
            "provenance_completeness_flag": self.provenance_completeness_flag,
            "reason_codes": list(self.reason_codes),
            "regime_hint": self.regime_hint,
            "site_cluster_id": self.site_cluster_id,
            "site_id": self.site_id,
            "switch_count": self.switch_count,
        }


@dataclass(frozen=True)
class TreatmentProvenanceOutputs:
    cohort_freeze_identifier: str
    patient_contexts: tuple[CohortPatientContext, ...]
    eye_series_rows: tuple[EyeSeriesTreatmentProvenance, ...]

    def to_json_dict(self) -> dict[str, object]:
        reason_counts: dict[str, int] = {}
        episode_count = 0
        for eye_series in self.eye_series_rows:
            episode_count += len(eye_series.episodes)
            for code in eye_series.reason_codes:
                reason_counts[code] = reason_counts.get(code, 0) + 1
            for episode in eye_series.episodes:
                for code in episode.reason_codes:
                    reason_counts[code] = reason_counts.get(code, 0) + 1
        return {
            "contract_version": "paper2-treatment-provenance-v1",
            "cohort_freeze_identifier": self.cohort_freeze_identifier,
            "counts": {
                "episode_count": episode_count,
                "eye_series_count": len(self.eye_series_rows),
                "patient_count": len(self.patient_contexts),
                "provenance_complete_eye_series_count": sum(
                    1 for row in self.eye_series_rows if row.provenance_completeness_flag
                ),
            },
            "eye_series": [item.to_json_dict() for item in self.eye_series_rows],
            "reason_code_counts": dict(sorted(reason_counts.items())),
            "warning": "research_use_only_model_conditioned_exposure_reconstruction_not_clinical_efficacy_evidence",
        }

    def eye_series_lookup(self) -> dict[tuple[str, str], EyeSeriesTreatmentProvenance]:
        return {(item.patient_id, item.eye): item for item in self.eye_series_rows}


_PROVENANCE_BLOCKERS = {
    "adherence_not_informative",
    "missing_adherence_evidence_source",
    "missing_explicit_exposure_start",
    "missing_qc_visit_match",
    "mixed_adherence_evidence_sources",
    "ortho_k_contamination_not_none",
    "ortho_k_washout_not_closed",
    "treatment_start_after_observed_visit",
    "unknown_adherence_band",
    "unknown_treatment_class",
}
_TREATMENT_PROVENANCE_BLOCKERS = {
    "adherence_not_informative",
    "missing_adherence_evidence_source",
    "missing_explicit_exposure_start",
    "missing_qc_visit_match",
    "mixed_adherence_evidence_sources",
    "treatment_start_after_observed_visit",
    "unknown_adherence_band",
    "unknown_treatment_class",
}


def _cohort_freeze_identifier(cohort_freeze_dir: str | Path) -> str:
    manifest = _load_json(Path(cohort_freeze_dir) / "cohort_freeze_manifest.json")
    return str(manifest.get("freeze_label") or manifest.get("freeze_scope") or Path(cohort_freeze_dir).name)


def load_cohort_patient_contexts(cohort_freeze_dir: str | Path) -> tuple[CohortPatientContext, ...]:
    root = Path(cohort_freeze_dir)
    rows = sorted(_load_csv(root / "patient_index.csv"), key=lambda item: (item["patient_id"], item["bundle_id"]))
    contexts: list[CohortPatientContext] = []
    for row in rows:
        patient_path = Path(row["patient_longitudinal_json"])
        qc_summary_path = Path(row["qc_summary_json"])
        patient_payload = load_patient_payload(patient_path)
        record = normalize_patient_payload(patient_payload, source_path=patient_path)
        contexts.append(
            CohortPatientContext(
                patient_id=record.patient_id,
                site_id=(row["site_id"] or None),
                site_cluster_id=row["site_cluster_id"],
                freeze_scope=row["freeze_scope"],
                patient_path=patient_path,
                qc_summary_path=qc_summary_path,
                record=record,
                qc_summary=_load_json(qc_summary_path),
            )
        )
    return tuple(contexts)


def _qc_visit_lookup(qc_summary: dict[str, Any]) -> dict[int, dict[str, Any]]:
    ordered = sorted(
        qc_summary.get("visits", []),
        key=lambda row: (str(row.get("visit_date") or ""), int(row.get("visit_order") or 0), str(row.get("visit_id") or "")),
    )
    return {index: row for index, row in enumerate(ordered)}


def _collapsed_treatment_path(history: tuple[NormalizedEyeVisit, ...]) -> tuple[str, ...]:
    collapsed: list[str] = []
    for visit in history:
        current = visit.treatment.treatment_class
        if not collapsed or collapsed[-1] != current:
            collapsed.append(current)
    return tuple(collapsed)


def _episode_slice(history: tuple[NormalizedEyeVisit, ...]) -> list[tuple[int, int]]:
    if not history:
        return []
    spans: list[tuple[int, int]] = []
    start = 0
    current_class = history[0].treatment.treatment_class
    for index, visit in enumerate(history[1:], start=1):
        if visit.treatment.treatment_class != current_class:
            spans.append((start, index))
            start = index
            current_class = visit.treatment.treatment_class
    spans.append((start, len(history)))
    return spans


def _adherence_status(
    treatment_class: str,
    history: tuple[NormalizedEyeVisit, ...],
    qc_lookup: dict[int, dict[str, Any]],
) -> tuple[str, str, set[str]]:
    if treatment_class == "observation":
        return "not_applicable", "not_applicable", set()
    sources = {
        str(qc_lookup[item.visit_index].get("treatment_source_of_adherence") or "").strip()
        for item in history
        if item.visit_index in qc_lookup
    }
    sources.discard("")
    reason_codes: set[str] = set()
    if not sources:
        reason_codes.add("missing_adherence_evidence_source")
        evidence_source = "unknown"
    elif len(sources) == 1:
        evidence_source = next(iter(sources))
    else:
        evidence_source = "mixed"
        reason_codes.add("mixed_adherence_evidence_sources")

    known = [
        item.treatment.adherence_band not in (None, "unknown")
        and item.treatment.adherence_effective is not None
        and (
            item.visit_index in qc_lookup
            and str(qc_lookup[item.visit_index].get("treatment_source_of_adherence") or "").strip() != ""
        )
        for item in history
    ]
    if not any(known):
        codes = set(reason_codes)
        if any(item.treatment.adherence_band == "unknown" for item in history):
            codes.add("unknown_adherence_band")
        if any(item.treatment.adherence_effective is None for item in history):
            codes.add("adherence_not_informative")
        return "unknown", evidence_source, codes
    if all(known):
        return "known", evidence_source, reason_codes
    return "mixed", evidence_source, reason_codes


def _washout_status(history: tuple[NormalizedEyeVisit, ...], treatment_class: str) -> tuple[str, set[str]]:
    relevant = [
        item.observational_metadata.ortho_k_status.washout_status
        for item in history
        if item.observational_metadata.ortho_k_status.current_or_recent_use or treatment_class == "orthokeratology"
    ]
    if not relevant:
        return "not_applicable", set()
    unique = set(relevant)
    codes: set[str] = set()
    if any(value in {"incomplete", "unknown"} for value in unique):
        codes.add("ortho_k_washout_not_closed")
    if len(unique) == 1:
        return relevant[0], codes
    codes.add("ortho_k_washout_not_closed")
    return "mixed", codes


def _contamination_status(history: tuple[NormalizedEyeVisit, ...], treatment_class: str) -> tuple[str, set[str]]:
    relevant = [
        item.observational_metadata.ortho_k_status.optical_contamination_status
        for item in history
        if item.observational_metadata.ortho_k_status.current_or_recent_use or treatment_class == "orthokeratology"
    ]
    if not relevant:
        return "none", set()
    unique = set(relevant)
    codes: set[str] = set()
    if any(value != "none" for value in unique):
        codes.add("ortho_k_contamination_not_none")
    if len(unique) == 1:
        return relevant[0], codes
    codes.add("ortho_k_contamination_not_none")
    return "mixed", codes


def _episode_reason_codes(
    *,
    episode_history: tuple[NormalizedEyeVisit, ...],
    treatment_class: str,
    qc_lookup: dict[int, dict[str, Any]],
) -> tuple[str, ...]:
    reasons: set[str] = set()
    if treatment_class == "unknown":
        reasons.add("unknown_treatment_class")
    if treatment_class != "observation":
        if episode_history[0].treatment.start_date is None:
            reasons.add("missing_explicit_exposure_start")
        elif episode_history[0].treatment.start_date > episode_history[0].visit_date:
            reasons.add("treatment_start_after_observed_visit")
        for visit in episode_history:
            if visit.treatment.adherence_band == "unknown":
                reasons.add("unknown_adherence_band")
            if visit.treatment.adherence_effective is None:
                reasons.add("adherence_not_informative")
            if visit.visit_index not in qc_lookup:
                reasons.add("missing_qc_visit_match")
    _, _, adherence_codes = _adherence_status(treatment_class, episode_history, qc_lookup)
    washout_status, washout_codes = _washout_status(episode_history, treatment_class)
    contamination_status, contamination_codes = _contamination_status(episode_history, treatment_class)
    del washout_status
    del contamination_status
    reasons.update(adherence_codes)
    reasons.update(washout_codes)
    reasons.update(contamination_codes)
    return tuple(sorted(reasons))


def _regime_hint(history: tuple[NormalizedEyeVisit, ...]) -> str:
    has_axial_all = all(item.axial_length_mm is not None for item in history)
    has_keratometry_all = all(item.keratometry_D is not None for item in history)
    has_treatment_history_all = all(item.treatment.recorded for item in history)
    if has_axial_all:
        return "D" if has_treatment_history_all else "C"
    if has_keratometry_all:
        return "B"
    return "A"


def derive_treatment_provenance(
    cohort_freeze_dir: str | Path,
) -> TreatmentProvenanceOutputs:
    contexts = load_cohort_patient_contexts(cohort_freeze_dir)
    eye_series_rows: list[EyeSeriesTreatmentProvenance] = []
    for context in contexts:
        qc_lookup = _qc_visit_lookup(context.qc_summary)
        for eye in context.record.available_eyes:
            history = context.record.eye_history(eye)
            episodes: list[TreatmentEpisode] = []
            aggregate_reasons: set[str] = set()
            for episode_index, (start, stop) in enumerate(_episode_slice(history), start=1):
                episode_history = history[start:stop]
                treatment_class = episode_history[0].treatment.treatment_class
                adherence_status, evidence_source, _ = _adherence_status(treatment_class, episode_history, qc_lookup)
                washout_status, _ = _washout_status(episode_history, treatment_class)
                contamination_status, _ = _contamination_status(episode_history, treatment_class)
                reason_codes = _episode_reason_codes(
                    episode_history=episode_history,
                    treatment_class=treatment_class,
                    qc_lookup=qc_lookup,
                )
                aggregate_reasons.update(reason_codes)
                start_date = episode_history[0].treatment.start_date
                if start_date is not None and start_date <= episode_history[0].visit_date:
                    exposure_start = start_date.isoformat()
                else:
                    exposure_start = episode_history[0].visit_date.isoformat()
                episode = TreatmentEpisode(
                    episode_id=f"{context.patient_id}:{eye}:episode-{episode_index:02d}",
                    patient_id=context.patient_id,
                    eye=eye,
                    site_id=context.site_id,
                    site_cluster_id=context.site_cluster_id,
                    freeze_scope=context.freeze_scope,
                    treatment_class=treatment_class,
                    exposure_start=exposure_start,
                    exposure_stop=episode_history[-1].visit_date.isoformat(),
                    adherence_status=adherence_status,
                    adherence_evidence_source=evidence_source,
                    switch_event=episode_index > 1,
                    washout_status=washout_status,
                    contamination_status=contamination_status,
                    provenance_completeness_flag=not any(code in _PROVENANCE_BLOCKERS for code in reason_codes),
                    reason_codes=reason_codes,
                    source_visit_indices=tuple(item.visit_index for item in episode_history),
                    source_visit_dates=tuple(item.visit_date.isoformat() for item in episode_history),
                )
                episodes.append(episode)
            eye_series_rows.append(
                EyeSeriesTreatmentProvenance(
                    patient_id=context.patient_id,
                    eye=eye,
                    site_id=context.site_id,
                    site_cluster_id=context.site_cluster_id,
                    freeze_scope=context.freeze_scope,
                    regime_hint=_regime_hint(history),
                    switch_count=sum(1 for item in episodes if item.switch_event),
                    provenance_completeness_flag=not any(code in _PROVENANCE_BLOCKERS for code in aggregate_reasons),
                    reason_codes=tuple(sorted(aggregate_reasons)),
                    episodes=tuple(episodes),
                )
            )

    eye_series_rows.sort(key=lambda item: (item.patient_id, item.eye))
    return TreatmentProvenanceOutputs(
        cohort_freeze_identifier=_cohort_freeze_identifier(cohort_freeze_dir),
        patient_contexts=contexts,
        eye_series_rows=tuple(eye_series_rows),
    )
