# P1 Publication-Ready Visual Audit v1

## Purpose

Audit the active `P1_v2` figure/table surface for point 6.

This audit is visual-editorial only.
It does not change equations, proofs, bibliography content, or the scientific claim boundary.

## Evidence Established

- The active publication-ready figure sources live under `figures/p1_v2/`.
- The active main manuscript still embeds tables directly in LaTeX and currently does not embed the SVG figures.
- The figure/table docs under `papers/paper1/figures/` still reflected an older `4 figures + 4 tables` planning surface before this point6 freeze.

## Working Hypothesis

- The strongest point6 closeout is a modest but consistent visual freeze:
  - `4` vector journal-upload figures
  - `3` manuscript-facing tables
  - tightened captions and inventories

## Design Decision

- Freeze the active visual set as `4` figures plus `3` tables.
- Treat the figure set as publication-ready journal-upload assets.
- Treat the table set as manuscript-facing tables with aligned source assets in `figures/p1_v2/`.

## Audit Classification

| asset | current role | classification | reason |
|---|---|---|---|
| `P1_v2_Fig01_Backbone_Model` | conceptual scientific core figure | `keep_content_polish_visuals` | Content is stable; the need is cleaner hierarchy, lighter density, and more publication-facing typography. |
| `P1_v2_Fig02_Observation_Provenance_Control` | conceptual observation/control figure | `keep_content_polish_visuals` | Meaning is stable; wording and panel organization needed tightening. |
| `P1_v2_Fig03_Regimes_And_Inferential_Boundary` | conceptual inferential-boundary figure | `keep_content_polish_visuals` | Scientific message is stable; the figure needed clearer non-ladder rhetoric and panel consistency. |
| `P1_v2_Fig04_Companion_Artifact_Surface` | conceptual governance/availability figure | `split_or_reframe_editorially` | The message remains valid but the figure needed reframing away from repo-internal artifact naming and toward availability/companion boundary language. |
| `P1_v2_Table01_Truth_Hierarchy_Claims_Boundary` | truth-status / claim-boundary table | `tighten_caption` | The table needed manuscript-facing phrasing instead of internal claim-id display. |
| `P1_v2_Table02_Limitations_And_Falsifiers` | falsifier / limitation table | `split_or_reframe_editorially` | The old wording mixed scientific falsifiers with repo-specific residue labels and needed editorial cleanup. |
| `P1_v2_Table03_Artifact_Aware_NonClaims_Enforcement` | availability / governance table | `rename_or_renumber` | The content belongs in the paper, but the name and wording were too repo-facing; it should read as an availability/companion-boundary table. |
| Main-manuscript truth-status table in `sections/08_discussion.tex` | manuscript-embedded claim hierarchy | `tighten_caption` | Caption and table role needed stronger publication-facing separation from the falsifier table. |
| Main-manuscript falsifier table in `sections/08_discussion.tex` | manuscript-embedded limitation/falsifier surface | `tighten_caption` | Caption needed clearer distinction from governance/posture blockers. |
| Main-manuscript availability table in `sections/09_software_companion.tex` and Appendix B | manuscript-embedded availability posture | `tighten_caption` | Caption needed a cleaner availability/companion posture reading. |

## Speculation

- A later journal-layout prompt may still decide where the SVG figures enter a venue-specific package, but that should not change the frozen visual wording or export names.
