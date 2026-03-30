#!/usr/bin/env python3
from __future__ import annotations

import argparse
import re
import sys
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

from build_submission_bundle import PAPER_CONFIGS, REPO_ROOT, resolve_requested_papers

CHECKLIST_PATH = REPO_ROOT / "papers/common/SUBMISSION_MASTER_CHECKLIST.md"
BLOCKING_CHECKLIST_TBD = {
    "SMC-01",
    "SMC-05",
    "SMC-06",
    "SMC-08",
    "SMC-09",
    "SMC-10",
    "SMC-12",
}
ACCEPTABLE_CHECKLIST_TBD = {"SMC-07"}
ACCEPTABLE_CHECKLIST_OUT_OF_SCOPE_PREFIX = "OUT_OF_SCOPE"
TOKEN_PATTERNS = [
    ("FIXME", re.compile(r"\bFIXME\b", re.IGNORECASE)),
    ("TODO", re.compile(r"\bTODO\b", re.IGNORECASE)),
    ("TBD", re.compile(r"\bTBD\b")),
    ("not clearly specified", re.compile(r"not clearly specified", re.IGNORECASE)),
    ("Pending human confirmation", re.compile(r"Pending human confirmation", re.IGNORECASE)),
]


@dataclass(frozen=True)
class Issue:
    rel_path: str
    line_no: int
    token: str
    text: str
    level: str


def required_presence_paths(paper_key: str) -> dict[str, str]:
    if paper_key == "p1":
        return {
            "abstract": "papers/paper1/manuscript/P1_ABSTRACT.md",
            "title page": "papers/paper1/manuscript/P1_TITLE_PAGE.md",
            "cover letter": "papers/paper1/manuscript/P1_COVER_LETTER.md",
            "disclosures": "papers/paper1/submission/P1_DISCLOSURES.md",
            "journal adaptation": "papers/paper1/submission/P1_JOURNAL_ADAPTATION.md",
            "captions": "papers/paper1/figures/P1_CAPTIONS.md",
            "checklist": "papers/common/SUBMISSION_MASTER_CHECKLIST.md",
        }
    if paper_key == "p2":
        return {
            "abstract": "papers/paper2/manuscript/P2_ABSTRACT.md",
            "title page": "papers/paper2/manuscript/P2_TITLE_PAGE.md",
            "cover letter": "papers/paper2/manuscript/P2_COVER_LETTER.md",
            "disclosures": "papers/paper2/submission/P2_DISCLOSURES.md",
            "journal adaptation": "papers/paper2/submission/P2_JOURNAL_ADAPTATION.md",
            "captions": "papers/paper2/figures/P2_CAPTIONS.md",
            "checklist": "papers/common/SUBMISSION_MASTER_CHECKLIST.md",
        }
    raise ValueError(f"Unsupported paper key: {paper_key}")


def scan_text_issues(rel_path: str) -> list[Issue]:
    path = REPO_ROOT / rel_path
    if not path.exists():
        return []
    issues: list[Issue] = []
    for line_no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        for token, pattern in TOKEN_PATTERNS:
            if not pattern.search(line):
                continue
            level = "acceptable" if token == "not clearly specified" else "blocking"
            issues.append(Issue(rel_path, line_no, token, line.strip(), level))
    return issues


