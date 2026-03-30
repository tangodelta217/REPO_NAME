# P1 Portal Upload Map

## Purpose

Freeze the operable portal-facing map for the `P1_v2` submission package without confusing it with public software release or archive closure.

## Evidence Established

- The active manuscript asset is `papers/paper1/p1_v2/P1_v2_main.pdf`.
- The active source manuscript is `papers/paper1/p1_v2/P1_v2_main.tex`.
- The active manuscript embeds its appendices directly and does not currently depend on separate standalone figure uploads.
- The repo-local package still contains human-gated declaration fields and portal-entry confirmations.

## Working Hypothesis

- The cleanest upload map is to treat `P1_v2_main.pdf` as the main manuscript upload asset and to treat title-page, cover-letter, disclosures, and availability wording as editorial inputs rather than as scientific surfaces.

## Design Decision

- `main text = compiled manuscript PDF`
- `appendices = embedded in the compiled manuscript`
- `source bundle = separate arXiv-facing package`
- `ancillary = separate governed companion pack`

## Status Key

- `frozen in repo`
- `human confirmation still required`
- `not a current upload asset`

## Upload Map

| portal package block | local source of truth | current status | portal action | note |
|---|---|---|---|---|
| `main manuscript file` | `papers/paper1/p1_v2/P1_v2_main.pdf` | `frozen in repo` | upload as the main manuscript asset | This is the active compiled manuscript surface for the current package. |
| `title page metadata` | `papers/paper1/manuscript/P1_TITLE_PAGE.md` | `human confirmation still required` | transfer metadata after final author/declaration confirmation | Title, authors, affiliations, and counts are frozen locally, but final declaration fields still need human confirmation. |
| `abstract field if portal requires direct entry` | `papers/paper1/manuscript/P1_ABSTRACT.md` | `frozen in repo` | paste or transfer directly | The abstract surface is frozen in the current package. |
| `cover letter` | `papers/paper1/manuscript/P1_COVER_LETTER.md` | `human confirmation still required` | upload or paste after signer confirmation | The letter is editorially frozen, but the corresponding-author signature remains pending. |
| `declarations` | `papers/paper1/submission/P1_DISCLOSURES.md` | `human confirmation still required` | transfer after funding/COI/AI route confirmation | Do not invent final declaration values from the repo. |
| `data/code availability` | `papers/paper1/submission/P1_DATA_CODE_AVAILABILITY_DRAFT.md` | `human confirmation still required` | choose one final route and transfer it | Repository URL, release tag, archive identifier, and access posture remain unresolved. |
| `appendix material` | embedded in `papers/paper1/p1_v2/P1_v2_main.pdf` | `frozen in repo` | do not upload separately unless a portal explicitly requires it | Appendix A, B, and C are already inside the compiled manuscript. |
| `proof appendix extended companion` | `release/p1_ancillary_pack/` | `not a current upload asset` | use only if an ancillary/supplementary route is explicitly chosen | The main manuscript already contains the bounded proof appendix surface it needs. |
| `standalone figure files` | none in active `P1_v2` source | `not a current upload asset` | do not manufacture figure uploads from old planning docs | The live manuscript currently contains no `\includegraphics`. |
| `standalone table files` | none in active `P1_v2` source | `not a current upload asset` | do not export separate table files unless a later human decision changes the package | Tables are embedded directly in the manuscript source. |
| `arXiv source package` | `release/p1_v2_arxiv/` | `frozen in repo` | keep separate from the target-neutral portal bundle | This is the clean source-compilation package, not the main submission upload bundle. |
| `ancillary companion pack` | `release/p1_ancillary_pack/` | `frozen in repo` | upload only if the portal allows or requests ancillary companion material | The pack is bounded and manifest-driven. |

## Manual Checks Still Required

- corresponding-author signature
- final funding wording
- final conflict-of-interest wording
- final AI-use route
- final data/code availability route
- portal-side confirmation of whether ancillary upload is allowed or needed
- any portal field that is not already frozen locally

## Speculation

- A later venue-specific upload may rename files or require field-by-field pasting, but that should not change the frozen repo-side package classification above.
