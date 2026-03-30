# P2 Frozen Artifact Recovery Matrix

Date: `2026-03-27`

## Legend

- `Importance`: how critical the artifact is for a genuine public preprint
- `Exact recovery`: likelihood that the already-generated artifact can still be found locally
- `Release-equivalent regeneration`: likelihood of regenerating the real missing artifact from current repo-visible materials
- `Technical generation`: whether the repo contains an explicit builder for the artifact name

## Matrix

| Rank | Artifact | Status | Importance | Exact recovery | Release-equivalent regeneration | Technical generation | Public-preprint value |
|---|---|---|---|---|---|---|---|
| 1 | `paper2_acceptance_snapshot.json` | `PIPELINE_EXISTS_BUT_OUTPUT_MISSING` | `critical` | `very low` | `low` | `yes` | needed for a public governance-state result surface |
| 2 | `paper2_acceptance_table.csv` | `PIPELINE_EXISTS_BUT_OUTPUT_MISSING` | `critical` | `very low` | `low` | `yes` | needed for main-text empirical table recovery |
| 3 | `treatment_provenance_manifest.json` | `PIPELINE_EXISTS_BUT_OUTPUT_MISSING` | `critical` | `very low` | `low` | `yes` | needed to support provenance-aware replay claims |
| 4 | `observed_treatment_replay_windows.csv` | `PIPELINE_EXISTS_BUT_OUTPUT_MISSING` | `critical` | `very low` | `low` | `yes` | needed for replay-window empirical reporting |
| 5 | `ranking_stability_table.csv` | `PIPELINE_EXISTS_BUT_OUTPUT_MISSING` | `critical` | `very low` | `low` | `yes` | needed for public ranking claims in title/results |
| 6 | `ranking_block_reasons.csv` | `PIPELINE_EXISTS_BUT_OUTPUT_MISSING` | `critical` | `very low` | `low` | `yes` | needed to preserve non-causal caveat channels |
| 7 | `paper2_ranking_report.md` | `PIPELINE_EXISTS_BUT_OUTPUT_MISSING` | `high` | `very low` | `low` | `yes` | useful public narrative companion for ranking bundle |
| 8 | `paper2_threshold_note.md` | `PIPELINE_EXISTS_BUT_OUTPUT_MISSING` | `high` | `very low` | `low` | `yes` | needed for threshold non-approval wording |
| 9 | `paper2_release_manifest.json` | `PIPELINE_EXISTS_BUT_OUTPUT_MISSING` | `high` | `very low` | `very low` | `yes` | needed for public reproducibility chain |
| 10 | `paper2_release_checksums_sha256.txt` | `PIPELINE_EXISTS_BUT_OUTPUT_MISSING` | `high` | `very low` | `very low` | `yes` | needed to make the release package auditable |

## Notes On Ranking

- `paper2_acceptance_snapshot.json` and `paper2_acceptance_table.csv` rank highest because they are the most compact route to a public empirical surface.
- The ranking-bundle outputs rank equally high because the current manuscript title and argument depend on them directly.
- The final release manifest and checksum file rank lower in recovery order only because they depend on all earlier layers already existing.

## Recovery Interpretation

### Exact recovery

All 10 artifacts currently score `very low` on exact recovery because:

- exact filename search returned nothing;
- no symlinks exist;
- no hidden staged collection or release root exists;
- no local git history is available.

### Release-equivalent regeneration

The repo contains working builders, but real regeneration remains `low` or `very low` because the required upstream frozen inputs are themselves absent.

What exists:

- example raw bundle data
- test fixtures
- smoke outputs

What does not exist:

- the actual staged Paper 2 cohort freeze
- the actual analysis, ranking, and synthetic-recovery bundles
- the assembled acceptance-input collection

## Unlock Outlook

The current repo is **not** plausibly one hidden-directory search away from public release.

The plausible unlock path is:

1. recover or stage the real freeze and bundle roots;
2. generate the missing acceptance and release artifacts from those roots;
3. only then rebuild the public preprint evidence chain.
