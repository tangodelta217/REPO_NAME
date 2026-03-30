## P1 Figure Propagation Forensics

Scope: `docs-and-packaging only`, forensic diagnosis of figure propagation for `P1` arXiv packaging.

Status note: this report captures the pre-replacement asset state that existed before the later radical replacement of `Fig. 1`, `Fig. 3`, and `Figure 4`. It should be read as a historical forensic snapshot, not as the current bundle inventory.

Question tested: why `Fig. 1`, `Fig. 3`, and `Fig. 4` still appear visually similar even though the diff claimed they had been redesigned.

### 1. Main TeX figure includes

Source inspected: `preprints/arxiv_p1/source_bundle/P1_arxiv_v1.tex`

Exact `\includegraphics` calls used by the main manuscript:

- line 274: `\includegraphics[width=0.96\textwidth]{figures/P1_Fig01_Clinical_Problem_And_Scope.pdf}`
- line 280: `\includegraphics[width=0.96\textwidth]{figures/P1_Fig02_Canonical_State_Space_Backbone.pdf}`
- line 286: `\includegraphics[width=0.96\textwidth]{figures/P1_Fig03_Observation_And_Control_Semantics.pdf}`
- line 292: `\includegraphics[width=0.96\textwidth]{figures/P1_Fig04_Inference_And_Counterfactual_Boundary.pdf}`

Effective figure paths during compilation from `preprints/arxiv_p1/source_bundle/`:

- `preprints/arxiv_p1/source_bundle/figures/P1_Fig01_Clinical_Problem_And_Scope.pdf`
- `preprints/arxiv_p1/source_bundle/figures/P1_Fig02_Canonical_State_Space_Backbone.pdf`
- `preprints/arxiv_p1/source_bundle/figures/P1_Fig03_Observation_And_Control_Semantics.pdf`
- `preprints/arxiv_p1/source_bundle/figures/P1_Fig04_Inference_And_Counterfactual_Boundary.pdf`

Conclusion on paths:

- The main manuscript does **not** point to `final_pdf/figures/`.
- The effective paths are the ones under `source_bundle/figures/`.
- There is no wrong-path issue in the main `.tex`.

### 2. Figure asset hashes

Hashes computed with `SHA256`.

| Figure | `final_pdf/figures` | `source_bundle/figures` | Match |
| --- | --- | --- | --- |
| Fig. 1 | `3b3266c9e0b0bb11e36f7ada3112fceeda0c675bcf7afe4282bbe82521deaa22` | `3b3266c9e0b0bb11e36f7ada3112fceeda0c675bcf7afe4282bbe82521deaa22` | yes |
| Fig. 3 | `eb5167f3a17125cfe00f35965bda065c5f5d9a25100d995ca925d13b6b4eb0e4` | `eb5167f3a17125cfe00f35965bda065c5f5d9a25100d995ca925d13b6b4eb0e4` | yes |
| Fig. 4 | `5d113f9b1e3d4df2a2506960b06e2639c466375f5d22ba1025aea5385c11d933` | `5d113f9b1e3d4df2a2506960b06e2639c466375f5d22ba1025aea5385c11d933` | yes |

Conclusion on asset synchronization:

- `final_pdf/figures/` and `source_bundle/figures/` are synchronized for `Fig. 1`, `Fig. 3`, and `Fig. 4`.
- There was no asset drift between the two directories.

### 3. Where the figures appear in the final PDF

Source inspected: `preprints/arxiv_p1/final_pdf/P1_arxiv_v1.pdf`

Page text extraction showed:

- page 10 contains `Figure 1.` and `Figure 2.`
- page 11 contains `Figure 3.` and `Figure 4.`

Additional label checks from standalone figure PDFs versus final PDF pages:

- `Fig. 1`: `Clinical burden`, `Why structural framing`, `What is interpreted`, `What Paper 1 is / is not`
  - all present in standalone figure PDF
  - all present on page 10 of the final PDF