def parse_checklist_block(paper_label: str) -> list[Issue]:
    if not CHECKLIST_PATH.exists():
        return []
    text = CHECKLIST_PATH.read_text(encoding="utf-8").splitlines()
    block_header = f"## {paper_label} status snapshot"
    in_block = False
    issues: list[Issue] = []
    for line_no, line in enumerate(text, start=1):
        if line.strip() == block_header:
            in_block = True
            continue
        if in_block and line.startswith("## "):
            break
        if not in_block or not line.startswith("|"):
            continue
        parts = [part.strip() for part in line.strip().split("|")[1:-1]]
        if len(parts) != 4 or parts[0] == "item_id" or parts[0].startswith("---"):
            continue
        item_id, item, status, notes = [part.strip("` ") for part in parts]
        if status == "PASS":
            continue
        if status.startswith(ACCEPTABLE_CHECKLIST_OUT_OF_SCOPE_PREFIX):
            issues.append(
                Issue(
                    "papers/common/SUBMISSION_MASTER_CHECKLIST.md",
                    line_no,
                    f"checklist {status}",
                    f"{item_id} {item}: {notes}",
                    "acceptable",
                )
            )
            continue
        if status == "TBD":
            level = "acceptable" if item_id in ACCEPTABLE_CHECKLIST_TBD else "blocking"
            issues.append(
                Issue(
                    "papers/common/SUBMISSION_MASTER_CHECKLIST.md",
                    line_no,
                    f"checklist {status}",
                    f"{item_id} {item}: {notes}",
                    level,
                )
            )
        elif status == "FAIL":
            issues.append(
                Issue(
                    "papers/common/SUBMISSION_MASTER_CHECKLIST.md",
                    line_no,
                    f"checklist {status}",
                    f"{item_id} {item}: {notes}",
                    "blocking",
                )
            )
    return issues


def aggregate_issues(issues: list[Issue]) -> list[str]:
    grouped: dict[str, list[Issue]] = defaultdict(list)
    for issue in issues:
        grouped[issue.rel_path].append(issue)

    lines: list[str] = []
    for rel_path in sorted(grouped):
        file_issues = grouped[rel_path]
        lines.append(f"- `{rel_path}`: {len(file_issues)} hit(s)")
        for sample in file_issues[:3]:
            lines.append(f"  - line {sample.line_no} [{sample.token}]: {sample.text}")
    return lines


def run_preflight_for_paper(paper_key: str) -> int:
    config = PAPER_CONFIGS[paper_key]
    paper_label = config["paper_label"]

    missing_required: list[str] = []
    for label, rel_path in required_presence_paths(paper_key).items():
        if not (REPO_ROOT / rel_path).exists():
            missing_required.append(f"{label}: {rel_path}")

    issues: list[Issue] = []
    for rel_path in required_presence_paths(paper_key).values():
        if rel_path == "papers/common/SUBMISSION_MASTER_CHECKLIST.md":
            continue
        issues.extend(scan_text_issues(rel_path))
    issues.extend(parse_checklist_block(paper_label))

    blocking = [issue for issue in issues if issue.level == "blocking"]
    acceptable = [issue for issue in issues if issue.level == "acceptable"]

    print(f"== {paper_label} submission preflight ==")
    if missing_required:
        print("Required file presence: FAIL")
        for item in missing_required:
            print(f"  - missing: {item}")
    else:
        print("Required file presence: OK")

    print("")
    print(f"Blocking unresolved: {len(blocking)}")
    if blocking:
        for line in aggregate_issues(blocking):
            print(line)
    else:
        print("- none")

    print("")
    print(f"Acceptable unresolved: {len(acceptable)}")
    if acceptable:
        for line in aggregate_issues(acceptable):
            print(line)
    else:
        print("- none")

    if missing_required or blocking:
        print("")
        print(f"Result: FAIL for {paper_label}")
        print("Reason: missing required editorial artifacts or unresolved critical blockers remain.")
        return 1

    print("")
    print(f"Result: PASS for {paper_label}")
    return 0


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run a local editorial preflight for a paper submission bundle."
    )
    parser.add_argument(
        "paper",
        choices=["p1", "p2", "all"],
        help="Paper package to inspect.",
    )
    return parser.parse_args(argv)


def main(argv: list[str]) -> int:
    args = parse_args(argv)
    exit_code = 0
    for index, paper_key in enumerate(resolve_requested_papers(args.paper)):
        if index:
            print("")
        exit_code = max(exit_code, run_preflight_for_paper(paper_key))
    return exit_code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
