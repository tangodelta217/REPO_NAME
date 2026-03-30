| non_claim_or_boundary | current governed status | enforcing surfaces |
|---|---|---|
| clinical readiness / decision support | `COU_CLINICAL_DECISION_SUPPORT = blocked` | `data/contracts/context_of_use_registry_v1.json`; `docs/implementation/CREDIBILITY_EVIDENCE_PACK_v1.md` |
| pilot ingestion is not fully closed | `COU_PILOT_DATA_INGESTION = partial` | `docs/clinical/PILOT_SITE_STARTER_PACKET_v1.md`; `docs/clinical/CANONICAL_PILOT_FREEZE_POLICY_v1.md` |
| causal counterfactual ranking | blocked by report/output policy and context-of-use posture | `docs/implementation/COUNTERFACTUAL_OUTPUT_POLICY_v1.md`; `src/myopia_twin/reporting/output_contract.py` |
| therapeutic superiority | no clinically settled superiority surface exists | `docs/research/P1_CLAIM_ARTIFACT_TEST_CROSSWALK_v1.md`; `src/myopia_twin/reporting/output_contract.py` |
| multimodal translator validation | gate is `authorized_research_only` and remains research-only | `data/contracts/multimodal_translator_gate_status_v2.json`; `docs/research/MULTIMODAL_TRANSLATOR_EVALUATION_PROTOCOL_v1.md` |
| universal transportability | unresolved by design and still outside P1 support | `docs/research/P1_CLAIM_ARTIFACT_TEST_CROSSWALK_v1.md`; `src/myopia_twin/onset/report.py` |
