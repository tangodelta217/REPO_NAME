from __future__ import annotations

from myopia_twin.paper2.clusters import (
    baseline_period_cluster_id,
    baseline_period_label,
    build_cluster_manifest_rows,
    freeze_scope_cluster_id,
    site_cluster_id,
)


def test_cluster_helpers_emit_auditable_ids() -> None:
    assert freeze_scope_cluster_id("pilot-rc1") == "freeze_scope:pilot-rc1"
    assert site_cluster_id("SITE-A", "pilot-rc1") == "site:SITE-A"
    assert site_cluster_id(None, "pilot-rc1") == "freeze_scope:pilot-rc1:site_unknown"
    assert baseline_period_label("2026-01-15", "quarter") == "2026-Q1"
    assert baseline_period_cluster_id("2026-01-15", "quarter", freeze_scope="pilot-rc1") == (
        "freeze_scope:pilot-rc1:baseline_period:2026-Q1"
    )


def test_cluster_manifest_keeps_site_and_baseline_axes_visible() -> None:
    rows = build_cluster_manifest_rows(
        (
            {
                "bundle_id": "b1",
                "patient_id": "p1",
                "site_id": "SITE-A",
                "baseline_date": "2026-01-15",
                "eye_series_count": 2,
            },
            {
                "bundle_id": "b2",
                "patient_id": "p2",
                "site_id": "SITE-B",
                "baseline_date": "2026-07-15",
                "eye_series_count": 2,
            },
        ),
        freeze_scope="pilot-rc1",
        baseline_period_mode="quarter",
    )

    site_rows = [row for row in rows if row["cluster_axis"] == "site_id"]
    quarter_rows = [row for row in rows if row["cluster_axis"] == "baseline_period"]
    freeze_scope_rows = [row for row in rows if row["cluster_axis"] == "freeze_scope"]

    assert [row["cluster_id"] for row in site_rows] == ["site:SITE-A", "site:SITE-B"]
    assert {row["baseline_period"] for row in quarter_rows} == {"2026-Q1", "2026-Q3"}
    assert freeze_scope_rows[0]["cluster_id"] == "freeze_scope:pilot-rc1"
