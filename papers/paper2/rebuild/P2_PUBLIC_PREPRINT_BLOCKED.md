# P2 Public Preprint Blocked

Date: `2026-03-27`
Mode: `PUBLIC PREPRINT BLOCKED`

## Decision

Do not release the current `Paper 2` package as a genuine public preprint.

This is not a styling problem.
It is a public-science problem.

## Why Release Is Blocked

### 1. The current package has no public empirical backbone

The repo contains manuscript drafts, source maps, sign-off documents, figure specs, schemas, and pipeline notes.
It does not contain the frozen Paper 2 result artifacts that those documents name.

Without those artifacts, the manuscript cannot support public claims about:

- governance-state distribution
- replay-eligible versus blocked windows
- ranking stability within replay-eligible strata
- counts, flows, or stratum-specific result surfaces

### 2. The current preprint still contains non-release figure handling

The current PDF is not a public scientific package because the main figure section still consists of placeholder panels rather than release-backed visuals.

That fails the release gate directly.

### 3. Results remain mostly architectural

The present `Results` text describes how the release surface is organized and how interpretation should be bounded.
It does not yet show enough public empirical surface to justify a genuine public preprint.

### 4. The evidence chain is circular

The current manuscript can explain itself by pointing to internal repo documents such as the sign-off, evidence ledger, claims boundary, and reporting checklist.
Those documents are valid internal controls.
They are not substitutes for the missing public release outputs.

### 5. Discussion still self-certifies the rebuild

The current public-facing discussion continues to argue for the editorial discipline or reporting architecture of the manuscript itself.
A public preprint needs the discussion to interpret public findings and public limits, not to defend the rebuild process.

## Minimal Credible Path To A Public Preprint

### Step 1

Stage a public-facing frozen result subset in the repo.

Minimum required files are listed in:

- [P2_MINIMAL_RELEASE_REQUIREMENTS.md](/home/tangodelta/Escritorio/Myopia%20Digital%20Twin/papers/paper2/rebuild/P2_MINIMAL_RELEASE_REQUIREMENTS.md)

### Step 2

Shrink the manuscript to what the public artifacts can actually support.

That means:

- no placeholder figures
- no callouts to unstaged assets
- no synthetic or ranking claims unless the corresponding public outputs are staged

### Step 3

Replace circular Results prose with direct empirical reporting copied from the staged artifacts.

### Step 4

Demote sign-off/checklist/claims-boundary documents to internal provenance notes rather than primary public evidence.

### Step 5

Rewrite the Discussion so it interprets the public empirical findings and their limits.

Only after those steps would a public preprint build be scientifically honest.

## Smallest Credible Public Shape

The smallest credible public preprint does not need the current full four-figure plan.
It does need all of the following:

- at least one real main-text empirical table copied from frozen public outputs
- at least one real main-text visual, if any figure callout is kept
- a Results section that reports actual public strata or counts
- a Discussion that interprets those public results rather than the manuscript architecture

## Non-Action In This Pass

No new public PDF was built in this pass.

That is intentional.

The repo does not currently justify a polished public preprint artifact.
