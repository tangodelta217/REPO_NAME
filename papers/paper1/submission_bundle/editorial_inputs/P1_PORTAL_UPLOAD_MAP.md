# P1 Portal Upload Map

## Purpose

Freeze the operable portal-facing map for the `P1_v2` package after the point7 availability-wording freeze.

## Evidence Established

- The main manuscript upload asset is `papers/paper1/p1_v2/P1_v2_main.pdf`.
- The appendices remain embedded in the manuscript PDF.
- Four publication-ready SVG figures now exist as journal-upload assets under `figures/p1_v2/`.
- The active tables remain manuscript-embedded rather than separate upload files.

## Design Decision

- `main manuscript = compiled PDF`
- `appendices = embedded`
- `journal-upload figures = 4 SVG assets`
- `tables = embedded in manuscript`
- `source bundle = separate arXiv-facing package`
- `ancillary = separate governed companion pack`

## Upload Map

| portal package block | local source of truth | current status | portal action | note |
|---|---|---|---|---|
| `main manuscript file` | `papers/paper1/p1_v2/P1_v2_main.pdf` | `frozen in repo` | upload as the main manuscript asset | Active compiled manuscript surface. |
| `figure file 1` | `figures/p1_v2/P1_v2_Fig01_Backbone_Model.svg` | `frozen in repo` | upload as journal figure asset | Vector export preserved. |
| `figure file 2` | `figures/p1_v2/P1_v2_Fig02_Observation_Provenance_Control.svg` | `frozen in repo` | upload as journal figure asset | Vector export preserved. |
| `figure file 3` | `figures/p1_v2/P1_v2_Fig03_Regimes_And_Inferential_Boundary.svg` | `frozen in repo` | upload as journal figure asset | Vector export preserved. |
| `figure file 4` | `figures/p1_v2/P1_v2_Fig04_Companion_And_Availability_Boundary.svg` | `frozen in repo` | upload as journal figure asset | Vector export preserved. |
| `title page metadata` | `papers/paper1/manuscript/P1_TITLE_PAGE.md` | `human confirmation still required` | transfer after final author/declaration confirmation | Use together with `P1_HUMAN_SUBMISSION_DECISION_PACKET_v1.md`. |
| `abstract field if direct entry is required` | `papers/paper1/manuscript/P1_ABSTRACT.md` | `frozen in repo` | paste or transfer directly | Abstract surface remains frozen. |
| `cover letter` | `papers/paper1/manuscript/P1_COVER_LETTER.md` | `human confirmation still required` | upload or paste after signer confirmation | Signature remains pending. |
| `declarations` | `papers/paper1/submission/P1_DISCLOSURES.md` | `frozen wording plus human values pending` | transfer after funding/COI/AI confirmation | Use the frozen wording family; add only human-confirmed values. |
| `data/code availability` | `papers/paper1/submission/P1_DATA_CODE_AVAILABILITY_DRAFT.md` | `frozen holding wording plus human route pending` | choose the final route only after human confirmation | The current frozen route is a pre-submission holding statement, not a public-release claim. |
| `human decision packet` | `papers/paper1/submission/P1_HUMAN_SUBMISSION_DECISION_PACKET_v1.md` | `ready in repo` | use as the final pre-portal decision form | Covers signoff, disclosures, availability route, URL/tag disclosure, and portal-only fields. |
| `tables` | embedded in `papers/paper1/p1_v2/P1_v2_main.pdf` | `frozen in repo` | do not upload separately unless a portal explicitly requires it | Current table set is manuscript-embedded. |
| `arXiv source package` | `release/p1_v2_arxiv/` | `frozen in repo` | keep separate from the main portal package | Clean source-compilation package only. |
| `ancillary companion pack` | `release/p1_ancillary_pack/` | `frozen in repo` | upload only if ancillary upload is allowed or required | Governed companion surface, not the main manuscript. |

## Manual Checks Still Required

- corresponding-author signature
- final funding wording
- final conflict-of-interest wording
- final AI-use route
- final data/code availability route
- public repository URL disclosure decision
- release tag disclosure decision
- portal-side confirmation of ancillary use and any extra metadata fields
