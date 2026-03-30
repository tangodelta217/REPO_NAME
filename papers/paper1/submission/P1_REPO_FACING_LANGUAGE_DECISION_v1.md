# P1 Repo-Facing Language Decision v1

## Purpose

Freeze the editorial surface decision for point 4 of `P1`: how much repository-specific language belongs in the main text, in the appendices, and only in the ancillary companion materials.

## Evidence Established

- The main manuscript had become more auditable, but parts of that gain were expressed through repository-facing inventory language rather than manuscript-facing scientific prose.
- The strongest sources of editorial drag were:
  - filenames and JSON-status names in the discussion and companion section;
  - repository paths in Appendix B;
  - raw test-file and contract-file references in Appendix C.
- Auditability would be weakened if all repository specificity disappeared, but readability would also be weakened if the main text continued to read like an internal release memo.

## Working Hypothesis

- The manuscript remains strongest when the main text sounds like a scientific paper, while appendix and ancillary materials preserve traceability.
- Plain-language availability and boundary wording is sufficient in the main text as long as exact audit labels remain recoverable in Appendix B and the governed ancillary pack.

## Design Decision

- `main text = scientific narrative; appendix = bounded audit bridge; ancillary = full artifact specificity`

### What stays in main text and why

- `Myopia Digital Twin` and `version 0.1.0`
  - software identity is still part of honest companion framing.
- `governed companion artifacts` / `governed companion materials`
  - this is the shortest accurate way to state that the paper is backed by auditable non-manuscript surfaces.
- plain-language availability and non-claim boundaries
  - these are scientifically and editorially important even without repository codes.
- research-only / non-causal multimodal wording in prose form
  - these are claim-boundary statements, not repository inventory.

### What is rewritten in paper-facing language

- `repo`, `runtime`, and `repo posture`
  - rewritten as `formulation`, `reporting layer`, `governed boundary`, or `current claim surface`.
- internal version-tag prose such as narrative `P1_v2`
  - rewritten as `this manuscript` where version identity is not needed.
- metadata and pack inventories in the software-companion section
  - rewritten as categories rather than filenames.
- truth-status and claims-boundary table language
  - rewritten to sound like manuscript-facing scientific interpretation rather than repository certification.

### What moves to appendix

- exact archive and public-release audit labels
  - kept in Appendix B as a short availability bridge.
- bounded audit-label table for clinical decision support, pilot ingestion, and multimodal translator posture
  - kept in Appendix B because these labels matter for traceability but should not dominate the narrative discussion.

### What moves to ancillary only

- repository paths
- JSON contract filenames
- test filenames
- full claim-to-artifact-to-check specificity

Those details remain necessary for reproducibility and audit, but they belong in the governed ancillary pack and companion documents rather than in the manuscript narrative.

## Speculation

- If a future submission venue requires an explicit software-archive supplement, additional repository specificity may be needed in the submission packet.
- That would be a new venue-facing assembly decision, not a reason to repopulate the scientific main text with repository inventory language.
