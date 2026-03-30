# P2 Visual Spec From P1

Date: `2026-03-26`
Status: `visual/typesetting spec only`
Mode: `repo-first`

## Scope

This document extracts the visual system of the strongest `Paper 1` arXiv-style reference and converts it into an implementation-ready appearance spec for rebuilding `Paper 2`.

Hard boundary for this spec:

- `Paper 1` is the visual/layout/style target only.
- `Paper 2` scientific content still comes from `papers/paper2/manuscript/P2_MASTER.md` and the `docs/paper2/` boundary stack.
- internal review PDFs are not valid prose sources.
- unresolved metadata must be omitted or deferred, never shown as placeholders in the visible manuscript surface.

## Chosen P1 Reference

### Primary visual reference

- `preprints/arxiv_p1/final_pdf/P1_arxiv_v1.pdf`

### Matching implementation reference

- `preprints/arxiv_p1/source_bundle/P1_arxiv_v1.tex`

### Why this is the best reference

Multiple `P1` candidates exist:

- repo manuscript source:
  - `papers/paper1/manuscript/P1_MASTER.md`
- arXiv-facing source:
  - `preprints/arxiv_p1/P1_ARXIV_MAIN.md`
- clean arXiv source bundle:
  - `preprints/arxiv_p1/source_bundle/P1_arxiv_v1.tex`
- validated public PDF:
  - `preprints/arxiv_p1/final_pdf/P1_arxiv_v1.pdf`
- internal review surface:
  - `papers/paper1/review_pdf/P1_review_source.md`
  - `papers/paper1/review_pdf/P1_review_draft.pdf`
- submission-bundle snapshot:
  - `papers/paper1/submission_bundle/P1_MASTER.md`

The best reference is the validated arXiv pair:

- the PDF is the repo-local visual baseline explicitly validated in `preprints/arxiv_p1/P1_ARXIV_PDF_VALIDATION_REPORT.md`;
- the `.tex` is the clean self-contained source submission route explicitly validated in `preprints/arxiv_p1/P1_ARXIV_SOURCE_SUBMISSION_NOTES.md`;
- the source bundle inventory confirms it is the intended public preprint surface, not a journal bundle or internal preview;
- the review PDF is internal-only and the submission bundle shows prose/title drift from the arXiv surface.

### Accessible `P1_arxiv_v1.pdf`

A repo-local file named `P1_arxiv_v1.pdf` is accessible and was used as a reference:

- `preprints/arxiv_p1/final_pdf/P1_arxiv_v1.pdf`

The same basename also exists in:

- `preprints/arxiv_p1/source_bundle/P1_arxiv_v1.pdf`

No separate thread-uploaded copy was visible in the current environment.

## P1 Visual System

### 1. Page Geometry

Source evidence:

- `\documentclass[11pt]{article}`
- `\usepackage[margin=1in]{geometry}`
- PDF page size: `612 x 792 pts (letter)`

Visual rule:

- single-column letter paper;
- one-inch margins on all sides;
- no journal-specific two-column compression;
- body text area is the standard `article` text block, about `6.5in` wide.

### 2. Font System

Observed in PDF:

- Latin Modern Roman for body and headings;
- Latin Modern Sans used selectively in figure assets;
- Latin Modern Mono for inline literal/code-like identifiers;
- Computer Modern math fonts for equations.

Visual rule:

- use the default LaTeX / Latin Modern + Computer Modern math look;
- do not introduce custom editorial fonts;
- preserve the plain preprint tone rather than a branded journal look.

### 3. Title Block Structure

Observed source:

- dedicated `titlepage` environment;
- fully centered block;
- large bold multiline title;
- author blocks stacked vertically, one author per block;
- corresponding-author line below the author blocks;
- preprint notes below that;
- a small final public-note paragraph anchored near the bottom via `\vfill`.

Visual rule:

1. `Page 1` is title page only.
2. Title is centered, `\LARGE\bfseries`, multiline, with generous air above and below.
3. Author blocks are centered and stacked, not tabular.
4. Corresponding-author line is a single centered normal-size line.
5. Preprint notice lines sit in the middle-lower portion of the title page.
6. A small disclaimer paragraph sits at the bottom.

### 4. Author Block Structure

Observed source:

- each author occupies a separate centered block;
- pattern:
  - author name
  - affiliation line immediately below
