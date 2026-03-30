from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from datetime import datetime, timezone
import json
from pathlib import Path
import shutil
from typing import Any, Callable, Sequence

from myopia_twin.experiments._paper2_benchmark import (
    build_paper2_benchmark_dataset,
    coverage_matrix_rows,
    summarize_by,
    write_bar_chart,
    write_csv,
    write_json,
)
from myopia_twin.experiments.misspecification import run_misspecification_benchmark
from myopia_twin.experiments.provenance_degradation import run_provenance_degradation_benchmark
from myopia_twin.experiments.ranking_stability import run_ranking_stability_benchmark
from myopia_twin.experiments.recovery import run_recovery_benchmark
from myopia_twin.experiments.visit_ablation import run_visit_ablation_benchmark
from myopia_twin.governance.prior_traceability import load_frozen_population_provenance
from myopia_twin.governance.release_gates import load_release_gate_registry
from myopia_twin.paper2.artifact_provenance import detect_source_context, file_sha256, producer_version
from myopia_twin.paper2.bundle_contract import (
    PAPER2_BUNDLE_ARTIFACT_CONTRACT_VERSION,
    PAPER2_RELEASE_BUNDLE_CONTRACT_VERSION,
    validate_paper2_bundle_manifest_payload,
    validate_paper2_release_bundle_payload,
    validate_release_bundle_directory,
)
from myopia_twin.synthetic import (
    SyntheticDataset,
    build_happy_path_demo_synthetic_dataset,
    export_synthetic_dataset,
)

PAPER2_RELEASE_BUNDLE_MANIFEST_FILENAME = "paper2_release_bundle_manifest.json"
PAPER2_RELEASE_BUNDLE_SUMMARY_FILENAME = "paper2_release_bundle_summary.md"
PAPER2_RELEASE_BUNDLE_CHECKSUMS_FILENAME = "paper2_release_bundle_checksums_sha256.txt"
BUNDLE_ARTIFACT_MANIFEST_FILENAME = "bundle_manifest.json"
STRESS_TEST_BUNDLE_NAME = "stress_test_bundle"
HAPPY_PATH_DEMO_BUNDLE_NAME = "happy_path_demo_bundle"
MODEL_VERSION = "myopia-digital-twin-v1-deterministic-core-lcn-monthly"
RELEASE_BUNDLE_PRODUCER_ID = "myopia_twin.cli.run_paper2_release_bundle"
_REPO_ROOT = Path(__file__).resolve().parents[3]
BUNDLE_ARTIFACT_CONTRACT_VERSION = PAPER2_BUNDLE_ARTIFACT_CONTRACT_VERSION
RELEASE_BUNDLE_CONTRACT_VERSION = PAPER2_RELEASE_BUNDLE_CONTRACT_VERSION
SURFACE_CONFORMANCE_SUMMARY_VERSION = "paper2-release-surface-conformance-summary-v1"


@dataclass(frozen=True)
class Paper2ReleaseArtifactResult:
    bundle_name: str
    cohort_type: str
    bundle_dir: Path
    manifest_path: Path
    manifest_payload: dict[str, Any]


@dataclass(frozen=True)
class Paper2ReleaseBundleBuildResult:
    output_dir: Path
    release_manifest_path: Path
    release_manifest_payload: dict[str, Any]
    summary_path: Path
    checksums_path: Path
    checksums: tuple[str, ...]
    artifacts: tuple[Paper2ReleaseArtifactResult, ...]
    dry_run: bool


@dataclass(frozen=True)
class _BundleProfile:
    bundle_name: str
    cohort_type: str
    dataset_builder: Callable[[int], SyntheticDataset]
    seed: int
    included_slices: tuple[str, ...]


def _utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _count_by(rows: Sequence[dict[str, object]], key: str) -> dict[str, int]:
    counter = Counter(str(row.get(key) or "missing") for row in rows)
    return dict(sorted(counter.items()))


