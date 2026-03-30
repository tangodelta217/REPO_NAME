FILE: papers/common/research/JOURNAL_TARGETING_DR_v1.md

# Journal Targeting Memo

## Executive summary

**Paper 1 (foundational / theoretical / scientific specification; not a clinical validation study)**  
**Primary target:** Vision Research (Elsevier). citeturn26view0turn18search0  
**Backup target:** BMC Ophthalmology (Springer Nature / BMC). citeturn31view0turn30view0  
**Conservative rationale:** Vision Research explicitly publishes theoretical and computational analyses in vision science, making it the lowest-risk “scope fit” candidate for a deterministic, physiology-informed state-space specification paper as long as it is not framed as a clinical prediction/validation report. citeturn26view0 BMC Ophthalmology is a viable backup because it allows research articles presenting new computational methods, but it is more likely to trigger “clinically oriented reviewer expectations,” so it should be treated as a backup unless Paper 1 is packaged with clearly bounded, research-only intended use and carefully avoids suggestive “clinical readiness” language. citeturn31view0turn30view0

**Paper 2 (empirical; research-only; observational; model-conditioned; not causal-comparative therapeutic)**  
**Primary target:** BMJ Open Ophthalmology (BMJ). citeturn19search2turn1search1turn38search0  
**Backup target:** BMC Ophthalmology (Springer Nature / BMC). citeturn31view0turn30view0  
**Conservative rationale:** BMJ Open Ophthalmology is explicitly positioned as an open-access ophthalmology/vision-science venue and provides concrete constraints (word limit, structured abstract, figure/table caps) that fit a “methods + observational evidence layer” paper, provided the manuscript repeatedly prevents causal-performance drift (no therapeutic superiority, no causal effects). citeturn19search2turn1search1 It also requires a Data Availability Statement for research articles, which aligns with Paper 2’s provenance and audit framing. citeturn38search0 BMC Ophthalmology remains a credible backup with clear pathways for computational-method papers, and its availability-oriented article types (software/database) can serve as a “Plan B” if reviewers push for a stronger reproducibility/open-artifact posture. citeturn31view0turn35view0turn36view0

## Paper 1 candidates

### Vision Research (Elsevier, ScienceDirect)

- **journal**: Vision Research. citeturn18search0turn26view0  
- **paper_fit**: High, if positioned as a theoretical/computational analysis and scientific specification (not a clinical validation paper). citeturn26view0  
- **why_fit**: The journal explicitly publishes “theoretical and computational analyses” and encourages theoretical/computational papers that organize existing facts or point to new verifiable observations. citeturn26view0  
- **reasons_to_avoid**:  
  - The journal notes it does not routinely publish methods papers and will consider methods when tested/validated on real data; if Paper 1 is framed as a “method/tool,” it may trigger a validation expectation mismatch. citeturn26view0  
- **whether_methods_or_theory_papers_fit**:  
  - Theory/computation: Yes (explicit). citeturn26view0  
  - Methods: “not routinely,” conditional. citeturn26view0  
- **article_type**: Research article. citeturn26view0  
- **abstract_format**: Unstructured; ≤250 words; no subheadings. citeturn27view0  
- **word_limit**: not clearly specified. citeturn26view0  
- **figure_table_limits**: not clearly specified. citeturn26view0  
- **supplementary_policy**: Supplementary material is supported/encouraged; must be relevant and submitted with the manuscript. citeturn27view0  
- **open_access_notes**: The journal “supports open access” and is listed as “open archive” on its author guide page. citeturn26view0  
- **data_code_policy**:  
  - Requires Option C research data instructions: deposit data in a relevant repository, cite/link the dataset, or explain why data cannot be shared. citeturn33view0  
  - Defines research data broadly to include software/code/models/algorithms/protocols. citeturn33view0  
- **AI_disclosure_notes**:  
  - Requires a “Declaration of generative AI use” upon submission; AI tools cannot be listed as authors; disclosure statement should be added before references (new section). citeturn33view2turn14search0  
  - Generative AI restrictions for images/artwork are stated (no AI-generated/altered images; additional limitations for graphical abstracts/cover art). citeturn33view2  
- **likely_reviewer_expectations**: A theory/computation audience will generally expect a crisp, falsifiable specification, clarity on assumptions, and a clear separation between mechanistic structure vs. clinical inference claims. This aligns well if Paper 1 is framed as “specification + disciplined boundaries,” not as “clinical prediction.” citeturn26view0  
- **submission-risk traps**:  
  - Using “digital twin” language that implies clinical decision support, deployment readiness, or validated prognostic performance (these are not aligned with Paper 1’s intended non-use).  
  - Accidentally presenting counterfactuals as causal treatment effects (Vision Research does not require causal claims; but reviewers may object to overreach).  
- **source links** (official):  
  - Vision Research Guide for Authors (aims/scope; abstract ≤250; AI disclosure; data policy). citeturn26view0turn27view0turn33view0turn33view2  

### BMC Ophthalmology (Springer Nature / BMC)

