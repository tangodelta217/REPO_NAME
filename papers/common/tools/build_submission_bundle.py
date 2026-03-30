#!/usr/bin/env python3
from __future__ import annotations

import argparse
import re
import shutil
import sys
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]


@dataclass(frozen=True)
class ArtifactSpec:
    source_rel: str
    required: bool
    bundle_rel: str | None = None


PAPER_CONFIGS = {
    "p1": {
        "paper_label": "P1",
        "bundle_rel": "papers/paper1/submission_bundle",
        "adaptation_rel": "papers/paper1/submission/P1_JOURNAL_ADAPTATION.md",
        "required": [
            ArtifactSpec("papers/paper1/p1_v2/P1_v2_main.pdf", True, "main_submission/P1_v2_main.pdf"),
            ArtifactSpec("papers/paper1/manuscript/P1_ABSTRACT.md", True, "editorial_inputs/P1_ABSTRACT.md"),
            ArtifactSpec("papers/paper1/manuscript/P1_TITLE_PAGE.md", True, "editorial_inputs/P1_TITLE_PAGE.md"),
            ArtifactSpec("papers/paper1/manuscript/P1_COVER_LETTER.md", True, "editorial_inputs/P1_COVER_LETTER.md"),
            ArtifactSpec("papers/paper1/submission/P1_DISCLOSURES.md", True, "editorial_inputs/P1_DISCLOSURES.md"),
            ArtifactSpec(
                "papers/paper1/submission/P1_DATA_CODE_AVAILABILITY_DRAFT.md",
                True,
                "editorial_inputs/P1_DATA_CODE_AVAILABILITY_DRAFT.md",
            ),
            ArtifactSpec(
                "papers/paper1/submission/P1_JOURNAL_ADAPTATION.md",
                True,
                "editorial_inputs/P1_JOURNAL_ADAPTATION.md",
            ),
            ArtifactSpec(
                "papers/paper1/submission/P1_PORTAL_UPLOAD_MAP.md",
                True,
                "editorial_inputs/P1_PORTAL_UPLOAD_MAP.md",
            ),
            ArtifactSpec(
                "papers/paper1/submission/P1_FINAL_FILE_NAMING_PLAN.md",
                True,
                "editorial_inputs/P1_FINAL_FILE_NAMING_PLAN.md",
            ),
            ArtifactSpec(
                "papers/paper1/submission/P1_UPLOAD_ORDER_CHECKLIST.md",
                True,
                "editorial_inputs/P1_UPLOAD_ORDER_CHECKLIST.md",
            ),
            ArtifactSpec(
                "papers/paper1/submission/P1_FINAL_SUBMISSION_PACKAGE_AUDIT_v1.md",
                True,
                "audit/P1_FINAL_SUBMISSION_PACKAGE_AUDIT_v1.md",
            ),
            ArtifactSpec(
                "papers/paper1/submission/P1_FINAL_EDITORIAL_SUBMISSION_ASSEMBLY_v1.md",
                True,
                "audit/P1_FINAL_EDITORIAL_SUBMISSION_ASSEMBLY_v1.md",
            ),
            ArtifactSpec(
                "papers/paper1/submission/P1_PUBLICATION_READY_VISUAL_AUDIT_v1.md",
                True,
                "audit/P1_PUBLICATION_READY_VISUAL_AUDIT_v1.md",
            ),
            ArtifactSpec(
                "papers/paper1/submission/P1_VISUAL_EDITORIAL_DECISION_v1.md",
                True,
                "audit/P1_VISUAL_EDITORIAL_DECISION_v1.md",
            ),
            ArtifactSpec(
                "papers/paper1/submission/P1_FINAL_AVAILABILITY_AUDIT_v1.md",
                True,
                "audit/P1_FINAL_AVAILABILITY_AUDIT_v1.md",
            ),
            ArtifactSpec(
                "papers/paper1/submission/P1_FINAL_AVAILABILITY_DECISION_v1.md",
                True,
                "audit/P1_FINAL_AVAILABILITY_DECISION_v1.md",
            ),
            ArtifactSpec(
                "papers/paper1/submission/P1_MANUSCRIPT_CHANGELOG_vfinal.md",
                True,
                "audit/P1_MANUSCRIPT_CHANGELOG_vfinal.md",
            ),
            ArtifactSpec(
                "papers/paper1/submission/P1_HUMAN_SUBMISSION_DECISION_PACKET_v1.md",
                True,
                "editorial_inputs/P1_HUMAN_SUBMISSION_DECISION_PACKET_v1.md",
            ),
            ArtifactSpec(
                "figures/p1_v2/P1_v2_inventory.json",
                True,
                "audit/P1_v2_inventory.json",
            ),
            ArtifactSpec(
                "figures/p1_v2/P1_v2_Fig01_Backbone_Model.svg",
                True,
                "journal_figures/P1_v2_Fig01_Backbone_Model.svg",
            ),
            ArtifactSpec(
                "figures/p1_v2/P1_v2_Fig02_Observation_Provenance_Control.svg",
                True,
                "journal_figures/P1_v2_Fig02_Observation_Provenance_Control.svg",
            ),
            ArtifactSpec(
                "figures/p1_v2/P1_v2_Fig03_Regimes_And_Inferential_Boundary.svg",
                True,
                "journal_figures/P1_v2_Fig03_Regimes_And_Inferential_Boundary.svg",
            ),
            ArtifactSpec(
                "figures/p1_v2/P1_v2_Fig04_Companion_And_Availability_Boundary.svg",
                True,
                "journal_figures/P1_v2_Fig04_Companion_And_Availability_Boundary.svg",
            ),
            ArtifactSpec(
                "data/contracts/p1_manuscript_submission_status_v1.json",
                True,
                "audit/p1_manuscript_submission_status_v1.json",
            ),
            ArtifactSpec(
                "release/p1_v2_arxiv/p1_v2_arxiv_manifest.json",
                True,
                "release_manifests/p1_v2_arxiv_manifest.json",
            ),
            ArtifactSpec(
                "release/p1_ancillary_pack/p1_ancillary_manifest.json",
                True,
                "release_manifests/p1_ancillary_manifest.json",
            ),
        ],
        "optional": [
            ArtifactSpec("papers/paper1/manuscript/P1_HIGHLIGHTS.md", False, "editorial_inputs/P1_HIGHLIGHTS.md"),
        ],
    },
    "p2": {
        "paper_label": "P2",
        "bundle_rel": "papers/paper2/submission_bundle",
        "adaptation_rel": "papers/paper2/submission/P2_JOURNAL_ADAPTATION.md",
        "required": [
            ArtifactSpec("papers/common/AI_USE_DISCLOSURE.md", True),
            ArtifactSpec("papers/common/JOURNAL_TARGET_MATRIX.md", True),
            ArtifactSpec("papers/common/SUBMISSION_MASTER_CHECKLIST.md", True),
            ArtifactSpec("papers/common/FINAL_SUBMISSION_AUDIT.md", True),
            ArtifactSpec("papers/paper2/README.md", True),
            ArtifactSpec("papers/paper2/manuscript/P2_MASTER.md", True),
            ArtifactSpec("papers/paper2/manuscript/P2_ABSTRACT.md", True),
            ArtifactSpec("papers/paper2/manuscript/P2_TITLE_PAGE.md", True),
            ArtifactSpec("papers/paper2/manuscript/P2_COVER_LETTER.md", True),
            ArtifactSpec("papers/paper2/figures/P2_CAPTIONS.md", True),
            ArtifactSpec("papers/paper2/figures/P2_FIGURE_INVENTORY.md", True),
            ArtifactSpec("papers/paper2/figures/P2_TABLE_INVENTORY.md", True),
            ArtifactSpec("papers/paper2/figures/P2_FIGURE_TABLE_SELECTION.md", True),
            ArtifactSpec("papers/paper2/figures/P2_SUBMISSION_ASSEMBLY_PLAN.md", True),
            ArtifactSpec("papers/paper2/submission/P2_DISCLOSURES.md", True),
            ArtifactSpec("papers/paper2/submission/P2_JOURNAL_ADAPTATION.md", True),
            ArtifactSpec("papers/paper2/submission/P2_DATA_CODE_AVAILABILITY_DRAFT.md", True),
            ArtifactSpec("papers/paper2/submission/P2_ETHICS_GOVERNANCE_DRAFT.md", True),
        ],
        "optional": [
            ArtifactSpec("papers/common/HUMAN_INPUTS_PACKET.md", False),
            ArtifactSpec("papers/common/REPO_RELEASE_AND_AVAILABILITY_PACKET.md", False),
            ArtifactSpec("papers/common/CROSS_PAPER_TERMINOLOGY.md", False),
            ArtifactSpec("papers/common/CROSS_PAPER_BOUNDARY_CHECK.md", False),
            ArtifactSpec("papers/common/REFERENCE_POLICY.md", False),
            ArtifactSpec("papers/common/FIGURE_STYLE_GUIDE.md", False),
            ArtifactSpec("papers/paper2/manuscript/P2_GRAPHICAL_ABSTRACT_NOTES.md", False),
            ArtifactSpec("papers/paper2/sources/P2_SOURCE_MAP.md", False),
            ArtifactSpec("papers/paper2/sources/P2_CLAIM_TO_SOURCE_MAP.md", False),
            ArtifactSpec("papers/paper2/sources/P2_REFERENCE_GAP_AUDIT.md", False),
            ArtifactSpec("papers/paper2/sources/P2_REFERENCE_STYLE_NOTES.md", False),
            ArtifactSpec("papers/paper2/submission/P2_HUMAN_INPUTS_FORM.md", False),
            ArtifactSpec("papers/paper2/submission/P2_RESPONSE_TO_REVIEWERS_SEED.md", False),
        ],
    },
}


