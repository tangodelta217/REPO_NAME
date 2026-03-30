# Submission Bundle Spec

## Scope

This spec defines a minimal local tooling layer for editorial submission packaging.

It is:

- `docs-only`;
- local-only;
- editorial-only.

It does not touch scientific canon, runtime science code, or frozen release artifacts.

## Inputs

The tooling reads the current repo state from existing editorial artifacts.

### Common inputs

- `papers/common/AI_USE_DISCLOSURE.md`
- `papers/common/JOURNAL_TARGET_MATRIX.md`
- `papers/common/SUBMISSION_MASTER_CHECKLIST.md`
- `papers/common/FINAL_SUBMISSION_AUDIT.md`

### Paper 1 inputs

- `papers/paper1/manuscript/*`
- `papers/paper1/figures/*`
- `papers/paper1/submission/*`
- selected `papers/paper1/sources/*`

### Paper 2 inputs

- `papers/paper2/manuscript/*`
- `papers/paper2/figures/*`
- `papers/paper2/submission/*`
- selected `papers/paper2/sources/*`

The scripts do not pull data from the network and do not infer missing metadata from external sources.

## Outputs

### Build output

Per paper, the build script writes to:

- `papers/paper1/submission_bundle/`
- `papers/paper2/submission_bundle/`

Each bundle contains copied editorial files plus:

- `MANIFEST.md`
- `FILE_LIST.txt`

### Preflight output

The preflight script prints a local console summary and uses exit status to indicate pass/fail.

- exit code `0`: no missing required files and no blocking unresolved items detected
- exit code `1`: missing required files or blocking unresolved items detected

## Expected folder structure

Inside each `submission_bundle/`, copied files are grouped as:

- `common/`
- `README.md`
- `manuscript/`
- `figures/`
- `submission/`
- `sources/` when selected source/audit files exist

The builder copies only files that already exist.
It never fabricates figures, tables, release identifiers, or journal metadata.

## Build command

Run from repo root:

```bash
python papers/common/tools/build_submission_bundle.py p1
python papers/common/tools/build_submission_bundle.py p2
python papers/common/tools/build_submission_bundle.py all
```

## Preflight command

Run from repo root:

```bash
python papers/common/tools/preflight_submission_bundle.py p1
python papers/common/tools/preflight_submission_bundle.py p2
python papers/common/tools/preflight_submission_bundle.py all
```

## What build does

- reads the paper-specific editorial file map from the repo layout baked into the script;
- copies required and optional existing files into the paper bundle;
- writes `MANIFEST.md` with copied and missing artifacts;
- writes `FILE_LIST.txt` with source-to-bundle mappings;
- fails if any required source artifact is missing.

## What preflight checks

Per paper, preflight checks:

- abstract present;
- title page present;
- cover letter present;
- disclosures present;
- journal adaptation present;
- captions present;
- checklist present.

It also scans required editorial files for obvious unresolved tokens, including:

- `TBD`
- `TODO`
- `FIXME`
- `not clearly specified`
- `Pending human confirmation`

It distinguishes:

- `acceptable unresolved`
- `blocking unresolved`

Current design intent:

- `not clearly specified` remains acceptable when it reflects an unresolved journal-policy field carried conservatively from the imported memo;
- critical `TBD` or human-confirmation placeholders remain blocking for submission readiness.

## What the scripts do not guarantee

- They do not validate scientific correctness.
- They do not validate that the papers are clinically ready or externally submittable.
- They do not confirm journal policy against live websites.
- They do not create or export figure/table files.
- They do not resolve author metadata, funding, COI, data/code access posture, or ethics wording.
- They do not mark a package `ready` if critical blockers remain.

## Operational notes

- Use build to assemble a local internal bundle snapshot.
- Use preflight to detect obvious editorial gaps before external submission steps.
- If preflight fails, fix the underlying source files rather than editing bundle copies by hand.
