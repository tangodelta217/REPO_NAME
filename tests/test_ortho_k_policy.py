from __future__ import annotations

from math import isclose

from myopia_twin.ortho_k import evaluate_ortho_k_policy, resolve_structural_fit_keratometry_D


def test_no_ortho_k_is_native_and_supported() -> None:
    policy = evaluate_ortho_k_policy(
        current_or_recent_use=False,
        orthokeratology_on_treatment=False,
        washout_status="not_applicable",
        washout_hours=None,
        optical_contamination_status="none",
    )

    assert policy.phase == "no_ortho_k"
    assert policy.native_eye_recovered is True
    assert policy.structural_al_interpretability == "supported"
    assert policy.refractive_canonicality == "supported"
    assert policy.corneal_topographic_canonicality == "supported"
    assert policy.flags == ()
    assert isclose(
        resolve_structural_fit_keratometry_D(
            observed_keratometry_D=43.25,
            reference_keratometry_D=43.75,
            policy=policy,
        ),
        43.25,
        abs_tol=1e-12,
    )


def test_on_treatment_marks_optical_contamination_and_blocks_native_se_k() -> None:
    policy = evaluate_ortho_k_policy(
        current_or_recent_use=True,
        orthokeratology_on_treatment=True,
        washout_status="incomplete",
        washout_hours=0.0,
        optical_contamination_status="present",
    )

    assert policy.phase == "on_treatment"
    assert policy.can_use_ser_as_native is False
    assert policy.can_use_k_as_native is False
    assert policy.native_eye_recovered is False
    assert policy.refractive_canonicality == "blocked"
    assert policy.corneal_topographic_canonicality == "blocked"
    assert "ortho_k_optical_contamination" in policy.flags
    assert "washout_incomplete" in policy.flags
    assert "native_eye_not_recovered" in policy.flags
    assert isclose(
        resolve_structural_fit_keratometry_D(
            observed_keratometry_D=41.5,
            reference_keratometry_D=43.75,
            policy=policy,
        ),
        43.75,
        abs_tol=1e-12,
    )


def test_recent_off_treatment_but_short_washout_stays_early_and_not_native() -> None:
    policy = evaluate_ortho_k_policy(
        current_or_recent_use=True,
        orthokeratology_on_treatment=False,
        washout_status="incomplete",
        washout_hours=24.0,
        optical_contamination_status="none",
    )

    assert policy.phase == "early_washout"
    assert policy.native_eye_recovered is False
    assert "washout_incomplete" in policy.flags
    assert "native_eye_not_recovered" in policy.flags
    assert policy.can_use_ser_as_native is False
    assert policy.can_use_k_as_native is False


def test_complete_repo_policy_washout_and_contamination_none_restores_native_use() -> None:
    policy = evaluate_ortho_k_policy(
        current_or_recent_use=True,
        orthokeratology_on_treatment=False,
        washout_status="complete",
        washout_hours=96.0,
        optical_contamination_status="none",
    )

    assert policy.phase == "stabilized_off_treatment"
    assert policy.native_eye_recovered is True
    assert policy.can_use_ser_as_native is True
    assert policy.can_use_k_as_native is True
    assert policy.refractive_canonicality == "supported"
    assert policy.corneal_topographic_canonicality == "supported"


def test_missing_hours_keeps_recent_ortho_k_unresolved_under_repo_policy() -> None:
    policy = evaluate_ortho_k_policy(
        current_or_recent_use=True,
        orthokeratology_on_treatment=False,
        washout_status="complete",
        washout_hours=None,
        optical_contamination_status="none",
    )

    assert policy.phase == "unresolved_washout"
    assert policy.native_eye_recovered is False
    assert "washout_incomplete" in policy.flags
    assert "native_eye_not_recovered" in policy.flags
    assert "washout_hours_missing_for_repo_policy" in policy.reason_codes