def _sum_count_maps(maps: Sequence[dict[str, object]]) -> dict[str, int]:
    counter: Counter[str] = Counter()
    for payload in maps:
        for key, value in payload.items():
            counter[str(key)] += int(value)
    return dict(sorted(counter.items()))


def _aggregate_release_support_summary(artifacts: Sequence["Paper2ReleaseArtifactResult"]) -> dict[str, object]:
    support_payloads = [artifact.manifest_payload["support_summary"] for artifact in artifacts]
    return {
        "bundle_count": len(artifacts),
        "observed_visit_support_counts": _sum_count_maps(
            [payload["observed_visit_support_counts"] for payload in support_payloads]
        ),
        "fit_support_status_counts": _sum_count_maps(
            [payload["fit_support_status_counts"] for payload in support_payloads]
        ),
        "set_valued_support_status_counts": _sum_count_maps(
            [payload["set_valued_support_status_counts"] for payload in support_payloads]
        ),
    }


def _aggregate_release_abstention_summary(artifacts: Sequence["Paper2ReleaseArtifactResult"]) -> dict[str, object]:
    abstention_payloads = [artifact.manifest_payload["abstention_summary"] for artifact in artifacts]
    evaluation_counts = _sum_count_maps([payload["evaluation_status_counts"] for payload in abstention_payloads])
    robust_counts = _sum_count_maps([payload["robust_status_counts"] for payload in abstention_payloads])
    total_windows = sum(evaluation_counts.values())
    abstain = int(evaluation_counts.get("abstain", 0))
    gray_zone = int(evaluation_counts.get("gray_zone", 0))
    return {
        "bundle_count": len(artifacts),
        "evaluation_status_counts": evaluation_counts,
        "robust_status_counts": robust_counts,
        "abstention_rate": None if total_windows == 0 else round(abstain / total_windows, 6),
        "gray_zone_rate": None if total_windows == 0 else round(gray_zone / total_windows, 6),
    }


def _release_surface_conformance_summary(
    *,
    artifacts: Sequence["Paper2ReleaseArtifactResult"],
    source_context: dict[str, object],
) -> dict[str, object]:
    prior_manifest = load_frozen_population_provenance()
    release_registry = load_release_gate_registry()
    boundary_warnings: list[str] = []
    for artifact in artifacts:
        for warning in artifact.manifest_payload.get("boundary_warnings", ()):
            warning_text = str(warning)
            if warning_text not in boundary_warnings:
                boundary_warnings.append(warning_text)
    return {
        "summary_contract_version": SURFACE_CONFORMANCE_SUMMARY_VERSION,
        "surface_id": "paper2_release_bundle",
        "model_version": MODEL_VERSION,
        "priors_version": prior_manifest.prior_version,
        "release_gate_version": release_registry["contract_version"],
        "provenance_summary": {
            "bundle_count": len(artifacts),
            "bundle_manifest_contract_versions": sorted(
                {str(artifact.manifest_payload["contract_version"]) for artifact in artifacts}
            ),
            "source_context_revision_state": source_context.get("source_revision_state"),
            "source_context_revision_present": bool(source_context.get("source_revision")),
        },
        "support_summary": _aggregate_release_support_summary(artifacts),
        "abstention_summary": _aggregate_release_abstention_summary(artifacts),
        "research_boundary": boundary_warnings,
    }


def _bundle_profiles(*, stress_seed: int, happy_seed: int) -> tuple[_BundleProfile, ...]:
    return (
        _BundleProfile(
            bundle_name=STRESS_TEST_BUNDLE_NAME,
            cohort_type="stress_test",
            dataset_builder=build_paper2_benchmark_dataset,
            seed=stress_seed,
            included_slices=(
                "recovery",
                "visit_ablation",
                "provenance_degradation",
                "misspecification",
                "ranking_stability",
            ),
        ),
        _BundleProfile(
            bundle_name=HAPPY_PATH_DEMO_BUNDLE_NAME,
            cohort_type="happy_path_demo",
            dataset_builder=build_happy_path_demo_synthetic_dataset,
            seed=happy_seed,
            included_slices=(
                "recovery",
                "visit_ablation",
                "ranking_stability",
            ),
        ),
    )


