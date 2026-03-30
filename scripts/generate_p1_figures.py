from __future__ import annotations

import json
from pathlib import Path
from textwrap import wrap
from xml.sax.saxutils import escape


REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUTPUT_DIR = REPO_ROOT / "figures" / "p1_v2"


def _load_json(path: Path) -> dict[str, object]:
    return json.loads(path.read_text(encoding="utf-8"))


def _write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip() + "\n", encoding="utf-8")


def _text_block(
    text: str,
    *,
    x: int,
    y: int,
    width_chars: int,
    line_height: int = 16,
    css_class: str = "label",
) -> str:
    lines: list[str] = []
    for paragraph in text.split("\n"):
        if not paragraph:
            lines.append("")
            continue
        lines.extend(wrap(paragraph, width=width_chars))
    tspans: list[str] = []
    for index, line in enumerate(lines):
        dy = "0" if index == 0 else str(line_height)
        tspans.append(
            f'<tspan x="{x}" dy="{dy}">{escape(line)}</tspan>'
        )
    return f'<text class="{css_class}" x="{x}" y="{y}">{"".join(tspans)}</text>'


def _rect(x: int, y: int, width: int, height: int, css_class: str = "box") -> str:
    return (
        f'<rect class="{css_class}" x="{x}" y="{y}" width="{width}" height="{height}" rx="14" ry="14" />'
    )


def _arrow(x1: int, y1: int, x2: int, y2: int, css_class: str = "arrow") -> str:
    return f'<line class="{css_class}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" marker-end="url(#arrowhead)" />'


