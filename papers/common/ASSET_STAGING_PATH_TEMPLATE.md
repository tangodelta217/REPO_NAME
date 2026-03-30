# Asset Staging Path Template

## Status

No authoritative staging path exists in the current repo state.

Until this template is completed by a human operator, there is no authoritative staging root for final figure/table assets.

## Completion rule

- Do not treat any repo folder, Desktop folder, temporary export directory, cloud-sync folder, or `submission_bundle/` path as authoritative unless it is written here.
- Do not let Codex infer a staging location from partial exports or screenshots.
- Human export must happen before Codex performs any later staging or copy step.

## Human declaration

### Global

| field | value to fill |
|---|---|
| authoritative staging root | `<absolute-path-confirmed-by-human>` |
| location type | `<inside-repo or outside-repo>` |
| date of export | `<YYYY-MM-DD>` |
| operator | `<name>` |
| notes | `<optional>` |

### Per-paper staging

| paper | required set covered | per-paper staging folder | export format chosen |
|---|---|---|---|
| `P1` | `Fig 1-4; Table 1-4` | `<folder under authoritative staging root>` | `<one format or per-asset-class format>` |
| `P2` | `Figure 2-5; Table 4` | `<folder under authoritative staging root>` | `<one format or per-asset-class format>` |

## Recording rule

After this template is completed:

- every `staged path` entered in `papers/paper1/figures/P1_EXPORT_CHECKLIST.md` must resolve under the declared `P1` staging folder;
- every `staged path` entered in `papers/paper2/figures/P2_EXPORT_CHECKLIST.md` must resolve under the declared `P2` staging folder;
- filenames and extensions must match the human export decisions actually used.

## Boundary note

This template records staging metadata only.
It does not create files, validate export quality, or replace the human export step.