def _run_bundle_slices(
    dataset: SyntheticDataset,
    *,
    included_slices: Sequence[str],
    max_patients_per_regime: int | None,
) -> dict[str, Any]:
    outputs: dict[str, Any] = {}
    if "recovery" in included_slices:
        outputs["recovery"] = run_recovery_benchmark(dataset, max_patients_per_regime=max_patients_per_regime)
    if "visit_ablation" in included_slices:
        outputs["visit_ablation"] = run_visit_ablation_benchmark(
            dataset,
            max_patients_per_regime=max_patients_per_regime,
        )
    if "provenance_degradation" in included_slices:
        outputs["provenance_degradation"] = run_provenance_degradation_benchmark(
            dataset,
            max_patients_per_regime=max_patients_per_regime,
        )
    if "misspecification" in included_slices:
        outputs["misspecification"] = run_misspecification_benchmark(dataset)
    if "ranking_stability" in included_slices:
        outputs["ranking_stability"] = run_ranking_stability_benchmark(
            dataset,
            max_patients_per_regime=max_patients_per_regime,
        )
    return outputs


def _flatten_case_rows(slice_outputs: dict[str, Any]) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for payload in slice_outputs.values():
        rows.extend(list(payload.case_rows))
    return rows


def _abstention_summary(rows: Sequence[dict[str, object]]) -> dict[str, object]:
    if not rows:
        return {
            "evaluation_status_counts": {},
            "robust_status_counts": {},
            "abstention_rate": None,
            "gray_zone_rate": None,
        }
    abstain = sum(1 for row in rows if row.get("evaluation_status") == "abstain")
    gray_zone = sum(1 for row in rows if row.get("evaluation_status") == "gray_zone")
    return {
        "evaluation_status_counts": _count_by(rows, "evaluation_status"),
        "robust_status_counts": _count_by(rows, "robust_status"),
        "abstention_rate": round(abstain / len(rows), 6),
        "gray_zone_rate": round(gray_zone / len(rows), 6),
    }


def _support_summary(dataset: SyntheticDataset, rows: Sequence[dict[str, object]]) -> dict[str, object]:
    summary = dataset.summary()
    return {
        "observed_visit_support_counts": dict(summary["support_counts"]),
        "fit_support_status_counts": _count_by(rows, "fit_support_status"),
        "set_valued_support_status_counts": _count_by(rows, "set_valued_support_status"),
    }


def _bundle_markdown_summary(
    *,
    bundle_name: str,
    cohort_type: str,
    dataset: SyntheticDataset,
    included_slices: Sequence[str],
    overall_summary: Sequence[dict[str, object]],
    support_summary: dict[str, object],
    abstention_summary: dict[str, object],
) -> str:
    lines = [
        f"# {bundle_name}",
        "",
        "- research_use_only_model_conditioned_synthetic_bundle",
        "- not_clinical_validation_not_for_care",
        "",
        "## Cohort",
        f"- cohort_type: `{cohort_type}`",
        f"- dataset_profile: `{dataset.profile_name}`",
        f"- seed: `{dataset.config.seed}`",
        f"- included_slices: `{json.dumps(list(included_slices))}`",
        "",
        "## Support",
        f"- observed_visit_support_counts: `{json.dumps(support_summary['observed_visit_support_counts'], sort_keys=True)}`",
        f"- fit_support_status_counts: `{json.dumps(support_summary['fit_support_status_counts'], sort_keys=True)}`",
        f"- set_valued_support_status_counts: `{json.dumps(support_summary['set_valued_support_status_counts'], sort_keys=True)}`",
        "",
        "## Abstention",
        f"- evaluation_status_counts: `{json.dumps(abstention_summary['evaluation_status_counts'], sort_keys=True)}`",
        f"- robust_status_counts: `{json.dumps(abstention_summary['robust_status_counts'], sort_keys=True)}`",
        f"- abstention_rate: `{abstention_summary['abstention_rate']}`",
        f"- gray_zone_rate: `{abstention_summary['gray_zone_rate']}`",
        "",
        "## Topline",
    ]
    for row in overall_summary:
        lines.append(
            f"- regime {row['truth_regime']}: case_count=`{row['case_count']}`, abstention_rate=`{row['abstention_rate']}`, mean_AL_forecast_MAE=`{row['mean_al_forecast_mae_mm']}`"
        )
    lines.extend(
        [
            "",
            "## Boundary",
            "- The happy-path bundle is a technical presentation artifact, not external validation.",
            "- The stress bundle is the internal falsification-facing artifact and should remain the main Paper 2 internal benchmark reference.",
            "",
        ]
    )
    return "\n".join(lines) + "\n"


