from myopia_twin.synthetic.cohort import generate_synthetic_cohort


def test_synthetic_cohort_is_reproducible_and_bilateral() -> None:
    cohort_a = generate_synthetic_cohort(
        cohort_size=2,
        seed=11,
        total_visits=4,
        treatment_pattern="switch",
        switch_visit_index=2,
    )
    cohort_b = generate_synthetic_cohort(
        cohort_size=2,
        seed=11,
        total_visits=4,
        treatment_pattern="switch",
        switch_visit_index=2,
    )

    patient_a = cohort_a.patients[0]
    patient_b = cohort_b.patients[0]

    assert patient_a.child_params == patient_b.child_params
    assert tuple(series.eye for series in patient_a.eyes) == ("OD", "OS")
    assert (
        patient_a.eye_series("OD").visits[0].observed_axial_length_mm
        == patient_b.eye_series("OD").visits[0].observed_axial_length_mm
    )
    assert [visit.treatment_class for visit in patient_a.eye_series("OD").visits] == [
        visit.treatment_class for visit in patient_b.eye_series("OD").visits
    ]


def test_switch_schedule_changes_after_switch_visit() -> None:
    cohort = generate_synthetic_cohort(
        cohort_size=1,
        seed=7,
        total_visits=5,
        treatment_pattern="switch",
        switch_visit_index=2,
    )
    schedule = [visit.treatment_class for visit in cohort.patients[0].eye_series("OD").visits]
    assert schedule[0] == schedule[1]
    assert schedule[2] == schedule[3] == schedule[4]
    assert schedule[0] != schedule[2]
