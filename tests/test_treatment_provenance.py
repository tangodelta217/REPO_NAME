from __future__ import annotations

from myopia_twin.paper2.treatment_provenance import derive_treatment_provenance

from tests.paper2_cohort_fixture import make_ranking_cohort_freeze


def test_treatment_provenance_derives_switch_episodes_and_missing_provenance_flags(tmp_path) -> None:
    freeze_dir = make_ranking_cohort_freeze(tmp_path)
    outputs = derive_treatment_provenance(freeze_dir)
    lookup = outputs.eye_series_lookup()

    clean_eye = lookup[("patient-d-same", "OD")]
    missing_eye = lookup[("patient-d-missing-prov", "OD")]

    assert clean_eye.provenance_completeness_flag is True
    assert clean_eye.switch_count == 1
    assert [episode.treatment_class for episode in clean_eye.episodes] == ["observation", "atropine"]

    assert missing_eye.provenance_completeness_flag is False
    assert "missing_adherence_evidence_source" in missing_eye.reason_codes or "unknown_adherence_band" in missing_eye.reason_codes
    assert any(episode.adherence_status == "unknown" for episode in missing_eye.episodes if episode.treatment_class != "observation")