def _top_level_summary(artifacts: Sequence[Paper2ReleaseArtifactResult]) -> str:
    stress = next(item for item in artifacts if item.bundle_name == STRESS_TEST_BUNDLE_NAME)
    happy = next(item for item in artifacts if item.bundle_name == HAPPY_PATH_DEMO_BUNDLE_NAME)
    return "\n".join(
        [
            "# Paper 2 Release Bundle",
            "",
            "- research_use_only_governed_release_bundle",
            "- synthetic_artifacts_are_not_clinical_validation",
            "",
            "## Recommended Use",
            f"- internal_paper2_bundle: `{stress.bundle_name}`",
            f"- technical_demo_bundle: `{happy.bundle_name}`",
            "",
            "## Bundle Roles",
            f"- `{stress.bundle_name}`: full falsification/stress artifact with provenance degradation and misspecification slices intact.",
            f"- `{happy.bundle_name}`: clean-path technical demo artifact with canonical synthetic cases and presentation-friendly outputs.",
            "",
            "## Boundary",
            "- Do not present the happy-path bundle as clinical validation.",
            "- Do not retune the benchmark to improve appearance; stress behavior remains part of the governed release story.",
            "",
        ]
    ) + "\n"


def _write_checksums_manifest(root: Path) -> tuple[Path, tuple[str, ...]]:
    entries: list[tuple[str, str]] = []
    for path in sorted(item for item in root.rglob("*") if item.is_file()):
        relative = path.relative_to(root).as_posix()
        if relative == PAPER2_RELEASE_BUNDLE_CHECKSUMS_FILENAME:
            continue
        entries.append((file_sha256(path), relative))
    lines = tuple(f"{sha}  {relative}" for sha, relative in entries)
    checksum_path = root / PAPER2_RELEASE_BUNDLE_CHECKSUMS_FILENAME
    checksum_path.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")
    return checksum_path, lines


def _artifact_inventory(bundle_root: Path) -> list[dict[str, object]]:
    inventory: list[dict[str, object]] = []
    for path in sorted(item for item in bundle_root.rglob("*") if item.is_file()):
        relative = path.relative_to(bundle_root).as_posix()
        if relative == BUNDLE_ARTIFACT_MANIFEST_FILENAME:
            continue
        inventory.append(
            {
                "relative_path": relative,
                "sha256": file_sha256(path),
            }
        )
    return inventory