- **journal**: BMC Ophthalmology. citeturn30view0turn31view0  
- **paper_fit**: Moderate (backup), best if Paper 1 is framed as a “computational method/specification” and includes sufficient demonstration artifacts to satisfy “original primary research / new computational method” expectations, while remaining explicitly non-clinical. citeturn31view0  
- **why_fit**: Research articles may “present a new experimental or computational method, test or procedure.” citeturn31view0  
- **reasons_to_avoid**:  
  - The journal is ophthalmology-focused and can attract reviewers expecting clinical datasets, patient outcomes, or clinical validation framing. (This is not a policy statement; it is an editorial risk inference from typical audience and scope.) citeturn30view0turn31view0  
- **whether_methods_or_theory_papers_fit**:  
  - Computational method papers: Yes (explicit). citeturn31view0  
  - Pure theory note with no method evaluation: riskier, because “original primary research” is emphasized. citeturn31view0  
- **article_type**: Research article. citeturn31view0  
- **abstract_format**: Structured; ≤350 words; required headings (Background, Methods, Results, Conclusions, + Trial registration if applicable). citeturn31view0  
- **word_limit**: not clearly specified. citeturn31view0turn29view0  
- **figure_table_limits**: not clearly specified. citeturn29view0turn31view0  
- **supplementary_policy**: Additional files supported; max file size per additional file is stated (20 MB each) in general submission guidance. citeturn29view0  
- **open_access_notes**: Open access is stated on the journal page. citeturn30view0turn31view0  
- **data_code_policy**:  
  - Strong encouragement to make datasets available; may require repository deposition where community expectations exist; includes required “Availability of data and materials” in declarations. citeturn31view0turn29view0  
- **AI_disclosure_notes**:  
  - The journal pages state LLMs like ChatGPT do not satisfy authorship criteria; use of an LLM should be documented in Methods (or suitable alternative). citeturn31view0turn35view0turn36view0  
- **likely_reviewer_expectations**: Ophthalmology reviewers may prioritize clarity on endpoint definitions, measurement context, and limitations/transportability; also “what is evidence vs. hypothesis.” This is compatible with your boundary framing if it remains consistently explicit. citeturn31view0turn30view0  
- **submission-risk traps**:  
  - Paper 1 being mistaken as a “prediction model paper” or a “clinical tool readiness” claim if the introduction talks in outcome- or deployment-forward language.  
  - Under-specifying data availability strategy (the journal expects explicit data availability statements and openness posture). citeturn29view0turn31view0  
- **source links** (official):  
  - BMC Ophthalmology submission guidelines and Research article instructions. citeturn30view0turn31view0  

### Eye and Vision (Springer Nature / BMC)

- **journal**: Eye and Vision. citeturn18search2turn21view0  
- **paper_fit**: Moderate-to-low for Paper 1, unless Paper 1 can be credibly positioned as “original research” rather than a theory-only manuscript. citeturn21view0  
- **why_fit**: The aims & scope includes “theoretical” investigations in ophthalmology/vision science. citeturn18search2  
- **reasons_to_avoid**: The Research article type is framed as “original primary research,” with Methods/Results/structured abstract expectations; a pure specification paper with no primary research component may be a mismatch. citeturn21view0  
- **whether_methods_or_theory_papers_fit**: not clearly specified (the journal’s Research article guidance emphasizes primary research rather than a dedicated “theory note” category). citeturn21view0turn20view0  
- **article_type**: Research. citeturn21view0  
- **abstract_format**: Structured; ≤350 words; headings (Background, Methods, Results, Conclusions, + Trial registration if applicable). citeturn21view0  
- **word_limit**: not clearly specified. citeturn21view0turn20view0  
- **figure_table_limits**: not clearly specified (but figure file size and figure/table formatting constraints are specified). citeturn20view0  
- **supplementary_policy**: Additional files supported; each additional file max size is specified (20 MB). citeturn20view0  
- **open_access_notes**: Open access publishing model is indicated. citeturn21view0  
- **data_code_policy**: Data availability statements are expected (“Availability of data and materials” section), and community repository deposition may be mandatory depending on norms. citeturn20view0turn21view0  
- **AI_disclosure_notes**: LLMs such as ChatGPT do not satisfy authorship criteria; use should be documented in Methods. citeturn21view0  
- **likely_reviewer_expectations**: A clinical/translational readership may push for external validation or clinical data if “digital twin” is interpreted clinically. This risk must be countered by strong intended non-use language. citeturn21view0turn18search2  
- **submission-risk traps**: “digital twin” being read as a clinical decision support claim; insufficiently explicit non-use.  
- **source links** (official):  
  - Aims & scope; Research submission guidelines. citeturn18search2turn21view0turn20view0  

### PLOS ONE (PLOS)

- **journal**: PLOS ONE. citeturn23search6turn9search9turn37view0  
- **paper_fit**: Moderate (backup-of-backup) if Paper 1 includes enough concrete, reproducible artifacts (code/spec/tests) and is written as a rigorous scientific contribution rather than a “position paper.”  
- **why_fit**:  
  - No restrictions on word count, number of figures, or amount of supporting information (helps accommodate a specification-heavy manuscript). citeturn23search6  
