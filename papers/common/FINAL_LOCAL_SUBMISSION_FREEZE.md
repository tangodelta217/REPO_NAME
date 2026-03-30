# Final Local Submission Freeze

## Scope

Final local freeze audit for `Paper 1` and `Paper 2` before any external upload.

This pass is:

- `docs-only`;
- `science-preserving`;
- editorial only.

It does not reopen science, rewrite manuscripts, or invent journal policy.

## Inputs reviewed

- `papers/common/FINAL_SUBMISSION_AUDIT.md`
- `papers/common/SUBMISSION_MASTER_CHECKLIST.md`
- `papers/common/HUMAN_INPUTS_INTEGRATION_AUDIT.md`
- `papers/common/REPO_RELEASE_AND_AVAILABILITY_PACKET.md`
- `papers/common/research/MYOPIA_SOURCEPACK_COMPLETENESS_AUDIT.md`
- `papers/common/SCIENTIFIC_GAP_REMEDIATION_AUDIT.md`
- `papers/paper1/manuscript/*`
- `papers/paper1/figures/*`
- `papers/paper1/submission/*`
- `papers/paper1/submission_bundle/*`
- `papers/paper2/manuscript/*`
- `papers/paper2/figures/*`
- `papers/paper2/submission/*`
- `papers/paper2/submission_bundle/*`

## Local tooling run in this pass

- `python papers/common/tools/build_submission_bundle.py all`
  - `P1` bundle rebuilt successfully.
  - `P2` bundle rebuilt successfully.
- `python papers/common/tools/preflight_submission_bundle.py all`
  - `P1`: `FAIL`
  - `P2`: `FAIL`

The preflight failures are editorial and expected under the current repo state.
They reflect unresolved human metadata, incomplete figure/table assembly, and unfinished reference cleanup.
They do not indicate a scientific bug.

## P1 status

`internally reviewable, externally blocked`

### Why

- The manuscript package remains aligned to `Vision Research`.
- `Paper 1` still reads as a foundational / theoretical / scientific specification paper, not as a validation study.
- The source-pack enrichment is now reflected in the manuscript-facing package.
- Production specs now exist for all planned `P1` figures and tables.
- Required editorial files are present in the local bundle.
- No false `PASS` state was detected in the current checklist snapshot.

### Unresolved blockers

- author list, affiliations, and corresponding-author details remain unresolved;
- funding, COI, and acknowledgements remain unresolved;
- repository URL, release tag, and final data/code access posture remain unresolved;
- final figure files and table files are not yet assembled;
- final journal-style reference pass is not yet complete.

### Unresolved non-blocking items

- supplementary-file decision remains open;
- final yes/no AI-use confirmation remains open;
- prior posting / preprint status remains open.

### Figure / table assembly status

- assembly plan exists and is disciplined;
- target set remains `4` figures and `4` tables in main text;
- production specs now exist for `Fig 1` through `Fig 4` and `Table 1` through `Table 4`;
- all candidate items still show `export still needed = yes`;
- no graphical abstract or highlights artifact is committed.

### Reference status

- local conservative cleanup exists;
- `P1-REF-01` and `P1-REF-06` are complete locally;
- `P1-REF-02` through `P1-REF-05` still need human bibliographic completion;
- `P1-REF-07` still needs a human decision because it remains a composite drafting note.

### AI disclosure status

- draft wording is present and policy-consistent;
- final use versus non-use confirmation is still unresolved.

### Availability status

- `P1` availability drafts exist;
- repository URL, release tag, and final access route remain unresolved;
- no public-access claim has been invented.

## P2 status

`internally reviewable, externally blocked`

### Why

- The manuscript package remains aligned to `BMJ Open Ophthalmology`.
- `Paper 2` still reads as empirical, `research-only`, observational, and `model-conditioned`, not as a causal-comparative paper.
- The source-pack enrichment is now reflected in the manuscript-facing package.
- Production specs now exist for the current recommended main-text set.
- Required editorial files are present in the local bundle.
- No false `PASS` state was detected in the current checklist snapshot.

### Unresolved blockers

- final BMJ submission-site article-type label remains unresolved;
- author list, affiliations, corresponding-author details, funding, and COI remain unresolved;
- institutionally accurate ethics / waiver / consent / governance wording remains unresolved;
- repository or archive details, release identifier, and access pathway remain unresolved;
- final main-text `5-item` figure/table lock remains unresolved;
- final journal-style reference pass remains incomplete.

### Unresolved non-blocking items

- supplementary-file decision remains open;
- final yes/no AI-use confirmation and placement remain open;
- prior posting / preprint status remains open;
- acknowledgements and author-note extras remain open.

### Figure / table assembly status

- assembly plan exists and respects the operational BMJ cap of `5 total figures/tables`;
- recommended main-text set is:
  - `Figure 2`
  - `Figure 3`
  - `Figure 4`
  - `Figure 5`
  - `Table 4`
- production specs now exist for each item in that recommended set;
- alternates are defined;
- all selected items still show `export still needed = yes`;
- no supplement overflow is assumed while policy remains `not clearly specified`.

### Reference status

- local conservative cleanup exists;
- `P2-REF-01` and `P2-REF-02` are complete locally;
- `P2-REF-03` through `P2-REF-07` still need a human decision on final citation form;
- `P2-REF-08` through `P2-REF-11` remain artifact-family citations and still need a human shaping pass.

### AI disclosure status

- draft wording is present and policy-consistent;
- final use versus non-use confirmation remains unresolved;
- final manuscript-placement wording remains unresolved where the journal memo stayed `not clearly specified`.

### Availability / governance status

- `P2` data/code availability and ethics/governance drafts exist;
- repository or archive details, release identifier, controlled-access pathway, and restriction wording remain unresolved;
- ethics, waiver, consent, and governance language remain unresolved;
- no IRB, waiver, consent, URL, release tag, or access route has been invented.

## Cross-paper freeze result

- `P1` does not read as a validation paper.
- `P2` does not read as a causal-comparative therapeutic paper.
- No author, funding, COI, IRB, URL, or release-tag value was invented in the current package.
- No false `PASS` state was identified in the current checklist snapshot.

## Final recommendation before external upload

Freeze both packages locally as:

- `P1`: `internally reviewable, externally blocked`
- `P2`: `internally reviewable, externally blocked`

Do not upload externally yet.

External upload should remain blocked until:

- unresolved human metadata and declaration fields are completed;
- final figure/table export files are assembled;
- `P2` main-text `5-item` selection is explicitly locked;
- the final journal-style reference pass is completed.