def resolve_requested_papers(paper_arg: str) -> list[str]:
    lowered = paper_arg.lower()
    if lowered == "all":
        return ["p1", "p2"]
    if lowered not in PAPER_CONFIGS:
        raise ValueError(f"Unsupported paper selector: {paper_arg}")
    return [lowered]


def derive_bundle_relative_path(source_rel: str) -> Path:
    rel_path = Path(source_rel)
    parts = rel_path.parts
    if parts[:2] == ("papers", "common"):
        return Path("common").joinpath(*parts[2:])
    if len(parts) >= 3 and parts[0] == "papers" and parts[1].startswith("paper"):
        if len(parts) == 3:
            return Path(parts[2])
        return Path(parts[3]).joinpath(*parts[4:])
    raise ValueError(f"Cannot derive bundle destination for {source_rel}")


def artifact_destination(artifact: ArtifactSpec) -> Path:
    if artifact.bundle_rel is not None:
        return Path(artifact.bundle_rel)
    return derive_bundle_relative_path(artifact.source_rel)


def extract_backticked_value(file_path: Path, prefix: str) -> str:
    if not file_path.exists():
        return "not detected"
    for line in file_path.read_text(encoding="utf-8").splitlines():
        if line.strip().startswith(prefix):
            match = re.search(r"`([^`]+)`", line)
            if match:
                return match.group(1)
            return line.split(":", 1)[-1].strip()
    return "not detected"