- **reasons_to_avoid**:  
  - Strong data availability posture: PLOS journals require data necessary to replicate findings to be publicly available (with limited exceptions). citeturn9search9turn37view0  
  - Paper 1 being perceived as lacking “results,” depending on how it is written (editorial risk).  
- **whether_methods_or_theory_papers_fit**: not clearly specified (PLOS ONE is broad; fit will depend on whether the manuscript is framed as a rigorous, reproducible contribution with non-overclaimed conclusions). citeturn23search6turn37view0  
- **article_type**: Research article. citeturn23search6  
- **abstract_format**: not clearly specified (PLOS ONE has general formatting rules; confirm during final targeting pass). citeturn23search6  
- **word_limit**: No restrictions on word count. citeturn23search6  
- **figure_table_limits**: No restrictions stated in submission guidelines. citeturn23search6  
- **supplementary_policy**: Supporting Information allowed. citeturn23search6  
- **open_access_notes**: Open access. (General PLOS posture.) citeturn37view0  
- **data_code_policy**: Data availability is required and is a core expectation. citeturn9search9turn37view0  
- **AI_disclosure_notes**: PLOS implemented a policy requiring authors to disclose AI tools used in the study or an article’s contents. citeturn37view0  
- **likely_reviewer_expectations**: Strong emphasis on reproducibility, transparency, and avoiding claims that exceed presented evidence. citeturn37view0  
- **submission-risk traps**: Missing public-facing artifact strategy (data/code), and allowing “digital twin” to be interpreted as clinical readiness.  
- **source links** (official):  
  - PLOS ONE Submission Guidelines; PLOS data availability; PLOS research integrity policy on AI tool disclosure. citeturn23search6turn9search9turn37view0  

### Scientific Reports (Springer Nature)

- **journal**: Scientific Reports. citeturn17search9turn16search2  
- **paper_fit**: Low for Paper 1 (unless Paper 1 includes a strong “results” component), because its constraints and general expectations are oriented toward complete research articles rather than purely foundational specifications.  
- **why_fit**: Broad scope; can publish computational work.  
- **reasons_to_avoid**: Main-text word cap and short abstract make it harder to publish a “specification-heavy foundation” without compressing or moving too much into supplementary. citeturn17search9  
- **whether_methods_or_theory_papers_fit**: not clearly specified. citeturn17search9  
- **article_type**: Article. citeturn17search9  
- **abstract_format**: ≤200 words. citeturn17search9  
- **word_limit**: Main text ≤4,500 words (with exclusions stated). citeturn17search9  
- **figure_table_limits**: not clearly specified in the snippet consulted (verify during final targeting pass). citeturn17search9  
- **supplementary_policy**: not clearly specified.  
- **open_access_notes**: Open access (Scientific Reports is an open access journal). citeturn17search9  
- **data_code_policy**: not clearly specified.  
- **AI_disclosure_notes**: Nature Portfolio AI editorial policy states LLMs do not satisfy authorship criteria and that use of an LLM should be documented in the Methods section (with exceptions for copy-editing). citeturn16search2  
- **likely_reviewer_expectations**: Standard research-article expectations with coherent evidence, rather than a “manuscript backbone/specification.”  
- **submission-risk traps**: Overcompression of boundary/limitations → accidental overclaim.  
- **source links** (official):  
  - Scientific Reports submission guidelines; Nature Portfolio AI policy. citeturn17search9turn16search2  

## Paper 2 candidates

### BMJ Open Ophthalmology (BMJ)

- **journal**: BMJ Open Ophthalmology. citeturn19search2turn1search1turn38search0  
- **paper_fit**: High, if Paper 2 is positioned explicitly as research-only, observational, model-conditioned evidence (and repeatedly not causal).  
- **why_fit**: Aims/scope frames the journal as open access, ophthalmology/vision science, and it publishes “high quality” peer-reviewed content. citeturn19search2turn19search24  
- **reasons_to_avoid**: If the manuscript language implies causal effect estimation or therapeutic superiority, reviewers may push it into a comparative-effectiveness frame (editorial risk).  
- **whether_methods_or_theory_papers_fit**: not clearly specified (the journal is broad in ophthalmology/vision science; Paper 2 is empirical so this is a weaker concern than for Paper 1). citeturn19search2turn1search1  
- **article_type**: not clearly specified (recommend positioning as Original research / Research article). citeturn1search1turn19search3  
- **abstract_format**: Structured; ≤300 words. citeturn1search1  
- **word_limit**: 4,000 words. citeturn1search1  
- **figure_table_limits**: Total 5 figures/tables. citeturn1search1  
- **supplementary_policy**: not clearly specified.  
- **open_access_notes**: Open access; APC is stated (GBP 2,390, excluding VAT for UK/EU where applicable). citeturn16search3turn39search3  
- **data_code_policy**: Research articles must contain a Data Availability Statement and refer to BMJ data sharing policy. citeturn38search0turn38search3  
- **AI_disclosure_notes**: BMJ states AI technologies will not be accepted as authors. citeturn14search5turn14search9  
- **likely_reviewer_expectations**:  
  - Ophthalmology-facing clarity on endpoints, measurement context, and the meaning of “provenance.”  
  - Strong transparency posture (data availability statement). citeturn38search0turn1search1  
  - Explicit non-causal framing in observational pipelines (editorial expectation inference).  