def _svg_frame(*, width: int, height: int, title: str, body: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">
  <title id="title">{escape(title)}</title>
  <desc id="desc">Repo-governed conceptual asset for Paper 1 v2.</desc>
  <defs>
    <marker id="arrowhead" markerWidth="10" markerHeight="8" refX="9" refY="4" orient="auto">
      <polygon points="0 0, 10 4, 0 8" fill="#1b4332"/>
    </marker>
  </defs>
  <style>
    .bg {{ fill: #f7f5ef; }}
    .box {{ fill: #fffdf6; stroke: #16324f; stroke-width: 2; }}
    .accent {{ fill: #eef5e7; stroke: #355834; stroke-width: 2; }}
    .warn {{ fill: #fff4e6; stroke: #9c5b00; stroke-width: 2; }}
    .muted {{ fill: #edf2f7; stroke: #4a5568; stroke-width: 2; }}
    .title {{ font: 700 26px 'Georgia', 'Times New Roman', serif; fill: #111827; }}
    .subtitle {{ font: 600 16px 'Georgia', 'Times New Roman', serif; fill: #374151; }}
    .label {{ font: 500 14px 'DejaVu Sans', 'Liberation Sans', sans-serif; fill: #111827; }}
    .small {{ font: 500 12px 'DejaVu Sans', 'Liberation Sans', sans-serif; fill: #374151; }}
    .arrow {{ stroke: #1b4332; stroke-width: 2.5; }}
  </style>
  <rect class="bg" x="0" y="0" width="{width}" height="{height}" />
  {body}
</svg>
"""


def _backbone_svg() -> str:
    body = [
        '<text class="title" x="40" y="46">P1 v2 Figure 1. Canonical Backbone and Reading Boundary</text>',
        '<text class="subtitle" x="40" y="74">Three-state monthly core from spec plus non-claim boundary from governed repo posture.</text>',
        _rect(40, 120, 250, 180, "accent"),
        _text_block(
            "Latent state\nx_t = [L_t, C_t, N_t]^T\n\nL_t: axial length [mm]\nC_t: fast inhibitory term [mm/month]\nN_t: non-axial refractive component [D]",
            x=58,
            y=150,
            width_chars=24,
        ),
        _rect(340, 120, 260, 180, "box"),
        _text_block(
            "Deterministic monthly update\n\nL_{t+1} = L_t + (g_em + mu_t - C_t)\nC_{t+1} = rho_C C_t + (1-rho_C)(q_eff(L_t-L_em)+xi beta_C^T u_t)\nN_{t+1} = rho_N N_t + (1-rho_N)n_ref + kappa_N beta_N^T u_t",
            x=358,
            y=148,
            width_chars=31,
        ),
        _rect(650, 120, 260, 180, "warn"),
        _text_block(
            "Reading boundary\n\nAL primary structural endpoint\nSER/SE required secondary output\nNo new latent states\nNo free process noise\nbeta_N keeps ortho-k direct optical channel separate",
            x=668,
            y=148,
            width_chars=28,
        ),
        _arrow(290, 210, 340, 210),
        _arrow(600, 210, 650, 210),
        _rect(40, 340, 870, 80, "muted"),
        _text_block(
            "Hard guard from runtime/spec: g_em(a_t) + mu_t - C_t >= 0. This figure is conceptual governance-aware model framing, not a validation plot or treatment comparison result.",
            x=58,
            y=372,
            width_chars=110,
        ),
    ]
    return _svg_frame(width=960, height=460, title="P1 v2 Figure 1", body="\n  ".join(body))


def _observation_svg() -> str:
    body = [
        '<text class="title" x="40" y="46">P1 v2 Figure 2. Observation, Provenance, Control, and Ortho-k Separation</text>',
        '<text class="subtitle" x="40" y="74">Observation semantics are provenance-aware and treatment exposure is not equivalent to causal effect.</text>',
        _rect(40, 120, 240, 170, "accent"),
        _text_block(
            "Internal state\n\nLatent structure and refractive offset stay inside x_t.\nState is not the same object as clinic observation.",
            x=58,
            y=150,
            width_chars=22,
        ),
        _rect(330, 120, 270, 170, "box"),
        _text_block(
            "Observation operator\n\nAL anchor\nSER plus cycloplegia\nDevice lineage\nMeasurement order\nWashout / contamination gating",
            x=348,
            y=150,
            width_chars=24,
        ),
        _rect(650, 120, 260, 170, "warn"),
        _text_block(
            "Control semantics\n\neffective exposure u_t\nmodel-conditioned counterfactuals\northo-k keeps direct optical/corneal branch via beta_N\nrefractive shift is not automatically structural slowing",
            x=668,
            y=148,
            width_chars=26,
        ),
        _arrow(280, 205, 330, 205),
        _arrow(600, 205, 650, 205),
        _rect(40, 330, 870, 105, "muted"),
        _text_block(
            "Repo policies now explicit in P1_v2 framing: same-device / harmonized / mixed-device semantics, site-opening and mock freeze boundaries, and multimodal research-only gate. Correct output under degraded provenance is low-confidence, restricted canonicality, or abstention; never silent upgrade.",
            x=58,
            y=364,
            width_chars=108,
        ),
    ]
    return _svg_frame(width=960, height=470, title="P1 v2 Figure 2", body="\n  ".join(body))


def _regimes_svg() -> str:
    body = [
        '<text class="title" x="40" y="46">P1 v2 Figure 3. Regimes A/B/C/D and Inferential Boundary</text>',
        '<text class="subtitle" x="40" y="74">The ladder is a ceiling on interpretation, not a validation ladder or causal hierarchy.</text>',
        _rect(40, 120, 190, 190, "box"),
        _text_block("Regime A\nSER only\n\nNo direct structural anchor\nNo individual q_eff / mu_0 / xi claim", x=58, y=150, width_chars=20),
        _rect(255, 120, 190, 190, "box"),
        _text_block("Regime B\nSER + K\n\nBetter refractive decomposition\nStill not AL-equivalent", x=273, y=150, width_chars=20),
        _rect(470, 120, 190, 190, "accent"),
        _text_block("Regime C\nSER + AL\n\nStructural state contracts\nq_eff and net drive may be supported", x=488, y=150, width_chars=21),
        _rect(685, 120, 220, 190, "accent"),
        _text_block("Regime D\nSER + AL + treatment history\n\nxi only with informative exposure variation and closed provenance", x=703, y=150, width_chars=24),
        _arrow(230, 214, 255, 214),
        _arrow(445, 214, 470, 214),
        _arrow(660, 214, 685, 214),
        _rect(40, 350, 870, 95, "warn"),
        _text_block(
            "Across all regimes: set-valued inference and abstention remain valid outputs. Counterfactual outputs are model-conditioned and non-causal. A higher regime does not imply clinical readiness, therapeutic superiority, or universal transportability.",
            x=58,
            y=384,
            width_chars=108,
        ),
    ]
    return _svg_frame(width=960, height=485, title="P1 v2 Figure 3", body="\n  ".join(body))


def _artifact_surface_svg(
    release_posture: dict[str, object],
    cou: dict[str, object],
    multimodal_gate: dict[str, object],
) -> str:
    scope = str(release_posture["release_scope"])
    pilot_status = str(cou["contexts"]["COU_PILOT_DATA_INGESTION"]["status"])
    multimodal_status = str(multimodal_gate["status"])
    body = [
        '<text class="title" x="40" y="46">P1 v2 Figure 4. Companion Artifact Surface and Boundary Stack</text>',
        '<text class="subtitle" x="40" y="74">Paper 1 v2 companion surfaces now point to governed repo artifacts rather than scattered prose.</text>',
        _rect(40, 120, 270, 220, "accent"),
        _text_block(
            f"Core theory surfaces\n\nP1 claim crosswalk\nP1 proof appendix\nP1 artifact pack\n\nRelease scope: {scope}",
            x=58,
            y=152,
            width_chars=26,
        ),
        _rect(345, 120, 260, 220, "box"),
        _text_block(
            "Policy stack\n\nCredibility evidence pack\nSite/device qualification\nCanonical pilot freeze policy\nCounterfactual output policy",
            x=363,
            y=152,
            width_chars=24,
        ),
        _rect(640, 120, 270, 220, "warn"),
        _text_block(
            f"Research-only boundaries\n\nCOU pilot ingestion: {pilot_status}\nCOU clinical decision support: blocked\nMultimodal translator gate: {multimodal_status}\nNo DOI / no clinical readiness uplift",
            x=658,
            y=152,
            width_chars=25,
        ),
        _arrow(310, 230, 345, 230),
        _arrow(605, 230, 640, 230),
        _rect(40, 375, 870, 75, "muted"),
        _text_block(
            "This optional figure is companion-aware rather than result-like: it shows how claims, no-claims, pilot semantics, and multimodal governance are now anchored to explicit repo artifacts and machine-readable contracts.",
            x=58,
            y=405,
            width_chars=108,
        ),
    ]
    return _svg_frame(width=960, height=480, title="P1 v2 Figure 4", body="\n  ".join(body))


def _truth_table(crosswalk: dict[str, object]) -> str:
    items = crosswalk["items"]
    rows = [
        "| truth_status | claim_ids | controlled reading |",
        "|---|---|---|",
    ]
    order = (
        "established_evidence",
        "working_hypothesis",
        "design_choice",
        "enforced_no_claim",
    )
    reading = {
        "established_evidence": "Can remain in main text as supported backbone claims.",
        "working_hypothesis": "Keep as explicitly falsifiable and not clinically validated.",
        "design_choice": "Describe as frozen modeling decision with runtime enforcement, not external biological truth.",
        "enforced_no_claim": "Keep as hard editorial boundary tied to posture, contracts, and tests.",
    }
    for truth_status in order:
        claim_ids = [
            str(item["claim_id"])
            for item in items
            if item["truth_status"] == truth_status
        ]
        rows.append(f"| `{truth_status}` | {', '.join(f'`{value}`' for value in claim_ids)} | {reading[truth_status]} |")
    return "\n".join(rows)


def _limitations_table(release_posture: dict[str, object]) -> str:
    blockers = release_posture["blockers"]
    rows = [
        "| limitation_or_falsifier | current repo reading | anchored surface |",
        "|---|---|---|",
        "| structural monotonicity violations required to fit canonical AL-enabled data | counts against the present structural rollout constraint | `spec/MATH_MODEL_v2.md`; `docs/research/P1_PROOF_APPENDIX_v1.md` |",
        "| no contraction of structural state when moving from refractive-only to AL-enabled canonical data | weakens the practical value of the regime ladder | `preprints/arxiv_p1/P1_ARXIV_MAIN.md`; `tests/test_constrained_fit.py` |",
        "| unresolved device / protocol / washout provenance | correct output is degraded or blocked interpretation, not silent harmonization | `docs/clinical/SITE_DEVICE_QUALIFICATION_v1.md`; `docs/clinical/CANONICAL_PILOT_FREEZE_POLICY_v1.md` |",
        "| pilot or multimodal surfaces read as validation | prohibited; these remain research-only bounded surfaces | `docs/implementation/CREDIBILITY_EVIDENCE_PACK_v1.md`; `docs/research/MULTIMODAL_RAW_TRANSLATORS_v1.md` |",
        f"| legacy/public-language residual `{escape(str(blockers['B02']['status']))}` | open editorial/governance residue, not a science result | `data/contracts/release_posture_status_v1.json` |",
        f"| Paper 2 compat residue `{escape(str(blockers['B06']['status']))}` | governed non-release residue, not support for P1 claims | `data/contracts/release_posture_status_v1.json` |",
    ]
    return "\n".join(rows)


def _nonclaim_table(contexts: dict[str, object], multimodal_gate: dict[str, object]) -> str:
    cou = contexts["contexts"]
    rows = [
        "| non_claim_or_boundary | current governed status | enforcing surfaces |",
        "|---|---|---|",
        f"| clinical readiness / decision support | `COU_CLINICAL_DECISION_SUPPORT = {cou['COU_CLINICAL_DECISION_SUPPORT']['status']}` | `data/contracts/context_of_use_registry_v1.json`; `docs/implementation/CREDIBILITY_EVIDENCE_PACK_v1.md` |",
        f"| pilot ingestion is not fully closed | `COU_PILOT_DATA_INGESTION = {cou['COU_PILOT_DATA_INGESTION']['status']}` | `docs/clinical/PILOT_SITE_STARTER_PACKET_v1.md`; `docs/clinical/CANONICAL_PILOT_FREEZE_POLICY_v1.md` |",
        "| causal counterfactual ranking | blocked by report/output policy and context-of-use posture | `docs/implementation/COUNTERFACTUAL_OUTPUT_POLICY_v1.md`; `src/myopia_twin/reporting/output_contract.py` |",
        "| therapeutic superiority | no clinically settled superiority surface exists | `docs/research/P1_CLAIM_ARTIFACT_TEST_CROSSWALK_v1.md`; `src/myopia_twin/reporting/output_contract.py` |",
        f"| multimodal translator validation | gate is `{multimodal_gate['status']}` and remains research-only | `data/contracts/multimodal_translator_gate_status_v2.json`; `docs/research/MULTIMODAL_TRANSLATOR_EVALUATION_PROTOCOL_v1.md` |",
        "| universal transportability | unresolved by design and still outside P1 support | `docs/research/P1_CLAIM_ARTIFACT_TEST_CROSSWALK_v1.md`; `src/myopia_twin/onset/report.py` |",
    ]
    return "\n".join(rows)


def build_assets(output_dir: Path) -> dict[str, object]:
    release_posture = _load_json(REPO_ROOT / "data" / "contracts" / "release_posture_status_v1.json")
    contexts = _load_json(REPO_ROOT / "data" / "contracts" / "context_of_use_registry_v1.json")
    crosswalk = _load_json(REPO_ROOT / "data" / "contracts" / "p1_claim_crosswalk_v1.json")
    multimodal_gate = _load_json(REPO_ROOT / "data" / "contracts" / "multimodal_translator_gate_status_v2.json")

    output_dir.mkdir(parents=True, exist_ok=True)

    figure_defs = [
        {
            "asset_id": "P1_v2_Fig01_Backbone_Model",
            "kind": "figure",
            "filename": "P1_v2_Fig01_Backbone_Model.svg",
            "caption_doc_id": "Fig 1",
            "sources": [
                "spec/MATH_MODEL_v2.md",
                "docs/research/P1_CLAIM_ARTIFACT_TEST_CROSSWALK_v1.md",
            ],
            "content": _backbone_svg(),
        },
        {
            "asset_id": "P1_v2_Fig02_Observation_Provenance_Control",
            "kind": "figure",
            "filename": "P1_v2_Fig02_Observation_Provenance_Control.svg",
            "caption_doc_id": "Fig 2",
            "sources": [
                "docs/clinical/SITE_DEVICE_QUALIFICATION_v1.md",
                "docs/clinical/CANONICAL_PILOT_FREEZE_POLICY_v1.md",
                "docs/research/MULTIMODAL_RAW_TRANSLATORS_v1.md",
            ],
            "content": _observation_svg(),
        },
        {
            "asset_id": "P1_v2_Fig03_Regimes_And_Inferential_Boundary",
            "kind": "figure",
            "filename": "P1_v2_Fig03_Regimes_And_Inferential_Boundary.svg",
            "caption_doc_id": "Fig 3",
            "sources": [
                "spec/INFERENCE_SPEC_v2.md",
                "docs/research/P1_PROOF_APPENDIX_v1.md",
            ],
            "content": _regimes_svg(),
        },
        {
            "asset_id": "P1_v2_Fig04_Companion_Artifact_Surface",
            "kind": "figure",
            "filename": "P1_v2_Fig04_Companion_Artifact_Surface.svg",
            "caption_doc_id": "Fig 4",
            "sources": [
                "docs/research/P1_ARTIFACT_PACK_v1.md",
                "docs/implementation/CREDIBILITY_EVIDENCE_PACK_v1.md",
                "data/contracts/multimodal_translator_gate_status_v2.json",
            ],
            "content": _artifact_surface_svg(release_posture, contexts, multimodal_gate),
        },
        {
            "asset_id": "P1_v2_Table01_Truth_Hierarchy_Claims_Boundary",
            "kind": "table",
            "filename": "P1_v2_Table01_Truth_Hierarchy_Claims_Boundary.md",
            "caption_doc_id": "Table 1",
            "sources": [
                "data/contracts/p1_claim_crosswalk_v1.json",
                "docs/research/P1_CLAIM_ARTIFACT_TEST_CROSSWALK_v1.md",
            ],
            "content": _truth_table(crosswalk),
        },
        {
            "asset_id": "P1_v2_Table02_Limitations_And_Falsifiers",
            "kind": "table",
            "filename": "P1_v2_Table02_Limitations_And_Falsifiers.md",
            "caption_doc_id": "Table 2",
            "sources": [
                "docs/research/P1_PROOF_APPENDIX_v1.md",
                "data/contracts/release_posture_status_v1.json",
            ],
            "content": _limitations_table(release_posture),
        },
        {
            "asset_id": "P1_v2_Table03_Artifact_Aware_NonClaims_Enforcement",
            "kind": "table",
            "filename": "P1_v2_Table03_Artifact_Aware_NonClaims_Enforcement.md",
            "caption_doc_id": "Table 3",
            "sources": [
                "data/contracts/context_of_use_registry_v1.json",
                "data/contracts/multimodal_translator_gate_status_v2.json",
                "docs/implementation/CREDIBILITY_EVIDENCE_PACK_v1.md",
            ],
            "content": _nonclaim_table(contexts, multimodal_gate),
        },
    ]

    for item in figure_defs:
        _write_text(output_dir / item["filename"], str(item["content"]))

    inventory = {
        "contract_version": "p1-v2-figure-inventory-v1",
        "generated_by": "scripts/generate_p1_figures.py",
        "output_dir": str(output_dir.relative_to(REPO_ROOT)),
        "paper_source": "preprints/arxiv_p1/P1_ARXIV_MAIN.md",
        "assets": [
            {
                "asset_id": item["asset_id"],
                "kind": item["kind"],
                "filename": item["filename"],
                "caption_doc_id": item["caption_doc_id"],
                "sources": item["sources"],
            }
            for item in figure_defs
        ],
        "pending_items": [
            {
                "asset_id": "P1_v2_Fig00_Clinical_Problem_And_Scope",
                "why_pending": "existing conceptual Fig 1 remains usable, but this prompt prioritized governed backbone/provenance/regime/artifact surfaces",
            },
            {
                "asset_id": "P1_v2_Table04_Frozen_Operating_Point_Summary",
                "why_pending": "the current prompt prioritized claim/no-claim and artifact-aware tables over duplicating population-layer specification in manuscript table form",
            },
        ],
    }
    _write_text(output_dir / "P1_v2_inventory.json", json.dumps(inventory, indent=2))
    return inventory


def main() -> int:
    inventory = build_assets(DEFAULT_OUTPUT_DIR)
    print(json.dumps(inventory, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