- no superscripts;
- no ORCID;
- no degrees;
- no author grid;
- no declarations on title page.

Visual rule for P2:

- use stacked centered author blocks, not a metadata table;
- one author per block unless a later preprint pass deliberately groups them;
- omit degree strings, ORCID, affiliation IDs, and tabular metadata in the preprint pass;
- do not surface unresolved author metadata.

### 5. Affiliation Formatting

Observed source:

- affiliation is plain centered text directly beneath each name;
- no superscript markers;
- no separate affiliation section on the page.

Visual rule:

- inline affiliation under each author name;
- one line per affiliation where possible;
- if multiple affiliations eventually exist, keep the preprint pass visually simple and avoid journal-style superscript matrices unless explicitly required later.

### 6. Corresponding-Author Line

Observed source:

- one centered line:
  - `Corresponding author: Name (email)`
- normal size;
- not boxed;
- not footnoted.

Visual rule:

- keep one centered corresponding-author line;
- include only confirmed name and email;
- if corresponding-author metadata is not closed, omit the line rather than displaying placeholders.

### 7. Preprint Note Placement

Observed source:

- centered normal-size line:
  - `This manuscript is a preprint and has not been peer reviewed.`
- followed by short centered classification/package lines;
- all placed below the corresponding-author line;
- no banner, colored box, or running header.

Visual rule for P2:

- if a public preprint surface is being built, place one centered preprint note in the same zone;
- any classification line should be short and neutral;
- never show:
  - `COMPANION_DRAFT`
  - `NOT_FOR_POSTING`
  - `PUBLICATION_FIELDS_PENDING`
  - `NEEDS_HUMAN_INPUT`
- do not use status banners or boxes in the visible preprint surface.

### 8. Abstract Styling

Observed P1 pattern:

- `Abstract` is an unnumbered major heading;
- abstract text is one dense continuous block;
- no background/methods/results/conclusions subhead tree;
- no abstract box;
- abstract starts on the first body page after the title page.

Visual rule for P2:

- keep `Abstract` as one unnumbered heading;
- preserve P2's structured abstract content, but do not typeset `Background / Methods / Results / Conclusions` as deep heading levels;
- preferred rendering:
  - one abstract block with bold inline labels or short bold paragraph lead-ins;
- avoid the current markdown-style hierarchy that produces `1.7.1`, `1.7.2`, etc.

### 9. Section and Subsection Hierarchy

Observed P1 pattern:

- major sections use `\section*` with manual numbering in the heading text:
  - `1. Introduction`
  - `2. State-Space Formulation`
- subsections use unnumbered `\subsection*`;
- no automatically generated multilevel hierarchy;
- no table of contents;
- figures and tables also use `\subsection*` headings.

Visual rule for P2:

- major scientific sections should be rendered as manually numbered, visually simple section heads;
- subsection heads should be unnumbered and compact;
- do not allow markdown conversion to create a visibly nested outline like:
  - `1.7`
  - `1.7.1`
  - `1.10.1`
- retain IMRAD logic from `P2_MASTER`, but style it with P1 simplicity.

Recommended visible hierarchy for rebuilt P2:

- `1. Introduction`
- `2. Methods`
- `3. Results`
- `4. Discussion`
- `5. Applicability and Non-Use` or fold into Discussion if needed
- `6. Limitations` if kept separate
- `References`
- `Integrated Figures`
- `Main-text Tables`

### 10. Paragraph Density

Observed source:

- `\setlength{\parindent}{0pt}`
- `\setlength{\parskip}{0.7em}`
- default single-spacing;
- fairly dense paragraphs with moderate vertical separation;
- no first-line indentation.

Visual rule:

- body text is dense but readable;
- paragraphs are separated by small vertical air rather than indent;
- avoid bullet-heavy fragmentation;
- prefer a few strong paragraphs over many short markdown fragments.

### 11. Caption Style

Observed P1 pattern:

- title-like caption heading above each asset via:
  - `Figure N. ...`
  - `Table N. ...`
- asset centered below that;
- explanatory caption paragraph placed below the asset;
- captions are prose, not terse figure-legend stubs;
- captions stay close to the asset and encode interpretive boundary when needed.

Visual rule for P2:

- for each figure/table, use:
  1. a heading line above the asset;
  2. the asset;
  3. a full-sentence caption paragraph below.