- **submission-risk traps**:  
  - “Ranking stability” interpreted as “best treatment” ranking.  
  - “Replay windows” interpreted as causal effect estimation.  
  - Under-documenting data availability or access conditions relative to stated policy. citeturn38search0turn1search1  
- **source links** (official):  
  - About (aims/scope); Information for Authors (word/abstract/figures); Data sharing policy hub; BMJ AI use statement. citeturn19search2turn1search1turn38search3turn14search5  

### BMC Ophthalmology (Springer Nature / BMC)

- **journal**: BMC Ophthalmology. citeturn30view0turn31view0turn31view1turn36view0  
- **paper_fit**: High as backup; also offers alternative article-type pathways (Software article / Database article) if you decide to publish a distinct artifact-centered manuscript later. citeturn35view0turn36view0  
- **why_fit**:  
  - Scope covers “prevention, diagnosis and management of eye disorders,” and research articles can present new computational methods. citeturn30view0turn31view0  
- **reasons_to_avoid**:  
  - If Paper 2 is written as “therapeutic ranking,” it can be misread as comparative-effectiveness; must keep the causal boundary very visible.  
- **whether_methods_or_theory_papers_fit**: Empirical + computational method: Yes. citeturn31view0  
- **article_type**: Research article (recommended). citeturn31view0  
- **abstract_format**: Structured; ≤350 words. citeturn31view0  
- **word_limit**: not clearly specified. citeturn31view0turn30view0  
- **figure_table_limits**: not clearly specified. citeturn30view0turn31view0  
- **supplementary_policy**: Additional files supported (including large tables/datasets as additional files); per-file max size is specified in general guidelines. citeturn29view0turn30view0  
- **open_access_notes**: Open access. citeturn30view0turn31view0  
- **data_code_policy**: Strong encouragement for data availability; repository deposition may be mandatory for some data types; explicit “Availability of data and materials” section required. citeturn31view0turn29view0  
- **AI_disclosure_notes**: LLMs do not satisfy authorship criteria; use should be documented in Methods (or suitable alternative). citeturn31view0  
- **likely_reviewer_expectations**: Clear Methods/Results and transparency. citeturn31view0  
- **submission-risk traps**:  
  - Downplaying blocked/insufficient-evidence states (if any) to “sell” results.  
  - Weak data/code availability plan. citeturn31view0turn29view0  
- **source links** (official):  
  - BMC Ophthalmology submission guidelines; Research article instructions; optional Software/Database article types. citeturn30view0turn31view0turn35view0turn36view0  

### Eye and Vision (Springer Nature / BMC)

- **journal**: Eye and Vision. citeturn18search2turn21view0  
- **paper_fit**: Moderate as secondary backup; good scope match but similar “clinical interpretation risk” as other ophthalmology journals if non-causal boundaries are not explicit. citeturn18search2turn21view0  
- **why_fit**: Interdisciplinary eye/vision coverage including theoretical and clinical investigations. citeturn18search2  
- **reasons_to_avoid**: Research article format expects full Methods/Results and structured abstract. citeturn21view0  
- **whether_methods_or_theory_papers_fit**: not clearly specified. citeturn21view0turn20view0  
- **article_type**: Research. citeturn21view0  
- **abstract_format**: Structured; ≤350 words. citeturn21view0  
- **word_limit**: not clearly specified. citeturn21view0  
- **figure_table_limits**: not clearly specified. citeturn20view0  
- **supplementary_policy**: Additional files supported; max file size per additional file is specified (20 MB each). citeturn20view0  
- **open_access_notes**: Open access model. citeturn21view0  
- **data_code_policy**: “Availability of data and materials” required; community repository expectations may make deposition mandatory. citeturn20view0turn21view0  
- **AI_disclosure_notes**: LLMs not eligible for authorship; use documented in Methods. citeturn21view0  
- **likely_reviewer_expectations**: Will scrutinize claims of applicability; must clearly separate observational audit from causal inference. citeturn21view0turn18search2  
- **submission-risk traps**: Same as BMJ/BMC: “ranking” interpreted as therapeutic superiority; “replay” interpreted causally.  
- **source links** (official): Aims & scope; Research submission instructions. citeturn18search2turn21view0turn20view0  

### PLOS Digital Health (PLOS)

