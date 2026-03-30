# Pilot Site Opening Checklist v1

## Purpose

Convert the current pilot protocol, site/device qualification policy, and starter packet into one auditable site-opening workflow.

This workflow is:

- deidentified
- research-use only
- operational rather than clinical
- fail-closed when protocol or harmonization evidence is missing

It does not:

- approve a real site clinically
- imply IRB or sponsor sign-off
- create EHR integration
- change the model core, priors, or inference policy

## Evidence Established

- The canonical clinical pair remains `AL + cycloplegic refraction`.
- Observation provenance must keep device lineage, operator, software version, measurement order, and time-of-day metadata.
- Mixed-device or software-change situations are classified and degraded or blocked; they are not numerically corrected.
- A starter packet can validate the critical visit-level routes for cycloplegia exceptions, ortho-k washout, adherence provenance, and AE linkage.
- Missing protocol elements must remain `unknown`, `not_captured`, `partial`, or `blocked`; they must not be promoted into readiness.

## Working Hypothesis

- A bounded site-opening audit can reduce human intuition drift before any real pilot opening by forcing the repo to answer one operational question:
  - does the site currently prove enough closure to rehearse pilot capture honestly?

## Design Decision

- The machine-readable checklist contract is:
  - [pilot_site_opening_checklist_v1.json](/home/tangodelta/Escritorio/Myopia Digital Twin/data/contracts/pilot_site_opening_checklist_v1.json)
- The runtime helper is:
  - [pilot_site_opening_audit.py](/home/tangodelta/Escritorio/Myopia Digital Twin/src/myopia_twin/io/pilot_site_opening_audit.py)
- The audit consumes exactly three already-governed surfaces:
  - standalone site inventory
  - site/device qualification artifact
  - pilot site starter packet
- The audit emits exactly one operational verdict:
  - `site_opening_pass`
  - `site_opening_partial`
  - `site_opening_blocked`

## Speculation

- A future real opening workflow may need sponsor-specific fields, operator rostering, IRB identifiers, or richer local SOP references.
- Those are not frozen or implied here.

## Checklist Criteria

The site-opening audit checks at least:

1. `inventory_sufficient`
   - required roles `axial_length`, `refraction`, and `keratometry` exist
   - no required role is marked `not_qualified`

2. `device_lineage_documented`
   - inventory, qualification record, and starter packet agree on:
     - `device_role`
     - `manufacturer`
     - `model`
     - `software_version`
     - `site_device_id`

3. `cycloplegia_protocol_documented`
   - baseline and follow-up templates close cycloplegia status
   - the packet includes a `documented_exception` template

4. `measurement_sequence_documented`
   - qualification and visit templates explicitly document:
     - `AL -> refraction -> keratometry`

5. `ortho_k_washout_policy_available`
   - the packet covers unresolved washout and recovered-native-eye states

6. `adherence_and_ae_fields_available`
   - the packet supports:
     - `source_of_adherence`
     - `adherence_source_instrument`
     - minimum AE linkage through `event_ids`

7. `quality_and_provenance_flags_supported`
   - baseline and follow-up templates remain QC-valid and canonical
   - required quality/provenance flags are serialized rather than inferred silently

8. `site_harmonization_readiness`
   - `mixed_unharmonized` or `site_protocol_status = incomplete` block opening
   - documented review-only or harmonized-cross-stack states degrade readiness to `partial`

9. `site_identity_consistent`
   - all surfaces resolve to the same deidentified `site_id`

## Verdict Semantics

### `site_opening_pass`

Use only when:

- every checklist criterion passes
- there is no unresolved mixed-device block
- there is no missing critical packet or qualification closure

Reading:

- the repo can rehearse pilot capture for this deidentified mock site
- this is not a clinical-readiness or deployment claim

### `site_opening_partial`

Use when:

- there are no blocked criteria
- at least one criterion is review-only or harmonization-limited

Typical causes:

- `qualified_after_software_review`
- `provisional_review_only`
- `harmonized_cross_stack`

Reading:

- the site-opening workflow is partly closed and auditable
- more local documentation or review is still required before treating the opening as clean

### `site_opening_blocked`

Use when any blocked criterion exists.

Typical causes:

- missing required device role
- `not_qualified` required device
- invalid qualification payload
- invalid starter packet
- cycloplegia workflow not documented
- canonical AL/refraction/K sequence not documented
- unresolved `mixed_unharmonized`
- `site_protocol_status = incomplete`
- site identifier drift across artifacts

Reading:

- the correct output is to block, not to infer readiness

## Examples

The repo now carries mock audit examples in:

- `examples/pilot_site_opening_mock_audit/site_opening_inventory_example.json`
- `examples/pilot_site_opening_mock_audit/site_opening_pass_example.json`
- `examples/pilot_site_opening_mock_audit/site_opening_partial_example.json`
- `examples/pilot_site_opening_mock_audit/site_opening_blocked_example.json`

These examples are synthetic and deidentified.