def extract_audit_status(paper_label: str) -> str:
    audit_path = REPO_ROOT / "papers/common/FINAL_SUBMISSION_AUDIT.md"
    if not audit_path.exists():
        return "not detected"
    pattern = re.compile(rf"- `{paper_label}`: `([^`]+)`")
    match = pattern.search(audit_path.read_text(encoding="utf-8"))
    return match.group(1) if match else "not detected"


def write_manifest(
    bundle_dir: Path,
    paper_key: str,
    copied: list[tuple[str, str]],
    missing_required: list[str],
    missing_optional: list[str],
) -> None:
    config = PAPER_CONFIGS[paper_key]
    paper_label = config["paper_label"]
    target_journal = extract_backticked_value(
        REPO_ROOT / config["adaptation_rel"], "- Primary target journal:"
    )
    audit_status = extract_audit_status(paper_label)
    built_at = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
    copied_required = [src for src, _ in copied if src in {item.source_rel for item in config["required"]}]
    copied_optional = [src for src, _ in copied if src in {item.source_rel for item in config["optional"]}]

    lines = [
        "# Submission Bundle Manifest",
        "",
        f"- Paper: `{paper_label}`",
        f"- Built at (UTC): `{built_at}`",
        f"- Bundle path: `{bundle_dir.relative_to(REPO_ROOT)}`",
        f"- Primary target journal: `{target_journal}`",
        f"- Current final-audit status: `{audit_status}`",
        "",
        "## Build scope",
        "",
        "- This bundle contains only editorial artifacts copied from the current repo state.",
        "- No manuscript text was rewritten during bundle assembly.",
        "- No figures, tables, or scientific artifacts were generated by this script.",
        "",
        "## Copied required artifacts",
        "",
    ]
    if copied_required:
        lines.extend([f"- `{src}` -> `{dst}`" for src, dst in copied if src in copied_required])
    else:
        lines.append("- none")

    lines.extend(["", "## Copied optional artifacts", ""])
    if copied_optional:
        lines.extend([f"- `{src}` -> `{dst}`" for src, dst in copied if src in copied_optional])
    else:
        lines.append("- none")

    lines.extend(["", "## Missing required artifacts", ""])
    if missing_required:
        lines.extend([f"- `{path}`" for path in missing_required])
    else:
        lines.append("- none")

    lines.extend(["", "## Missing optional artifacts", ""])
    if missing_optional:
        lines.extend([f"- `{path}`" for path in missing_optional])
    else:
        lines.append("- none")

    lines.extend(
        [
            "",
            "## Notes",
            "",
            "- Run `preflight_submission_bundle.py` to detect unresolved editorial blockers.",
            "- The presence of copied files does not imply external-submission readiness.",
        ]
    )
    if paper_key == "p1":
        lines.extend(
            [
                "- This target-neutral bundle intentionally keeps the full arXiv source tree and the full ancillary contents outside `submission_bundle/`; only their frozen manifests are copied here.",
                "- The active P1_v2 manuscript embeds appendix material directly, while the current point6 freeze adds four separate vector figure-upload assets under `journal_figures/`.",
            ]
        )

    (bundle_dir / "MANIFEST.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_file_list(bundle_dir: Path, copied: list[tuple[str, str]]) -> None:
    lines = [f"{dst} <- {src}" for src, dst in copied]
    (bundle_dir / "FILE_LIST.txt").write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")


def write_bundle_readme(bundle_dir: Path, paper_key: str, copied: list[tuple[str, str]]) -> None:
    headings = sorted({Path(dst).parts[0] for _, dst in copied if Path(dst).parts})
    lines = [
        "# Submission Bundle README",
        "",
        f"- paper: `{PAPER_CONFIGS[paper_key]['paper_label']}`",
        f"- bundle path: `{bundle_dir.relative_to(REPO_ROOT)}`",
        "",
        "## Purpose",
        "",
        "This directory is the frozen target-neutral editorial submission bundle built from the current repo state.",
        "It is not the public software-release packet and it is not the full arXiv source bundle.",
        "",
        "## Top-level directories",
        "",
    ]
    lines.extend([f"- `{heading}/`" for heading in headings] or ["- none"])
    lines.extend(
        [
            "",
            "## Notes",
            "",
            "- `main_submission/` contains the compiled manuscript asset frozen for editorial packaging.",
            "- `journal_figures/` contains the frozen vector figure uploads for the active P1_v2 package.",
            "- `editorial_inputs/` contains portal-facing text surfaces that still require human confirmation where noted.",
            "- `audit/` contains the package audit, assembly decision, changelog, and machine-readable status contract.",
            "- `release_manifests/` links this bundle to the separately frozen arXiv source package and ancillary pack.",
        ]
    )
    (bundle_dir / "00README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def build_bundle_for_paper(paper_key: str) -> int:
    config = PAPER_CONFIGS[paper_key]
    bundle_dir = REPO_ROOT / config["bundle_rel"]
    if bundle_dir.exists():
        shutil.rmtree(bundle_dir)
    bundle_dir.mkdir(parents=True, exist_ok=True)

    copied: list[tuple[str, str]] = []
    missing_required: list[str] = []
    missing_optional: list[str] = []

    for artifact in [*config["required"], *config["optional"]]:
        source_path = REPO_ROOT / artifact.source_rel
        if not source_path.exists():
            if artifact.required:
                missing_required.append(artifact.source_rel)
            else:
                missing_optional.append(artifact.source_rel)
            continue

        bundle_rel = artifact_destination(artifact)
        destination_path = bundle_dir / bundle_rel
        destination_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source_path, destination_path)
        copied.append((artifact.source_rel, str(bundle_rel)))

    copied.sort(key=lambda item: item[1])
    missing_required.sort()
    missing_optional.sort()
    write_manifest(bundle_dir, paper_key, copied, missing_required, missing_optional)
    write_file_list(bundle_dir, copied)
    write_bundle_readme(bundle_dir, paper_key, copied)

    paper_label = config["paper_label"]
    print(f"[{paper_label}] bundle path: {bundle_dir.relative_to(REPO_ROOT)}")
    print(f"[{paper_label}] copied files: {len(copied)}")
    if missing_optional:
        print(f"[{paper_label}] missing optional artifacts: {len(missing_optional)}")
    if missing_required:
        print(f"[{paper_label}] missing required artifacts: {len(missing_required)}")
        for path in missing_required:
            print(f"  - missing required: {path}")
        return 1
    print(f"[{paper_label}] build complete")
    return 0


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Build an internal editorial submission bundle for P1 or P2."
    )
    parser.add_argument(
        "paper",
        choices=["p1", "p2", "all"],
        help="Paper bundle to build.",
    )
    return parser.parse_args(argv)


def main(argv: list[str]) -> int:
    args = parse_args(argv)
    exit_code = 0
    for paper_key in resolve_requested_papers(args.paper):
        exit_code = max(exit_code, build_bundle_for_paper(paper_key))
    return exit_code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