- **journal**: PLOS Digital Health. citeturn23search1turn25view0turn37view0  
- **paper_fit**: Moderate as cross-domain option; strong for “digital tool + open science” framing but can attract expectations of direct health-outcome impact if the framing is not carefully bounded. citeturn23search1turn25view0  
- **why_fit**: Scope includes boundary-breaking research using digital tools/technologies/data science to advance health and health care. citeturn23search1  
- **reasons_to_avoid**: Must satisfy PLOS-style open data requirements (data underlying findings fully available, with rare exceptions). citeturn25view0turn37view0  
- **whether_methods_or_theory_papers_fit**: Empirical + reproducible method: Yes, but must ensure the manuscript reads as research (not a clinical deployment claim). citeturn25view0turn23search1  
- **article_type**: Research article. citeturn23search16turn25view0  
- **abstract_format**: ≤300 words; no citations; no labeled headings in the abstract even if conceptually segmented. citeturn24view0  
- **word_limit**: No restrictions on word count/figures/supporting info. citeturn25view0  
- **figure_table_limits**: No restrictions stated in guidelines. citeturn25view0  
- **supplementary_policy**: Supporting information and detailed protocols can be uploaded. citeturn24view0turn25view0  
- **open_access_notes**: Open access (PLOS model). citeturn23search1turn37view0  
- **data_code_policy**: Requires data availability posture; policy emphasizes full data underlying findings availability. citeturn24view0turn37view0  
- **AI_disclosure_notes**: PLOS requires disclosure of AI tools used in the study or article contents. citeturn37view0  
- **likely_reviewer_expectations**: Strong open-science expectations; strong skepticism of overclaim; likely requests for clear intended use and limitations. citeturn25view0turn37view0  
- **submission-risk traps**: Under-sharing artifacts; implying causal findings; implying clinical readiness.  
- **source links** (official): Journal information; Submission guidelines; PLOS research integrity policy. citeturn23search1turn24view0turn37view0  

### Scientific Reports (Springer Nature)

- **journal**: Scientific Reports. citeturn17search9turn16search2  
- **paper_fit**: Moderate as broad backup if Paper 2 is presented as a complete research article with clear results and boundaries; less optimal than domain journals. citeturn17search9  
- **why_fit**: Broad computational and biomedical audience; open access. citeturn17search9  
- **reasons_to_avoid**: Tight text/abstract constraints relative to a provenance-heavy empirical report and potential reviewer expectations of stronger “headline results.” citeturn17search9  
- **whether_methods_or_theory_papers_fit**: not clearly specified. citeturn17search9  
- **article_type**: Article. citeturn17search9  
- **abstract_format**: ≤200 words. citeturn17search9  
- **word_limit**: Main text ≤4,500 words (with exclusions stated). citeturn17search9  
- **figure_table_limits**: not clearly specified. citeturn17search9  
- **supplementary_policy**: not clearly specified.  
- **open_access_notes**: Open access. citeturn17search9  
- **data_code_policy**: not clearly specified.  
- **AI_disclosure_notes**: Nature Portfolio AI editorial policy includes authorship and disclosure expectations for LLM use. citeturn16search2  
- **likely_reviewer_expectations**: Full-story research article; strong clarity on methods and claims boundaries.  
- **submission-risk traps**: “Ranking stability” oversold as therapeutic ranking; “replay audit” oversold as causal.  
- **source links** (official): Scientific Reports submission guidelines; Nature Portfolio AI policy. citeturn17search9turn16search2  

## Comparative decision table

| paper | primary_target_journal | backup_journal | paper_fit | why_fit | article_type | abstract_format | word_limit | figure_table_limits | supplementary_policy | open_access_notes | data_code_policy | AI_disclosure_notes | special_instructions |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Paper 1 | Vision Research | BMC Ophthalmology | High | Vision Research explicitly publishes theoretical/computational analyses; minimizes “validation study” expectation if framed correctly. citeturn26view0 | Research article citeturn26view0 | Unstructured; ≤250 words; no subheadings. citeturn27view0 | not clearly specified | not clearly specified | Supported/encouraged. citeturn27view0 | Supports open access; open archive. citeturn26view0 | Option C: deposit and cite/link dataset or explain why not; “research data” includes code/models. citeturn33view0 | Elsevier requires AI-use declaration; no AI authors; statement before references. citeturn33view2turn14search0 | Title/abstract must never imply clinical validation, deployment readiness, or causal treatment effects; keep “digital twin” framed as research-only mechanistic specification. |
| Paper 2 | BMJ Open Ophthalmology | BMC Ophthalmology | High | Ophthalmology/vision-scope OA venue with clear length + structured abstract constraints; allows empirical research if non-causal boundaries are explicit. citeturn19search2turn1search1 | not clearly specified (recommend “Original research”). citeturn1search1turn19search3 | Structured; ≤300 words. citeturn1search1 | 4,000 words. citeturn1search1 | Total 5 figures/tables. citeturn1search1 | not clearly specified | OA; APC stated. citeturn16search3turn39search3 | Research articles must contain a Data Availability Statement; see BMJ data sharing policy. citeturn38search0turn38search3 | BMJ: AI cannot be an author. citeturn14search5 | Repeatedly label replay/ranking as observational + model-conditioned; explicitly exclude causal inference/comparative-effectiveness interpretations to prevent scope drift. |

## Final recommendation

### Best primary target for Paper 1
Vision Research. citeturn26view0turn18search0  

