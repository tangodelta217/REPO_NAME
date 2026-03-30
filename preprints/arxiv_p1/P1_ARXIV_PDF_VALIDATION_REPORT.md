# P1 arXiv PDF Validation Report

## Validation Summary

- PDF generated: `si`
- text extractable: `si`
- figures integrated: `si`
- tables integrated: `si`
- radical figure replacement applied: `si`
- fonts embedded: `si`
- JavaScript ausente: `si`
- estado final: `READY_AFTER_HUMAN_INPUT`

## Repo-Local Finding

A compliant public PDF was generated in this pass:

- `preprints/arxiv_p1/final_pdf/P1_arxiv_v1.pdf`

Supporting public figure assets were also generated:

- `preprints/arxiv_p1/final_pdf/figures/P1_Fig01_Clinical_Problem_And_Scope.pdf`
- `preprints/arxiv_p1/final_pdf/figures/P1_Fig02_Canonical_State_Space_Backbone.pdf`
- `preprints/arxiv_p1/final_pdf/figures/P1_Fig03A_State_vs_Observation.pdf`
- `preprints/arxiv_p1/final_pdf/figures/P1_Fig03B_Control_and_OrthoK_Branch.pdf`

This pass replaced non-working visual artifacts without changing scientific content:

- `Fig. 1` was replaced by a horizontal four-block scheme with one reading-rule band;
- `Fig. 3` was replaced by a two-panel `3A / 3B` composition inside a single figure asset;
- `Figure 4` was replaced by a native main-text table rather than a TikZ diagram.

This pass also applied a targeted simplification to `Figure 2` without changing its content:

- `Figure 2` was simplified to preserve only semantically necessary arrows;
- the only remaining upper-row arrow is `Inputs -> N_t`;
- the lateral arrows `L_t -> C_t` and `C_t -> N_t` remain and use explicit `.east` / `.west` anchor offsets with shortening.

This pass also replaced the old dense `Table 1` with a structural split:

- `Table 1A` now covers canonical state, observations, and controls;
- `Table 1B` now covers key parameter roles and non-claims;
- both tables use `tabularx` with ragged-right text columns to prevent cross-column crowding.

## Validation Detail

| check | result | note |
|---|---|---|
| `one PDF only` | `si` | final public PDF exists at `preprints/arxiv_p1/final_pdf/P1_arxiv_v1.pdf` |
| `all figures integrated` | `si` | figure section present in extracted text and all referenced figure assets compile successfully |
| `Fig. 1` replacement is visually evident | `si` | the old 2x2 card grid was replaced by a horizontal four-block scheme with a single reading-rule band |
| `Fig. 3` replacement is visually evident | `si` | the old 2x2 semantic matrix was replaced by a two-panel `3A / 3B` composition with separated semantics |
| `Figure 4` is a real table, not a diagram | `si` | the regime boundary now renders as a native main-text table with four columns |
| `Figure 2` arrow routing is clean | `si` | no upper horizontal channel remains, only one upper-row arrow remains, and `Inputs -> N_t` enters through a clean elbow |
| `tables visible in document` | `si` | `Main-text Tables` section and `Table 1A`, `Table 1B`, and `Table 2-4` headings appear in extracted text |
| `machine-readable text extraction` | `si` | `mutool draw -F txt` succeeded |
| `fonts embedded / legible` | `si` | `pdffonts` reports embedded fonts |
| `JavaScript absent` | `si` | `pdfinfo` reports `JavaScript: no` |
| `file size reasonable` | `si` | `133246` bytes |
| `no rasterized print-to-PDF output inferred` | `si` | text is extractable and `pdfimages -list` reports no raster image layer |

## Figure Replacement Notes

- `Fig. 1`: the old 2x2 card layout was removed because it still read like dense caption prose inside boxes. The replacement is a single horizontal scheme with four short blocks and one reading-rule band.
- `Fig. 3`: the old 2x2 semantic matrix was removed because it forced too much meaning into one crowded surface. The replacement is a clearly split `3A / 3B` composition rendered as two separate integrated assets in the manuscript, so `state vs observation` and `control + ortho-k branch` are legible on first pass.
- `Figure 4`: the old regime-card diagram was removed because the content was tabular, not diagrammatic. The replacement is a native four-column table in the main text.

## Residual Notes

- The earlier `Figure 2` problem was routing, not propagation. The current PDF uses the updated asset.
- `Figure 2` now keeps a single upper-row arrow by design, which makes the diagram easier to scan at a glance.
- `Fig. 2` remains the least changed artifact, so the set is now cleaner but not perfectly uniform in graphic language.
- `Table 1A` and `Table 1B` no longer show the previous visible word crowding across columns, but some cells still wrap tightly because the tables remain compact and in-manuscript by design.

## Remaining Human Blockers

- submitter-side arXiv deposit action
- resolve possible arXiv endorsement or account-side clearance if required by the submitter/category path

## Route Confirmation

The validated public PDF remains the local baseline artifact for `P1`.

The active arXiv deposit route is now `source submission`, and the clean upload bundle is documented separately under:

- `preprints/arxiv_p1/P1_ARXIV_SOURCE_SUBMISSION_NOTES.md`
- `preprints/arxiv_p1/P1_ARXIV_SOURCE_BUNDLE_INVENTORY.md`

This `v1` package still includes no ancillary files.