- `Fig. 3`: `Internal state`, `Observation layer`, `Control layer`, `Ortho-k branch`
  - all present in standalone figure PDF
  - all present on page 11 of the final PDF
- `Fig. 4`: `Regime A`, `Regime B`, `Regime C`, `Regime D`
  - all present in standalone figure PDF
  - all present on page 11 of the final PDF

Conclusion on inclusion:

- The final PDF does contain the current figure labels and structure from the standalone figure PDFs.

### 4. Visual propagation check

Rendered to PNG:

- standalone `Fig. 1`, `Fig. 3`, `Fig. 4`
- final PDF page 10 and page 11

Visual inspection of those renders showed:

- page 10 contains the same `Fig. 1` artwork that exists in `source_bundle/figures/`, scaled and placed above `Fig. 2`
- page 11 contains the same `Fig. 3` and `Fig. 4` artwork that exists in `source_bundle/figures/`, scaled and stacked in the page layout

This rules out:

- stale figure assets hidden in the final PDF
- final PDF compilation accidentally using an older figure path
- a rebuild that ignored the current figure PDFs

### 5. Clean rebuild from source bundle

Procedure:

1. Removed temporary build artifacts from `preprints/arxiv_p1/source_bundle/`:
   - `*.aux`
   - `*.log`
   - `*.out`
   - `*.toc`
   - `*.pdf`
2. Recompiled from `preprints/arxiv_p1/source_bundle/` with:
   - `xelatex -interaction=nonstopmode -halt-on-error P1_arxiv_v1.tex`
   - second pass with the same command
3. Compared the rebuilt bundle output against `preprints/arxiv_p1/final_pdf/P1_arxiv_v1.pdf`
4. Removed temporary bundle build artifacts again so `source_bundle/` remained clean

Comparison results:

- normalized extracted text hash for final PDF:
  - `06ec13d5f38eec5c4e53ed4272e2970fd094efb8e9b1dd95d2dffff0229b25c1`
- normalized extracted text hash for clean rebuild:
  - `06ec13d5f38eec5c4e53ed4272e2970fd094efb8e9b1dd95d2dffff0229b25c1`
- rendered PNG hash for final PDF page 10:
  - `8e729fb41975dd5b99ddcd93de9f6152a2063af42a3d67c176017760d6897031`
- rendered PNG hash for rebuilt PDF page 10:
  - `8e729fb41975dd5b99ddcd93de9f6152a2063af42a3d67c176017760d6897031`
- rendered PNG hash for final PDF page 11:
  - `dc50d4489adb728201fe604e206a8bb002d0704bde395186431f52a7a8af25a2`
- rendered PNG hash for rebuilt PDF page 11:
  - `dc50d4489adb728201fe604e206a8bb002d0704bde395186431f52a7a8af25a2`

Conclusion on rebuild:

- A clean rebuild from `source_bundle` reproduces the same figure pages as the current final PDF.
- The final PDF is not stale relative to the current source bundle.

### 6. Final conclusion

Exact diagnosis:

- `stale assets`: **no**
- `wrong paths`: **no**
- `no visual difference real`: **yes**

What this means:

- The current final PDF is using the current figure assets.
- The current `source_bundle` is synchronized with the figure PDFs used by the final PDF.
- Rebuilding cleanly reproduces the same figure pages.
- Therefore the reason the figures still look effectively the same is **not** an asset propagation failure.
- The remaining issue is editorial/visual: the already-generated figure assets did not produce a perceptibly different enough visual result.

### 7. Did the final PDF change?

- `preprints/arxiv_p1/final_pdf/P1_arxiv_v1.pdf` was **not** overwritten in this forensic pass.
- A clean rebuild from `source_bundle` produced the same rendered figure pages.
- Operational answer: the final PDF did **not** change in any meaningful visual way during this forensic diagnosis.