### Best backup for Paper 1
BMC Ophthalmology. citeturn31view0turn30view0  

### Best primary target for Paper 2
BMJ Open Ophthalmology. citeturn19search2turn1search1turn38search0  

### Best backup for Paper 2
BMC Ophthalmology. citeturn31view0turn30view0  

## Submission-risk traps

### Traps for Paper 1

- **Validation creep**: Treating the paper as if it must report prospective clinical validation, external predictive performance, or transportability. (Avoid; not required by Paper 1 scope, and risky given the journal’s methods/validation comments.) citeturn26view0  
- **Clinical implication inflation**: Using phrases that imply clinical decision support, clinical readiness, or efficacy comparisons.  
- **Causal misread**: Writing counterfactual scenarios as if they establish treatment effects.

### Traps for Paper 2

- **Causal-comparative reframing**: “Replay windows” being interpreted as causal effect estimation; “ranking stability” being interpreted as therapeutic superiority.  
- **Evidence-layer confusion**: Mixing “observational support,” “synthetic recovery,” and “model-conditioned outputs” as if they were the same epistemic object.  
- **Data-policy mismatch**: Missing or weak Data Availability Statement and unclear repository/access plan. citeturn38search0turn38search3  

### Traps shared by both papers

- **AI policy noncompliance by omission**: Forgetting required AI-use disclosure statements or journal constraints on AI authorship. citeturn33view2turn14search5turn37view0  
- **Overstating “digital twin”**: The term can prime reviewers toward clinical deployment narratives; both manuscripts must define intended non-use early and repeatedly.

## Transfer notes for Codex CLI

**Goal:** Use this memo as the authoritative source for journal targeting decisions and copy structured fields into the repo’s working files.

- **Copy “Final recommendation” outcomes** into `papers/common/JOURNAL_TARGET_MATRIX.md` as the initial P1/P2 primary+backup assignments, along with key fit notes and policy constraints. (Use the Comparative decision table row as the canonical transfer skeleton.)
- **Copy the primary-journal constraints and “special instructions”** into:
  - `papers/paper1/submission/P1_JOURNAL_ADAPTATION.md` (from Paper 1 → Vision Research details; and backup BMC Ophthalmology constraints)  
  - `papers/paper2/submission/P2_JOURNAL_ADAPTATION.md` (from Paper 2 → BMJ Open Ophthalmology details; and backup BMC Ophthalmology constraints)
- **Do not transfer** any “editorial risk inference” language as if it were a journal policy; keep only policy-backed constraints with citations, and mark other statements as risk/forecast.

---

FILE: papers/paper1/submission/P1_JOURNAL_ADAPTATION_INPUT.md

# Paper 1 Journal Adaptation Input

## Selected primary target

**Vision Research (Elsevier).** citeturn26view0turn18search0

## Selected backup target

**BMC Ophthalmology (Springer Nature / BMC).** citeturn31view0turn30view0

## Why this journal fits Paper 1

Vision Research explicitly publishes “theoretical and computational analyses” in vision science and frames theoretical/computational papers as contributions that organize known facts or point to new verifiable observations. citeturn26view0 This is the closest official scope alignment to a deterministic, physiology-informed digital twin specification that is intentionally not a clinical validation study.

The dominant desk-reject risk for Paper 1 is “insufficient empirical validation” if the manuscript reads like a clinical prediction tool paper. Vision Research reduces (but does not eliminate) that risk because it explicitly accommodates theory/computation as a primary contribution type. citeturn26view0 The editorial adaptation should therefore emphasize:
- “foundational scientific specification” and “theoretical/computational analysis” language, consistent with the scope. citeturn26view0  
- intended non-use: no claims of clinical deployment readiness, no prospective validation, no causal treatment effects.

If a mismatch risk remains, it is mainly because Vision Research states it does not routinely publish methods papers (unless tested/validated on real data). citeturn26view0 The mitigation is to avoid framing Paper 1 as a “methods paper” and instead frame it as a theoretical and computational model specification for ocular growth with explicit falsifiers and boundaries.

## Article type recommendation

**Research article** (theoretical/computational). citeturn26view0

## Abstract format requirements

- Unstructured abstract. citeturn27view0  
- ≤250 words. citeturn27view0  
- No subheadings / no segmented headings inside the abstract. citeturn27view0  
- Avoid references in the abstract (unless essential). citeturn27view0  

## Word limit

not clearly specified. citeturn26view0

## Figure and table constraints

not clearly specified. citeturn26view0

## Supplementary material policy

- Supplementary materials are supported/encouraged and must be submitted with the manuscript; they should be accurate and relevant. citeturn27view0  

## Data / code availability expectations

Vision Research applies Elsevier’s research data guidance (Option C), requiring authors to deposit research data in a relevant repository, cite/link it in the article, or provide a statement explaining why data cannot be shared. citeturn33view0

“Research data” is described broadly to include software, code, models, algorithms, protocols, and methods (not just datasets). citeturn33view0

## AI disclosure notes

