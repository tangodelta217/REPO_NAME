# P1 Submission Assembly Plan

## Purpose

Operational assembly plan for `Paper 1` figures and tables under the current `Vision Research` primary-target pass.

This file is editorial only.
It does not create new outputs, change manuscript claims, or alter the scientific boundary of `Paper 1`.

## Inputs used

- `papers/paper1/figures/P1_FIGURE_INVENTORY.md`
- `papers/paper1/figures/P1_TABLE_INVENTORY.md`
- `papers/paper1/figures/P1_CAPTIONS.md`
- `papers/paper1/submission/P1_JOURNAL_ADAPTATION.md`
- `papers/paper1/manuscript/P1_MASTER.md`
- `papers/common/FINAL_SUBMISSION_AUDIT.md`

## Assembly rules for this pass

- Keep `Paper 1` framed as a `theoretical / computational paper with a falsifiable mathematical contribution`.
- Keep all conceptual figures conceptual; do not recast them as empirical evidence.
- Keep all tables manuscript-facing; do not expand them into internal-spec dumps.
- Do not assume any supplementary package unless a later human decision explicitly commits one.
- Treat every item below as dependent on final file assembly, even when the caption is already manuscript-safe.

## Proposed main-text sequence

### Figures

1. `Fig 1` -> clinical problem and manuscript scope
2. `Fig 2` -> canonical deterministic state-space backbone
3. `Fig 3` -> observation and control semantics
4. `Fig 4` -> inference boundary and counterfactual boundary

### Tables

1. `Table 1` -> canonical state, outputs, controls, and key parameter roles
2. `Table 2` -> frozen population layer and reading rules
3. `Table 3` -> claims boundary and truth hierarchy
4. `Table 4` -> limitations and falsifiers

This sequence mirrors the current manuscript flow in `P1_MASTER.md` and keeps scope, canon, boundary, and limitations visible in main text.

## Candidate map

| item | type | submission status | manuscript section served | source artifact / source file | caption status | export still needed | human decision still needed | notes |
|---|---|---|---|---|---|---|---|---|
| `Fig 1` | `figure` | `main text candidate` | `Clinical problem and intended use` | `papers/paper1/figures/P1_FIGURE_INVENTORY.md`; `papers/paper1/manuscript/P1_MASTER.md`; `papers/paper1/figures/P1_CAPTIONS.md` | `submission-ready caption present` | `yes` | `yes` | Keep purely conceptual and non-validating. |
| `Fig 2` | `figure` | `main text candidate` | `Canonical state-space specification` | `papers/paper1/figures/P1_FIGURE_INVENTORY.md`; `papers/paper1/manuscript/P1_MASTER.md`; `papers/paper1/figures/P1_CAPTIONS.md` | `submission-ready caption present` | `yes` | `yes` | Show only the canonical three-state backbone and `mu_t` semantics. |
| `Fig 3` | `figure` | `main text candidate` | `Observation and control semantics` | `papers/paper1/figures/P1_FIGURE_INVENTORY.md`; `papers/paper1/manuscript/P1_MASTER.md`; `papers/paper1/figures/P1_CAPTIONS.md` | `submission-ready caption present` | `yes` | `yes` | Preserve AL/SE separation and ortho-k optical/corneal channel. |
| `Fig 4` | `figure` | `main text candidate` | `Inference boundary by regimes A/B/C/D`; `Counterfactual semantics as model-conditioned` | `papers/paper1/figures/P1_FIGURE_INVENTORY.md`; `papers/paper1/manuscript/P1_MASTER.md`; `papers/paper1/figures/P1_CAPTIONS.md` | `submission-ready caption present` | `yes` | `yes` | Must remain boundary-setting, not validating. |
| `Table 1` | `table` | `main text candidate` | `Canonical state-space specification`; `Observation and control semantics` | `papers/paper1/figures/P1_TABLE_INVENTORY.md`; `papers/paper1/manuscript/P1_MASTER.md`; `papers/paper1/figures/P1_CAPTIONS.md` | `submission-ready caption present` | `yes` | `yes` | Keep concise and manuscript-facing. |
| `Table 2` | `table` | `main text candidate` | `Population layer as frozen operating point` | `papers/paper1/figures/P1_TABLE_INVENTORY.md`; `papers/paper1/manuscript/P1_MASTER.md`; `papers/paper1/figures/P1_CAPTIONS.md` | `submission-ready caption present` | `yes` | `yes` | Do not present the operating point as an external norm. |
| `Table 3` | `table` | `main text candidate` | `Claims permitted / claims not permitted` | `papers/paper1/figures/P1_TABLE_INVENTORY.md`; `papers/paper1/manuscript/P1_MASTER.md`; `papers/paper1/figures/P1_CAPTIONS.md` | `submission-ready caption present` | `yes` | `yes` | Keep the truth hierarchy explicit in main text. |
| `Table 4` | `table` | `main text candidate` | `Limitations and falsifiers` | `papers/paper1/figures/P1_TABLE_INVENTORY.md`; `papers/paper1/manuscript/P1_MASTER.md`; `papers/paper1/figures/P1_CAPTIONS.md` | `submission-ready caption present` | `yes` | `yes` | Do not demote limitations into optional material by default. |

## Optional items

### Graphical abstract candidate

- `No committed graphical abstract output exists in the current package.`
- If a later journal workflow explicitly requests one, derive it only from the conceptual scope of `Fig 1` and the canonical backbone of `Fig 2`.
- Status for this pass: `hold`
- Export still needed: `yes`
- Human decision still needed: `yes`
- Boundary reminder: keep it conceptual, non-empirical, and non-validating.

### Highlights candidate

- `No committed highlights artifact exists in the current package.`
- If highlights are later required, derive text-only bullets from `P1_MASTER.md`, `P1_ABSTRACT.md`, and the current caption set.
- Status for this pass: `hold`
- Human decision still needed: `yes`

### Backup-only material

- `None explicitly demoted at this pass.`
- If a later compression pass becomes necessary, do not move `Table 3` or `Table 4` out of main text without explicit editorial review, because they carry the claims boundary and limitation visibility of the paper.

## Assembly dependencies still open

- Final figure files are not yet assembled.
- Final table files are not yet assembled.
- Final owner or exporter assignment remains open.
- Supplementary-file commitment remains undecided.
- Final submission filenames and journal-style packaging remain open.

## Submission-facing reminder

The current plan supports a manuscript-facing package of `4` figures and `4` tables, all already represented in the inventory and caption files.
Nothing in this plan should be read as permission to add empirical figures, validation plots, or supplementary bundles that are not already grounded in the current `Paper 1` manuscript package.
