# P2 External Freeze Handoff Request

## Purpose

This is the human-readable request to the owner of the real Paper 2 freeze and export environment.

The ask is not for a prettier PDF.

The ask is for the missing external roots required to produce a scientifically valid public-release package.

## Short Changelog

1. Converted the repo-side generator contracts into a concrete external recovery request.
2. Split the request into mandatory roots, optional convenience exports, and same-day execution items.

## Request Summary

Please recover or provide the real Paper 2 external freeze and bundle roots needed to generate the missing public-release artifacts.

The current repo-visible checkout contains the generator code but not the frozen inputs required to produce the true release outputs.

## What Needs To Be Provided

### A. Cohort freeze root

Please provide one valid Paper 2 cohort freeze root containing:

- `cohort_freeze_manifest.json`
- `patient_index.csv`
- `cluster_manifest.csv`
- `cohort_adjudication_table.csv`
- `cohort_analysis_population_table.csv`
- `cohort_exclusion_log.csv`
- `cohort_denominator_summary.csv`

This root is needed to generate:

- `treatment_provenance_manifest.json`
- `observed_treatment_replay_windows.csv`
- `ranking_stability_table.csv`
- `ranking_block_reasons.csv`
- `paper2_ranking_report.md`
- the synthetic-recovery bundle

### B. Freeze-compatible governance root

Please provide one freeze-compatible root with the exact filenames currently required by the acceptance-snapshot CLI:

- `freeze_manifest.json`
- `adjudication_table.csv`
- `analysis_population_table.csv`
- `exclusion_log.csv`

This is needed to generate:

- `paper2_acceptance_snapshot.json`
- `paper2_acceptance_table.csv`
- `paper2_threshold_note.md`

Important:

- the current code path does not accept only the cohort-freeze filenames here;
- if no such freeze-compatible root exists externally, please say so explicitly.

### C. Upstream canonical bundle source, only if the freeze roots themselves are gone

If the freeze roots are no longer preserved, please provide the canonical bundle collection or manifest needed to regenerate them.

Each bundle must resolve to:

- `patient_longitudinal.json`
- `qc_summary.json`
- `blocked_cases.json`
- `provenance_manifest.json`
- `raw_bundle_manifest.json`

If these are controlled-access or institutionally restricted, please say so explicitly.

### D. If bundle roots already exist, provide them directly

If these were already generated in the external environment, providing them directly is preferable:

- `analysis_bundle/`
- `ranking_bundle/`
- `synthetic_recovery_bundle/`

Each bundle should include its own:

- `artifact_bundle_provenance.json`

This bypasses unnecessary regeneration risk.

## Preferred Delivery Form

Preferred, in order:

1. Read-only directory roots preserving filenames exactly.
2. Tarballs or zip archives preserving the directory layout exactly.
3. A staging path plus a manifest of expected contents and checksums.

Not sufficient on their own:

- screenshots
- PDFs
- slide decks
- markdown summaries without the concrete CSV or JSON outputs

## Minimum Acceptable External Package

The minimum acceptable external handoff is:

1. one valid cohort freeze root;
2. one valid freeze-compatible governance root;
3. either:
   - the already-generated analysis, ranking, and synthetic-recovery bundle roots; or
   - the upstream canonical bundle source needed to regenerate them;
4. confirmation that the surfaces belong to the same frozen Paper 2 release family.

## Exact Questions To Answer In The Handoff

Please answer these explicitly:

1. Do the real Paper 2 cohort freeze root and freeze-compatible governance root still exist?
2. If yes, what are their exact preserved directory roots?
3. If not, do the canonical bundle roots still exist so they can be regenerated?
4. Are any required inputs institutionally unavailable or access-restricted?
5. Do pre-generated bundle roots already exist for:
   - analysis
   - ranking
   - synthetic recovery
6. Are the roots all from the same intended release family or freeze label?
7. Can the owner also provide the final released root after generation, or only the upstream roots?

## Commands The External Owner Would Need To Run

If the roots exist and regeneration is allowed, the repo-side execution contract is:

```bash
python -m myopia_twin.cli.run_paper2_analysis <external_freeze_or_cohort_freeze_dir> --output-dir <external_analysis_bundle_dir>

python -m myopia_twin.cli.run_paper2_ranking <external_cohort_freeze_dir> --output-dir <external_ranking_bundle_dir>

python -m myopia_twin.cli.run_paper2_synthetic_recovery <external_cohort_freeze_dir> --output-dir <external_synthetic_recovery_bundle_dir>

python -m myopia_twin.cli.assemble_paper2_acceptance_input \
  --analysis-bundle <external_analysis_bundle_dir> \
  --ranking-bundle <external_ranking_bundle_dir> \
  --synthetic-recovery-bundle <external_synthetic_recovery_bundle_dir> \
  --output-root <external_collection_root>

python -m myopia_twin.cli.build_paper2_threshold_note \
  <external_freeze_dir> \
  <external_collection_root> \
  --config-path config/paper2_acceptance_v1.json \
  --output-dir <external_collection_root>

python -m myopia_twin.cli.freeze_paper2_release \
  --collection-root <external_collection_root> \
  --output-release-dir <external_release_dir>
```

## If The Owner Cannot Provide The Roots

Please respond with one of these explicit outcomes:

- `ROOTS_PRESERVED_AND_ACCESSIBLE`
- `ROOTS_PRESERVED_BUT_RESTRICTED`
- `ROOTS_NOT_PRESERVED_BUT_REGENERABLE`
- `ROOTS_NOT_PRESERVED_AND_NOT_REGENERABLE`

That binary answer matters more than cosmetic progress on the manuscript.

## Why This Matters

Without these external roots:

- the missing release artifacts cannot be recreated honestly;
- the current Paper 2 Results surface stays underpowered;
- figure callouts cannot point to real staged assets;
- the public preprint remains blocked on scientific-release grounds, not typography.