def _write_bundle_outputs(
    *,
    bundle_root: Path,
    dataset: SyntheticDataset,
    slice_outputs: dict[str, Any],
    included_slices: Sequence[str],
) -> dict[str, object]:
    benchmark_dir = bundle_root / "benchmark"
    figures_dir = benchmark_dir / "figures"
    benchmark_dir.mkdir(parents=True, exist_ok=True)
    figures_dir.mkdir(parents=True, exist_ok=True)

    case_rows = _flatten_case_rows(slice_outputs)
    overall_summary = summarize_by(case_rows, group_keys=("truth_regime",)) if case_rows else []
    coverage_rows = coverage_matrix_rows(case_rows) if case_rows else []
    support_summary = _support_summary(dataset, case_rows)
    abstention_summary = _abstention_summary(case_rows)

    write_json(
        benchmark_dir / "paper2_benchmark_manifest.json",
        {
            "contract_version": "paper2-benchmark-bundle-v1",
            "dataset_profile": dataset.profile_name,
            "seed": dataset.config.seed,
            "included_slices": list(included_slices),
            "cohort_type": dataset.profile_name,
        },
    )
    write_json(benchmark_dir / "paper2_benchmark_dataset_summary.json", dataset.summary())
    if coverage_rows:
        write_csv(benchmark_dir / "paper2_benchmark_coverage_matrix.csv", coverage_rows)
    if overall_summary:
        write_csv(benchmark_dir / "paper2_benchmark_overall_summary.csv", overall_summary)

    if "recovery" in slice_outputs:
        write_csv(benchmark_dir / "paper2_recovery_case_results.csv", list(slice_outputs["recovery"].case_rows))
        write_csv(benchmark_dir / "paper2_recovery_summary.csv", list(slice_outputs["recovery"].summary_rows))
    if "visit_ablation" in slice_outputs:
        write_csv(
            benchmark_dir / "paper2_visit_ablation_case_results.csv",
            list(slice_outputs["visit_ablation"].case_rows),
        )
        write_csv(benchmark_dir / "paper2_visit_ablation_summary.csv", list(slice_outputs["visit_ablation"].summary_rows))
    if "provenance_degradation" in slice_outputs:
        write_csv(
            benchmark_dir / "paper2_provenance_degradation_case_results.csv",
            list(slice_outputs["provenance_degradation"].case_rows),
        )
        write_csv(
            benchmark_dir / "paper2_provenance_degradation_summary.csv",
            list(slice_outputs["provenance_degradation"].summary_rows),
        )
    if "misspecification" in slice_outputs:
        write_csv(
            benchmark_dir / "paper2_misspecification_case_results.csv",
            list(slice_outputs["misspecification"].case_rows),
        )
        write_csv(
            benchmark_dir / "paper2_misspecification_summary.csv",
            list(slice_outputs["misspecification"].summary_rows),
        )
    if "ranking_stability" in slice_outputs:
        write_csv(
            benchmark_dir / "paper2_ranking_stability_case_results.csv",
            list(slice_outputs["ranking_stability"].case_rows),
        )
        write_csv(
            benchmark_dir / "paper2_ranking_stability_summary.csv",
            list(slice_outputs["ranking_stability"].summary_rows),
        )

    if overall_summary:
        write_bar_chart(
            figures_dir / "abstention_rate_by_regime.svg",
            title=f"{dataset.profile_name}: Abstention Rate By Regime",
            x_label="Regime",
            y_label="Abstention Rate",
            rows=overall_summary,
            label_key="truth_regime",
            value_key="abstention_rate",
        )
    if "visit_ablation" in slice_outputs:
        visit_rows = summarize_by(list(slice_outputs["visit_ablation"].case_rows), group_keys=("visit_count",))
        write_bar_chart(
            figures_dir / "al_forecast_mae_by_visit_count.svg",
            title=f"{dataset.profile_name}: AL Forecast MAE By Visit Count",
            x_label="Visit Count",
            y_label="Mean AL Forecast MAE [mm]",
            rows=visit_rows,
            label_key="visit_count",
            value_key="mean_al_forecast_mae_mm",
        )
    if "ranking_stability" in slice_outputs:
        ranking_rows = summarize_by(list(slice_outputs["ranking_stability"].case_rows), group_keys=("adherence_mode",))
        write_bar_chart(
            figures_dir / "ranking_stability_by_adherence.svg",
            title=f"{dataset.profile_name}: Ranking Stability By Adherence",
            x_label="Adherence Metadata",
            y_label="Mean Ranking Stability",
            rows=ranking_rows,
            label_key="adherence_mode",
            value_key="mean_ranking_stability",
        )

    cohort_outputs = export_synthetic_dataset(dataset, bundle_root / "cohort")
    return {
        "benchmark_dir": benchmark_dir,
        "cohort_outputs": cohort_outputs,
        "case_rows": case_rows,
        "overall_summary": overall_summary,
        "support_summary": support_summary,
        "abstention_summary": abstention_summary,
    }