- Elsevier requires authors to declare generative AI use in manuscript preparation; AI tools cannot be listed as authors; disclosure should be added as a new section before the references and will appear in the published work. citeturn33view2turn14search0  
- Elsevier/this journal does not permit use of generative AI to create or alter images in submitted manuscripts (and also states additional restrictions around artwork/graphical abstracts). citeturn33view2  

## Cover letter adaptation notes

- Open with: “This submission is a theoretical and computational specification of a deterministic, physiology-informed model of pediatric ocular growth in myopia; it is not a clinical validation study.” (Scope alignment.) citeturn26view0  
- Add an explicit intended use / intended non-use paragraph:
  - intended use: research-facing mechanistic specification + auditable simulation semantics.
  - intended non-use: no clinical deployment decisions, no causal treatment effects, no validated predictive performance.
- Offer reviewer-fit suggestions: vision science computational modeling + myopia physiology specialists (not “clinical trialists” as primary reviewers).

## Title adaptation notes

- Use titles that read like a theory/computation paper (e.g., “A deterministic state-space specification for pediatric ocular growth in myopia: …”).  
- Avoid title tokens that signal clinical readiness (“clinical digital twin for decision support,” “validated,” “predicts progression in clinic,” etc.).

## Abstract adaptation notes

- Since the abstract has no headings, incorporate: purpose → approach (specification) → what is provided (state, observation/control semantics, regimes boundary) → what is explicitly not claimed (no clinical validation; no causal inference). citeturn27view0  
- Avoid methodological detail and statistical-test details in the abstract. citeturn27view0  

## Section-level adaptation notes

### Introduction
- Frame myopia as a vision-science and ocular-growth problem; motivate mechanistic interpretability and auditability (not “predictive performance”).  
- Keep “digital twin” defined conservatively as a research model, not a clinical device.

### Methods / theory framing
- Present the state-space specification as the core contribution; explicitly state falsifiers / testable consequences.  
- Keep “counterfactuals” described as model-conditioned scenario analyses (avoid causal language).

### Discussion
- Emphasize what the paper contributes to theory/specification and what it enables for subsequent empirical work, without claiming that the subsequent work has already happened.

### Limitations
- Make the “non-validation” status explicit early in limitations (do not bury it).  
- Include transportability limitations and measurement-dependency limitations as conceptual boundaries (not implementation bugs).

### Intended use / non-use
- Put intended non-use in multiple places (end of introduction, in discussion, and in a dedicated “claims not permitted” block) to prevent reviewer misinterpretation.

## Reviewer expectation forecast

- **Likely positive:** reviewers aligned to theoretical/computational vision science may value a disciplined state-space formulation that is auditable and falsifiable. citeturn26view0  
- **Likely objections:** some reviewers may ask for external/clinical validation if they interpret the work as a “method/tool.” The manuscript should preempt this by stating it is not a validation paper and by choosing theory/analysis language consistent with journal scope. citeturn26view0  
- **Wording to avoid:** phrases that sound like “clinical prediction model” or “clinical decision support.”

## Hard no-go phrasings

Avoid phrases that imply:
- “clinically validated,” “prospectively validated,” “externally validated performance,” “clinically deployable.”  
- “treatment effect,” “causal effect,” “therapeutic superiority,” “proves efficacy.”  
- “ready for clinical use,” “clinical standard,” “normative population reference.”

## Journal-specific boundary reminders

- Paper 1 remains a foundational / theoretical / scientific specification manuscript; it must not be reframed as a clinical validation study.  
- Do not add causal inference framing for counterfactuals.  
- Ensure Elsevier AI disclosure and data-sharing expectations are met (AI declaration section; data repository links or justification). citeturn33view2turn33view0  

## Source links

- Vision Research Guide for Authors (aims/scope; abstract limits; AI declaration requirement; data policy). citeturn26view0turn27view0turn33view0turn33view2  
- Elsevier generative AI author policy page (disclosure expectations). citeturn14search0  
- BMC Ophthalmology Research article guidelines (backup journal; computational method acceptance; structured abstract). citeturn31view0  

---

FILE: papers/paper2/submission/P2_JOURNAL_ADAPTATION_INPUT.md

# Paper 2 Journal Adaptation Input

## Selected primary target

**BMJ Open Ophthalmology (BMJ).** citeturn19search2turn1search1turn38search0

## Selected backup target

**BMC Ophthalmology (Springer Nature / BMC).** citeturn31view0turn30view0

## Why this journal fits Paper 2

BMJ Open Ophthalmology positions itself as an open-access ophthalmology and vision-science journal and provides concrete author constraints (word count, structured abstract cap, and a figure/table cap) that match a disciplined empirical manuscript. citeturn19search2turn1search1

Paper 2’s subject (treatment provenance, observational replay windows, ranking stability under frozen cohorts) can be framed as clinically relevant research infrastructure and transparency work—without making causal or therapeutic-superiority claims—so long as the manuscript repeatedly and explicitly prevents that misreading.

A key fit advantage is that BMJ Open Ophthalmology requires a Data Availability Statement in research articles and points authors to BMJ’s data sharing policy framework. citeturn38search0turn38search3 This aligns with Paper 2’s emphasis on provenance and auditability.