- keep P2's non-causal and non-superiority caveats inside the visible caption block, not in a distant note.

### 12. Table Style

Observed P1 pattern:

- `booktabs`
- `tabularx`
- ragged-right text columns
- compact small type
- row stretch around `1.12` to `1.15`
- full-width tables
- many tables placed one per page with `\clearpage`
- no vertical rules
- descriptive titles above the table.

Visual rule for P2:

- use `booktabs` + `tabularx` + ragged-right columns;
- no grid-heavy vertical-rule look;
- use small type only when necessary;
- tables should read like integrated main-text objects, not spreadsheet dumps;
- if a table is conceptually central, give it a dedicated page just as P1 does.

### 13. Reference List Style

Observed P1 pattern:

- unnumbered `References` heading;
- numeric enumerated list;
- plain-text bibliography entries;
- no hanging journal formatting machinery;
- no visible DOI/URL clutter in the main visual surface.

Visual rule for P2:

- use a simple numbered reference list consistent with preprint style;
- keep the list visually plain and compact;
- do not let internal document citations masquerade as external validation.

### 14. Header/Footer

Observed P1 pattern:

- no running headers;
- no status banner;
- body pages use plain page numbering only;
- title page has no visible footer clutter.

Visual rule for P2:

- no `fancyhdr`;
- no top-of-page status text;
- no colored review box;
- plain page number only.

### 15. Whitespace Rhythm

Observed P1 pattern:

- generous whitespace on title page;
- compact but not cramped body;
- moderate paragraph spacing;
- deliberate `\clearpage` before integrated figure/table sections;
- `needspace` used to avoid awkward heading orphaning.

Visual rule for P2:

- use whitespace to separate zones, not to create a slide deck feel;
- title page should breathe;
- body should stay compact;
- keep asset sections visually distinct with page breaks.

### 16. Figure and Table Integration Into Main Text

Observed P1 pattern:

- body text references figures and tables in-line;
- figures and tables are physically integrated into the same PDF;
- they are grouped after the `References` section under:
  - `Integrated Figures`
  - `Main-text Tables`
- no supplement route is needed for the core visual apparatus.

Visual rule for P2:

- keep in-body textual callouts;
- physically integrate the final main-text assets into the same preprint PDF;
- use a post-reference asset section layout unless a later pass explicitly chooses a different arXiv-like strategy;
- do not leave main-text figures and tables external, missing, or implied only by text.

## Comparison Against Current P2

### Current P2 manuscript truth surface

Scientific content source:

- `papers/paper2/manuscript/P2_MASTER.md`
- `papers/paper2/manuscript/P2_TITLE_PAGE.md`

Current state:

- content is repo-canonical for P2 prose;
- visual surface is still markdown/editorial rather than preprint-typeset;
- title page exists as metadata notes, not as a clean visible title page;
- figure/table exports are still missing.

### Current P2 PDF surfaces present in repo

Observed PDF surfaces:

- `preprints/medrxiv_p2/final_pdf/P2_companion_review_v1.pdf`
- `papers/paper2/review_pdf/P2_review_draft.pdf`

Important boundary:

- these were used only to assess current layout behavior and mismatch;
- they were not used as prose authority.

## Biggest Visual Mismatches Between P1 and Current P2

### 1. P2 has no clean public-style title page

P1:

- dedicated title page with centered title, author blocks, corresponding-author line, and neutral preprint note.

Current P2:

- manuscript truth lives in markdown headings and a metadata table;
- companion/review PDFs either omit a proper title page or replace it with internal status surface.

Impact:

- P2 does not currently read as a finished preprint document.

### 2. Current P2 PDF surfaces are visibly internal, not public-preprint-like

P1:

- no running status headers;
- no review labels.

Current P2:

- companion PDF has:
  - `COMPANION_DRAFT`
  - `NOT_FOR_POSTING`
  - `PUBLICATION_FIELDS_PENDING`
  - `Internal Review PDF`
- review PDF has:
  - `INTERNAL DRAFT`
  - `NOT FOR EXTERNAL SUBMISSION`

Impact:

- the visible surface is fundamentally unlike P1 and must be rebuilt, not lightly cleaned.

### 3. Current P2 PDF hierarchy is markdown-generated and over-numbered

P1:

- simple manual section numbering with unnumbered subsection styling.

Current P2 companion PDF:

- shows nested numeric headings like:
  - `1.7`
  - `1.7.1`
  - `1.10.1`