def _build_bundle_artifact(
    *,
    root: Path,
    profile: _BundleProfile,
    max_patients_per_regime: int | None,
) -> Paper2ReleaseArtifactResult:
    bundle_root = root / profile.bundle_name
    dataset = profile.dataset_builder(profile.seed)
    outputs = _write_bundle_outputs(
        bundle_root=bundle_root,
        dataset=dataset,
        slice_outputs=_run_bundle_slices(
            dataset,
            included_slices=profile.included_slices,
            max_patients_per_regime=max_patients_per_regime,
        ),
        included_slices=profile.included_slices,
    )

    prior_manifest = load_frozen_population_provenance()
    release_registry = load_release_gate_registry()
    bundle_manifest = {
        "contract_version": BUNDLE_ARTIFACT_CONTRACT_VERSION,
        "bundle_name": profile.bundle_name,
        "cohort_type": profile.cohort_type,
        "generated_at_utc": _utc_now(),
        "producer_id": RELEASE_BUNDLE_PRODUCER_ID,
        "producer_version": producer_version(),
        "source_context": detect_source_context(_REPO_ROOT),
        "model_version": MODEL_VERSION,
        "priors_version": prior_manifest.prior_version,
        "release_gate_version": release_registry["contract_version"],
        "seeds": {"cohort_seed": profile.seed},
        "dataset_profile": dataset.profile_name,
        "included_slices": list(profile.included_slices),
        "support_summary": outputs["support_summary"],
        "abstention_summary": outputs["abstention_summary"],
        "boundary_warnings": [
            "research_use_only_model_stress_not_clinical_validation",
            "synthetic_artifacts_are_not_real_world_evidence",
            "happy_path_demo_bundle_is_not_external_validation",
        ],
    }
    (bundle_root / "bundle_summary.md").write_text(
        _bundle_markdown_summary(
            bundle_name=profile.bundle_name,
            cohort_type=profile.cohort_type,
            dataset=dataset,
            included_slices=profile.included_slices,
            overall_summary=outputs["overall_summary"],
            support_summary=outputs["support_summary"],
            abstention_summary=outputs["abstention_summary"],
        ),
        encoding="utf-8",
    )
    bundle_manifest["artifact_inventory"] = _artifact_inventory(bundle_root)
    validate_paper2_bundle_manifest_payload(bundle_manifest)
    manifest_path = bundle_root / BUNDLE_ARTIFACT_MANIFEST_FILENAME
    write_json(manifest_path, bundle_manifest)
    return Paper2ReleaseArtifactResult(
        bundle_name=profile.bundle_name,
        cohort_type=profile.cohort_type,
        bundle_dir=bundle_root,
        manifest_path=manifest_path,
        manifest_payload=bundle_manifest,
    )