If mismatch risk exists, it is primarily interpretive: reviewers might push the manuscript into a “comparative effectiveness” frame if the language is insufficiently careful (this is an editorial-risk inference, not a documented policy).

## Article type recommendation

not clearly specified (recommend: Original research / Research article). citeturn1search1turn19search3

## Abstract format requirements

- Structured abstract. citeturn1search1  
- ≤300 words. citeturn1search1  

## Word limit

4,000 words. citeturn1search1

## Figure and table constraints

Total 5 figures/tables. citeturn1search1

## Supplementary material policy

not clearly specified.

## Data / code availability expectations

- Research articles must include a Data Availability Statement. citeturn38search0  
- The author guidance points to BMJ’s data sharing policy framework as the reference policy layer. citeturn38search0turn38search3  

## AI disclosure notes

- BMJ states AI technologies will not be accepted as authors (humans-only authorship). citeturn14search5turn14search9  

## Cover letter adaptation notes

- Position Paper 2 as an empirical, research-only manuscript on transparency and methodological governance in pediatric myopia modeling.  
- Put a “non-causal” paragraph in the cover letter:
  - replay windows = observational consistency audit under model-conditioned assumptions  
  - ranking stability = stability metric under frozen cohorts, not therapeutic superiority  
- Highlight compliance posture: Data Availability Statement included, plus an explicit access plan consistent with BMJ policy. citeturn38search0turn38search3  

## Title adaptation notes

- Include “observational,” “model-conditioned,” or “provenance” in the title to prevent therapeutic-ranking misread.  
- Avoid: “best treatment,” “treatment effect,” “superiority,” “effectiveness ranking.”

## Abstract adaptation notes

- In the structured abstract, ensure “Methods” explicitly states observational + model-conditioned scope and explicitly excludes causal inference.  
- In “Results,” report only what is defensible within the frozen-cohort/release boundary (avoid any phrasing that sounds like causal effect or clinical recommendation).  
- In “Conclusions,” emphasize reporting/audit utility, not clinical deployment.

## Section-level adaptation notes

### Introduction
- Frame the clinical problem as: evidence is heterogeneous and observational data are messy, so provenance and auditability matter for research quality and future validation planning—not for immediate care decisions.

### Problem statement
- Define the failure mode being addressed: provenance ambiguity + confounded observational windows → risk of overclaim; therefore you report “what is supported vs blocked vs insufficient.”

### Methods
- Use explicit “not causal” language and, where needed, explain why the design cannot support causal claims (confounding, selection bias, washout measurement constraints).  
- Keep “ranking stability” defined as a property of the model-conditioned evidence surface under a specific freeze, not as global truth.

### Results
- Ensure results language never implies “treatment works better” or “patients benefit more.”  
- Prefer phrasing like “supported evidence layer,” “blocked,” “insufficient support,” “consistent/inconsistent under model assumptions.”

### Discussion
- Focus on transparency, governance, and what the results do and do not justify.  
- Do not include speculative clinical recommendations.

### Applicability / non-use
- Repeat intended non-use: no clinical decision-making, no threshold approval, no causal effects, no definitive treatment ranking.

### Limitations
- Prioritize limitations that block causal interpretation and transportability.  
- Align limitations with the Data Availability Statement and access constraints (if any). citeturn38search0turn38search3  

## Reviewer expectation forecast

- **Predictable objections about causality:** reviewers may ask for causal effect estimation, propensity methods, or RCT-like framing. Response: state explicitly that the manuscript is not designed for causal inference and that it reports model-conditioned, observationally supported evidence layers.  
- **Predictable objections about applicability:** reviewers may push for clinical recommendations. Response: reiterate intended non-use and explain that this paper is about provenance/audit/reporting governance.  
- **Predictable objections about transportability:** reviewers may ask whether results generalize beyond the frozen cohort. Response: state that transportability is out of scope and not supported without external validation.

## Hard no-go phrasings

Avoid phrases that imply:
- “causal effect,” “treatment effect,” “caused reduction,” “comparative effectiveness,” “superior treatment.”  
- “best treatment,” “ranking of efficacy,” “clinical recommendation.”  
- “validated for clinical use,” “ready for deployment,” “approved thresholds.”

## Journal-specific boundary reminders

- Replay is not causal inference.  
- Ranking stability is not therapeutic superiority.  
- No clinical readiness claims.  
- Do not inflate external validity beyond the frozen cohort/release context.  
- Ensure Data Availability Statement is present and aligned with BMJ policy. citeturn38search0turn38search3  

## Source links

- BMJ Open Ophthalmology About (aims/scope). citeturn19search2  
- BMJ Open Ophthalmology Information for Authors (word limit, abstract, figures/tables). citeturn1search1turn19search3  
- BMJ Open Ophthalmology author guidance: Data Availability Statement requirement. citeturn38search0  
- BMJ journal data sharing policy hub. citeturn38search3  
- BMJ AI use policy statement (AI cannot be an author). citeturn14search5turn14search9