Impact:

- P2 currently reads like a converted outline, not a deliberately typeset preprint.

### 4. P2 abstract is visually too hierarchical for the P1 target

P1:

- one abstract heading, one continuous dense block.

Current P2:

- abstract is semantically structured and currently displays as multiple subheadings in converted PDF form.

Impact:

- P2 needs a structured-content / plain-preprint-style reconciliation.

### 5. P2 currently lacks integrated figures and tables

P1:

- figures and tables are fully integrated into the PDF after references.

Current P2:

- `papers/paper2/figures/P2_EXPORT_CHECKLIST.md` shows every required item still at `exported = no`;
- `papers/paper2/submission/P2_PORTAL_UPLOAD_MAP.md` marks final figure/table assets as missing;
- current repo-visible P2 PDFs do not include the intended main-text assets.

Impact:

- the largest visual difference is not cosmetic but structural: P2 still has no final integrated visual apparatus.

### 6. P2 title-page metadata is still journal-facing and unresolved

P1 preprint surface:

- simple author/affiliation presentation;
- no ORCID/declaration clutter.

Current P2 title page:

- uses a metadata-table mindset;
- contains unresolved human-confirmation fields;
- is not suitable for direct visible rendering.

Impact:

- the preprint pass must simplify visible metadata aggressively.

### 7. P2 has elements that do not naturally exist in the P1 preprint surface

Examples:

- `Key Messages`
- journal-target framing metadata
- submission-facing declaration scaffolding

Impact:

- these need careful visual placement or omission from the visible preprint surface so they do not break the P1 rhythm.

## Implementation-Ready P2 Visual Spec

### A. Base document shell

Use a P1-like shell:

```tex
\documentclass[11pt]{article}
\usepackage[margin=1in]{geometry}
\usepackage{amsmath}
\usepackage{amssymb}
\usepackage{graphicx}
\usepackage{booktabs}
\usepackage{tabularx}
\usepackage{array}
\usepackage{hyperref}
\usepackage{needspace}
\newcolumntype{Y}{>{\raggedright\arraybackslash}X}
\newcolumntype{P}[1]{>{\raggedright\arraybackslash}p{#1}}
\setlength{\parindent}{0pt}
\setlength{\parskip}{0.7em}
```

Do not use:

- `fancyhdr`
- colored review banners
- visible workflow/status metadata
- journal-template front matter

### B. Title page implementation

Implement a real title page.

Required visible structure:

1. centered multiline bold title
2. stacked author blocks
3. centered corresponding-author line if closed
4. one centered neutral preprint note if this is a public-style preprint build
5. one small bottom disclaimer paragraph if needed

Explicitly omit from visible page:

- ORCID
- funding
- COI
- ethics wording
- data/code availability
- AI disclosure
- any unresolved placeholder
- any internal-review label

### C. P2 abstract implementation

Keep `P2` scientific abstract content from `papers/paper2/manuscript/P2_MASTER.md` and `papers/paper2/manuscript/P2_ABSTRACT.md`, but render it in P1 style:

- `\section*{Abstract}`
- then either:
  - one dense block with bold inline labels:
    - `Background.`
    - `Methods.`
    - `Results.`
    - `Conclusions.`
  - or four short bold lead-ins separated by minimal paragraph spacing

Do not render the abstract as multilevel heading tree.

### D. Major section styling

Use manual numbered section heads:

- `\section*{1. Introduction}`
- `\section*{2. Methods}`
- `\section*{3. Results}`
- `\section*{4. Discussion}`
- then `Applicability and Non-Use` and `Limitations` as either:
  - numbered major sections if kept separate, or
  - compact subsections under Discussion

Recommended P2 choice:

- keep IMRAD major structure;
- fold `Applicability and Non-Use` and `Limitations` into late Discussion subsections if page economy matters;
- keep `Key Messages` out of the title page and out of a journal-style callout box.

### E. Subsection styling

Use compact unnumbered subsection heads.

Good fit for P2:

- `Study Design and Reporting Frame`
- `Data Source, Release Freeze, and Cohort Definition`
- `Episode Construction and Provenance Ontology`
- `Replay-Window Construction`
- `Operational States`
- `Primary and Secondary Endpoints`
- `Ranking Within Replay-Eligible Windows`

Do not show automatic nested numeric levels like:

- `1.10.1`
- `1.7.3`

### F. Key Messages handling

P1 has no visible key-message panel.

For P2:

- preferred preprint-style choice:
  - omit `Key Messages` from the visible P1-like preprint surface and rely on abstract + introduction;
- acceptable fallback:
  - keep a compact three-item single-level list after the abstract, under a simple `Key Messages` heading, with body-size text and no box.

Do not use:

- a journal-style highlight box;
- large bullet blocks before the introduction;
- review-note tone.

### G. Figure integration

When final P2 assets exist, mimic P1 integration:

1. finish body text and references;
2. `\clearpage`
3. `\section*{Integrated Figures}`
4. one `\subsection*{Figure N. ...}` per figure
5. centered asset below
6. one full caption paragraph below

Current P2 locked main-text set:

- `Figure 2`
- `Figure 3`
- `Figure 4`
- `Figure 5`
- `Table 4`

Until release-backed assets exist:

- do not fabricate figures;
- do not insert invented counts;
- keep implementation hooks/placeholders outside the visible final surface or as clearly marked local build TODOs, not as public manuscript text.

### H. Table integration

Mirror P1:

1. `\clearpage`
2. `\section*{Main-text Tables}`
3. each table gets:
   - `\subsection*{Table N. ...}`
   - `{\small ...}`
   - `\renewcommand{\arraystretch}{1.12-1.15}`
   - `booktabs` + `tabularx`
4. give critical tables dedicated space

For P2:

- `Table 4` should follow this exact pattern;
- if alternates later enter, keep them in the same integrated section system.

### I. Caption implementation

P2 captions must stay visually adjacent to the asset and carry the scientific boundary.

For each P2 figure/table caption:

- keep wording conservative;
- keep `model-conditioned`, `research-only`, `non-causal`, `not therapeutic superiority` where applicable;
- do not hide boundary wording in supplementary notes or editorial footers.

### J. Header/footer implementation

Use plain page numbering only.

Implementation rule:

- no running header
- no fancy footer
- no status strip
- no internal labels on any page

### K. Metadata suppression rules for the preprint pass

Do not render these until a later journal-facing pass:

- ORCID
- funding
- conflicts
- ethics wording
- DAS
- PPI
- AI disclosure
- BMJ-specific declarations

If any of those remain unresolved, omit them entirely from the visible preprint surface.

### L. Public-surface cleanup rules

Before any P2 preprint-style export, remove all visible instances of:

- `COMPANION_DRAFT`
- `NOT_FOR_POSTING`
- `PUBLICATION_FIELDS_PENDING`
- `NEEDS_HUMAN_INPUT`
- `INTERNAL DRAFT`
- `NOT FOR EXTERNAL SUBMISSION`
- `Internal Review PDF`

### M. Scientific-boundary preservation while adopting P1 visuals

Adopting P1 visuals must not change these P2 content rules:

- keep `AL` primary and `SE` secondary;
- keep the manuscript observational and non-causal;
- do not convert ranking into therapeutic superiority;
- do not convert replay into causal effect language;
- do not invent counts, metrics, approvals, or declarations;
- if a figure/table depends on missing release-backed artifacts, defer or placeholder it conservatively rather than fabricating content.

## Implementation Priorities

1. Build a true P1-style P2 title page and remove all internal banners and placeholder labels from the visible surface.
2. Recast the P2 abstract into a single `Abstract` block with structured content rendered in P1 visual style.
3. Replace any markdown-generated deep heading numbering with manual major-section numbering plus compact unnumbered subsection heads.
4. Suppress unresolved metadata and journal-facing declarations from the visible preprint pass.
5. Integrate the final P2 figures/tables into the same PDF after references using the P1 `Integrated Figures` / `Main-text Tables` pattern once release-backed assets exist.
6. Keep captions boundary-heavy and visually adjacent to assets.
7. Preserve the P2 scientific prose source and claims boundary exactly while changing only the typesetting surface.

## Bottom-Line Decision

The correct P2 target is not the current internal companion PDF and not the review PDF.

It is:

- P2 scientific content from `papers/paper2/manuscript/P2_MASTER.md`
- rendered with the document shell, title-page architecture, section rhythm, plain page chrome, and post-reference figure/table integration pattern of the validated `Paper 1` arXiv package
- with all internal-review labels and unresolved metadata removed from the visible manuscript surface.