def build_paper2_release_bundle(
    *,
    output_dir: str | Path,
    stress_seed: int = 2026,
    happy_seed: int = 303,
    max_patients_per_regime: int | None = None,
    dry_run: bool = False,
    force_overwrite: bool = False,
) -> Paper2ReleaseBundleBuildResult:
    output_root = Path(output_dir)
    if output_root.exists():
        if not force_overwrite:
            raise FileExistsError("existing_release_bundle_requires_force_overwrite")
        shutil.rmtree(output_root)

    profiles = _bundle_profiles(stress_seed=stress_seed, happy_seed=happy_seed)
    if dry_run:
        dry_run_payload = {
            "status": "dry_run_ok",
            "contract_version": RELEASE_BUNDLE_CONTRACT_VERSION,
            "bundles": [
                {
                    "bundle_name": profile.bundle_name,
                    "cohort_type": profile.cohort_type,
                    "seed": profile.seed,
                    "included_slices": list(profile.included_slices),
                }
                for profile in profiles
            ],
        }
        return Paper2ReleaseBundleBuildResult(
            output_dir=output_root,
            release_manifest_path=output_root / PAPER2_RELEASE_BUNDLE_MANIFEST_FILENAME,
            release_manifest_payload=dry_run_payload,
            summary_path=output_root / PAPER2_RELEASE_BUNDLE_SUMMARY_FILENAME,
            checksums_path=output_root / PAPER2_RELEASE_BUNDLE_CHECKSUMS_FILENAME,
            checksums=(),
            artifacts=(),
            dry_run=True,
        )

    output_root.mkdir(parents=True, exist_ok=True)
    artifacts = tuple(
        _build_bundle_artifact(
            root=output_root,
            profile=profile,
            max_patients_per_regime=max_patients_per_regime,
        )
        for profile in profiles
    )
    summary_path = output_root / PAPER2_RELEASE_BUNDLE_SUMMARY_FILENAME
    summary_path.write_text(_top_level_summary(artifacts), encoding="utf-8")
    source_context = detect_source_context(_REPO_ROOT)
    release_manifest = {
        "contract_version": RELEASE_BUNDLE_CONTRACT_VERSION,
        "generated_at_utc": _utc_now(),
        "producer_id": RELEASE_BUNDLE_PRODUCER_ID,
        "producer_version": producer_version(),
        "source_context": source_context,
        "model_version": MODEL_VERSION,
        "priors_version": load_frozen_population_provenance().prior_version,
        "release_gate_version": load_release_gate_registry()["contract_version"],
        "bundles": [
            {
                "bundle_name": artifact.bundle_name,
                "cohort_type": artifact.cohort_type,
                "relative_path": artifact.bundle_dir.relative_to(output_root).as_posix(),
                "manifest_path": artifact.manifest_path.relative_to(output_root).as_posix(),
                "manifest_contract_version": artifact.manifest_payload["contract_version"],
                "manifest_sha256": file_sha256(artifact.manifest_path),
            }
            for artifact in artifacts
        ],
        "summary_markdown": PAPER2_RELEASE_BUNDLE_SUMMARY_FILENAME,
        "checksums_filename": PAPER2_RELEASE_BUNDLE_CHECKSUMS_FILENAME,
        "checksums_entry_count": 0,
        "surface_conformance_summary": _release_surface_conformance_summary(
            artifacts=artifacts,
            source_context=source_context,
        ),
    }
    manifest_path = output_root / PAPER2_RELEASE_BUNDLE_MANIFEST_FILENAME
    write_json(manifest_path, release_manifest)
    checksums_path, checksums = _write_checksums_manifest(output_root)
    release_manifest["checksums_entry_count"] = len(checksums)
    validate_paper2_release_bundle_payload(release_manifest)
    write_json(manifest_path, release_manifest)
    checksums_path, checksums = _write_checksums_manifest(output_root)
    validate_release_bundle_directory(
        output_root,
        manifest_filename=PAPER2_RELEASE_BUNDLE_MANIFEST_FILENAME,
        artifact_manifest_filename=BUNDLE_ARTIFACT_MANIFEST_FILENAME,
        checksums_filename=PAPER2_RELEASE_BUNDLE_CHECKSUMS_FILENAME,
    )
    return Paper2ReleaseBundleBuildResult(
        output_dir=output_root,
        release_manifest_path=manifest_path,
        release_manifest_payload=release_manifest,
        summary_path=summary_path,
        checksums_path=checksums_path,
        checksums=checksums,
        artifacts=artifacts,
        dry_run=False,
    )
