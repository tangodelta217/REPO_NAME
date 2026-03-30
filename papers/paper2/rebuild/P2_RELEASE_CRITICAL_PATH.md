# P2 Release Critical Path

## Binary Status

Paper 2 public preprint release is feasible if the required external roots are recovered in a contract-valid form.

If those roots are not recovered, release remains blocked.

## Short Changelog

1. Ranked the external inputs by what they unlock in the public-release path.
2. Converted the generator chain into a same-day execution checklist.

## Critical Path By Objective

### 1. Minimum public empirical surface

Required external roots:

- `<external_freeze_dir>`
- `<external_analysis_bundle_dir>`
- `<external_ranking_bundle_dir>`
- `<external_synthetic_recovery_bundle_dir>`
- `<external_collection_root>`

Missing artifacts that unlock this surface:

- `paper2_acceptance_snapshot.json`
- `paper2_acceptance_table.csv`
- `paper2_threshold_note.md`

Why these are the minimum:

- `paper2_acceptance_snapshot.json` and `paper2_acceptance_table.csv` are the first repo-defined artifacts that expose a release-shaped empirical governance surface rather than only architecture notes.
- `paper2_threshold_note.md` carries the explicit research-only threshold wording that keeps those outputs conservative and non-clinical.

### 2. Real figures

Required external roots:

- `<external_cohort_freeze_dir>`
- `<external_ranking_bundle_dir>`
- `<external_collection_root>`

Missing artifacts that unlock real figure staging:

- `treatment_provenance_manifest.json`
- `observed_treatment_replay_windows.csv`
- `ranking_stability_table.csv`
- `ranking_block_reasons.csv`
- `paper2_ranking_report.md`
- `paper2_acceptance_snapshot.json`
- `paper2_acceptance_table.csv`

Why:

- provenance, replay-window, ranking, and blocked-state figures all depend on real ranking outputs;
- governance-state figures depend on the acceptance snapshot or acceptance table.

### 3. Results rewrite

Required external roots:

- `<external_freeze_dir>`
- `<external_cohort_freeze_dir>`
- `<external_collection_root>`

Missing artifacts that unlock a non-circular Results section:

- `paper2_acceptance_snapshot.json`
- `paper2_acceptance_table.csv`
- `ranking_stability_table.csv`
- `ranking_block_reasons.csv`
- `treatment_provenance_manifest.json`
- `observed_treatment_replay_windows.csv`

Why:

- the acceptance outputs provide the minimum empirical reporting surface;
- the ranking outputs are needed if the ranking section remains in the main text.

### 4. Ranking section

Required external roots:

- `<external_cohort_freeze_dir>`
- `<external_ranking_bundle_dir>`

Missing artifacts that unlock it:

- `treatment_provenance_manifest.json`
- `observed_treatment_replay_windows.csv`
- `ranking_stability_table.csv`
- `ranking_block_reasons.csv`
- `paper2_ranking_report.md`

Why:

- without these files the manuscript can only make circular or placeholder ranking statements.

### 5. Final release package

Required external roots:

- `<external_collection_root>`
- `<external_release_dir>`

Missing artifacts that unlock final packaging:

- `paper2_release_manifest.json`
- `paper2_release_checksums_sha256.txt`

Why:

- these are the final release-layer integrity artifacts;
- they do not substitute for the empirical surface, but they are required to ship a self-contained release package.

## Priority Ranking Of External Inputs

| Priority | External input | Why it is critical | If missing |
| --- | --- | --- | --- |
| 1 | `<external_cohort_freeze_dir>` | required by ranking and synthetic recovery; foundation for real figures and ranking evidence | ranking section and figure program stay blocked |
| 2 | `<external_freeze_dir>` | required by the exact current acceptance-snapshot CLI | minimum empirical surface cannot be generated |
| 3 | `<external_analysis_bundle_dir>` | required for acceptance snapshot and release assembly | governance surface cannot validate |
| 4 | `<external_ranking_bundle_dir>` | required for acceptance snapshot, figures, and ranking section | ranking remains circular or absent |
| 5 | `<external_synthetic_recovery_bundle_dir>` | required by acceptance snapshot and release assembly | governance bundle set is incomplete |
| 6 | `<external_collection_root>` | required for manifest assembly and release building | no validated release package can be materialized |
| 7 | `<external_canonical_bundle_root_or_manifest>` | fallback only if freeze roots are gone | regeneration may become impossible if also absent |

## Same-Day Execution Checklist Once Roots Exist

1. Verify that the recovered roots actually exist and match the required filenames exactly.
2. Verify that the cohort-freeze and freeze-compatible roots belong to the same intended Paper 2 release family.
3. If bundle roots do not already exist, generate:
   - `analysis_bundle/`
   - `ranking_bundle/`
   - `synthetic_recovery_bundle/`
4. Confirm that each generated bundle contains `artifact_bundle_provenance.json`.
5. Assemble `<external_collection_root>` with `assemble_paper2_acceptance_input`.
6. Generate:
   - `paper2_acceptance_snapshot.json`
   - `paper2_acceptance_table.csv`
   - `paper2_threshold_note.md`
7. Freeze the release package to produce:
   - `paper2_release_manifest.json`
   - `paper2_release_checksums_sha256.txt`
8. Only after those artifacts validate should the manuscript be rewritten around public outputs.

## Practical Feasibility Rules

### Feasible

Public preprint release becomes feasible if all of the following hold:

1. a valid cohort freeze root is recovered;
2. a valid freeze-compatible governance root is recovered;
3. the three required bundle roots can be generated or are already preserved;
4. the collection root can be assembled and validated;
5. the acceptance snapshot outputs and ranking outputs are real and stageable.

### Still blocked

Public preprint release remains blocked if any one of the following is true:

1. the cohort freeze root is absent and cannot be regenerated;
2. the freeze-compatible governance root is absent and no equivalent surface exists for the current CLI contract;
3. the canonical bundle source needed for regeneration is institutionally unavailable;
4. the ranking outputs cannot be generated from the recovered cohort freeze;
5. the acceptance snapshot outputs cannot be generated from the recovered freeze-compatible root.

## Tightest Minimal Unlock Set

For the minimum public empirical surface alone, the smallest missing artifact set is:

- `paper2_acceptance_snapshot.json`
- `paper2_acceptance_table.csv`
- `paper2_threshold_note.md`

For a genuinely public Paper 2 preprint with real figures and a retained ranking section, that minimal set expands to:

- `paper2_acceptance_snapshot.json`
- `paper2_acceptance_table.csv`
- `paper2_threshold_note.md`
- `treatment_provenance_manifest.json`
- `observed_treatment_replay_windows.csv`
- `ranking_stability_table.csv`
- `ranking_block_reasons.csv`
- `paper2_ranking_report.md`

## Bottom Line

If the external freeze roots are recovered, a real public preprint becomes feasible.

If they are not recovered, the release remains blocked and no amount of PDF cleanup changes that.
