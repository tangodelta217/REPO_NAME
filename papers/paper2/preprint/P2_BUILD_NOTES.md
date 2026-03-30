# P2 Build Notes

Date: `2026-03-26`
Status: `compiled and locally validated`

## Build Path

- chosen path: `LaTeX`
- engine target: `latexmk` with `xelatex`
- reason:
  - repo-local LaTeX toolchain is available;
  - `P1` already has a validated arXiv-style `.tex` source bundle;
  - direct LaTeX is the closest route to the validated `P1` visual surface.

## Source Inputs

- `papers/paper2/manuscript/P2_PREPRINT_MASTER_v2.md`
- `papers/paper2/rebuild/P2_VISUAL_SPEC_FROM_P1.md`
- `papers/paper2/rebuild/P2_MAIN_TEXT_VISUAL_PLAN.md`
- `preprints/arxiv_p1/source_bundle/P1_arxiv_v1.tex`
- `preprints/arxiv_p1/final_pdf/P1_arxiv_v1.pdf`

## Files Intended In This Pass

- `papers/paper2/preprint/P2_preprint_arxiv_style.tex`
- `papers/paper2/preprint/P2_preprint_arxiv_style.pdf`

## Compile Result

- compile command:
  - `latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error P2_preprint_arxiv_style.tex`
- result:
  - `success`
- output:
  - `papers/paper2/preprint/P2_preprint_arxiv_style.pdf`
- final PDF profile:
  - `12` pages
  - letter paper (`612 x 792 pts`)
  - embedded Latin Modern fonts
  - `JavaScript: no`
- log status:
  - no `Overfull \hbox` warnings remain
  - one residual `Underfull \hbox` remains in the dense `Table 4` page
  - `xdvipdfmx` emits `Object @page.1 already defined`; the PDF still compiles cleanly and opens correctly

## Step Changelog

### Step 1

- detected repo-native publication path;
- confirmed `latexmk` plus `pdflatex/xelatex/lualatex` availability;
- selected direct LaTeX to match `P1`.

### Step 2

- created a new `P2` preprint LaTeX source based on the validated `P1` structural pattern;
- kept `11pt article`, `1in` margins, unnumbered section commands with manual numbering, dense paragraph spacing, and end-loaded integrated figures and tables.

### Step 3

- omitted unresolved author and declaration metadata from the visible title page;
- preserved one clean preprint note and one clean deferred-front-matter note instead of surfacing placeholders.

### Step 4

- staged four integrated figure placeholders because the frozen release-backed visual artifacts are not repo-visible in the current checkout;
- staged one real main-text table (`Table 4`) from local boundary documents.

### Step 5

- compiled the `P2` preprint with `latexmk` plus `xelatex`;
- tightened placeholder boxes and `Table 4` until no overfull boxes remained;
- visually checked the title page and the integrated-figures / main-text-tables tail pages against the `P1` rhythm target.

## Frozen-Artifact Dependencies Still Blocking Final Figure Materialization

- `treatment_provenance_manifest.json`
- `observed_treatment_replay_windows.csv`
- `ranking_block_reasons.csv`
- `paper2_acceptance_snapshot.json`
- `paper2_acceptance_table.csv`
- `ranking_stability_table.csv`
- `paper2_ranking_report.md`

## Validation To Run

- compile with `latexmk -xelatex -interaction=nonstopmode -halt-on-error`
- inspect build log for `Overfull \hbox` or hard errors
- inspect the generated PDF for page rhythm, title-page balance, caption breaks, and table crowding

## Validation Run In This Pass

- `latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error P2_preprint_arxiv_style.tex`
- `pdfinfo P2_preprint_arxiv_style.pdf`
- `pdffonts P2_preprint_arxiv_style.pdf`
- repo-local image checks of:
  - title page
  - integrated-figures section
  - `Table 4` page

## Remaining Visual Defects

- The title page is intentionally sparser than `P1` because author, affiliation, and corresponding-author metadata remain unresolved and were omitted rather than shown as placeholders.
- `Figures 2-5` are still placeholder panels rather than final release-backed visuals because the frozen artifacts are not repo-visible.
- `Table 4` remains dense because it keeps the full claims boundary in main text instead of pushing that material into supplement-like notes.
- One residual underfull warning remains on the `Table 4` page, but it does not produce visible overflow in the compiled PDF.

## Deferred To Later Journal-Facing Pass

- ORCID
- ethics or IRB wording
- consent wording
- governance declarations
- Data Availability Statement
- funding statement
- competing interests
- PPI statement
- AI disclosure
- journal portal metadata

See also:

- `papers/paper2/preprint/P2_PREPRINT_RELEASE_NOTES.md`

## Notes On Scientific Boundary

- this build uses `P1` only as the visual target;
- manuscript prose remains sourced from the rebuilt `P2` manuscript and the `docs/paper2/` boundary stack;
- no cohort counts, ranking metrics, ethics approvals, ORCID, funding, conflicts, or data-access claims were invented in the typesetting layer.
