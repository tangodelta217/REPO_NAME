# P2 Internal PDF Validation Report

## Validation Summary

- PDF generado: `si`
- páginas: `8`
- texto extraíble: `si`
- figuras/tablas incluidas: `no`
- estado operativo preservado: `si`

## Generated Artifact

- `preprints/medrxiv_p2/final_pdf/P2_companion_review_v1.pdf`

## Validation Notes

- Source used for export: `preprints/medrxiv_p2/P2_MEDRXIV_MAIN.md`
- Wrapper used for internal review export: `preprints/medrxiv_p2/final_pdf/P2_companion_review_v1.tex`
- The PDF visibly preserves `COMPANION_DRAFT`, `NOT_FOR_POSTING`, `PUBLICATION_FIELDS_PENDING`, and the note `This companion manuscript is not being posted publicly at this stage.`
- `NEEDS_HUMAN_INPUT` blocks remain visible in the rendered PDF and were not replaced.
- No integrated figure or table assets were detected in `P2_MEDRXIV_MAIN.md`; the generated PDF therefore contains the manuscript text only, without embedded figure/table assets.

## Repo-Local Checks

| check | result | note |
|---|---|---|
| PDF generated | `si` | `lualatex` completed successfully and produced `P2_companion_review_v1.pdf` |
| page count verified | `si` | `pdfinfo` reports `Pages: 8` |
| text extractable | `si` | `pdftotext` succeeded and recovered manuscript text |
| state banner extractable | `si` | extracted text contains `COMPANION_DRAFT`, `NOT_FOR_POSTING`, `PUBLICATION_FIELDS_PENDING` |
| no-public-posting note extractable | `si` | extracted text contains `This companion manuscript is not being posted publicly at this stage.` |
| `NEEDS_HUMAN_INPUT` placeholders preserved | `si` | extracted text still contains the pending declaration blocks |
| embedded image assets present | `no` | `pdfimages -list` reports no embedded image assets |
| embedded fonts present | `si` | `pdffonts` reports embedded Latin Modern fonts |
| JavaScript absent | `si` | `pdfinfo` reports `JavaScript: no` |
| posting status changed | `no` | manuscript package remains `COMPANION_DRAFT`, `NOT_FOR_POSTING`, `PUBLICATION_FIELDS_PENDING` |

## Residual Defects

- The source manuscript does not currently embed figure or table assets, so the internal review PDF cannot display them.
- LaTeX reports minor overfull lines around long `NEEDS_HUMAN_INPUT` placeholder strings; the PDF still compiles cleanly and text remains extractable.
