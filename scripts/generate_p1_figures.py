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


def _wrap_lines(text: str, width: int) -> list[str]:
    lines: list[str] = []
    for paragraph in text.split("\n"):
        if not paragraph:
            lines.append("")
            continue
        lines.extend(wrap(paragraph, width=width))
    return lines


def _text_block(
    text: str,
    *,
    x: int,
    y: int,
    width_chars: int,
    line_height: int = 17,
    css_class: str = "body",
) -> str:
    lines = _wrap_lines(text, width_chars)
    tspans: list[str] = []
    for index, line in enumerate(lines):
        dy = "0" if index == 0 else str(line_height)
        tspans.append(f'<tspan x="{x}" dy="{dy}">{escape(line)}</tspan>')
    return f'<text class="{css_class}" x="{x}" y="{y}">{"".join(tspans)}</text>'


def _rect(x: int, y: int, width: int, height: int, css_class: str) -> str:
    return f'<rect class="{css_class}" x="{x}" y="{y}" width="{width}" height="{height}" rx="16" ry="16" />'


def _arrow(x1: int, y1: int, x2: int, y2: int) -> str:
    return f'<line class="arrow" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" marker-end="url(#arrowhead)" />'


def _panel(x: int, y: int, width: int, height: int, *, tag: str, title: str, body: str, css_class: str) -> str:
    parts = [
        _rect(x, y, width, height, css_class),
        _rect(x + 18, y + 18, 34, 28, "tag"),
        f'<text class="tag-text" x="{x + 35}" y="{y + 38}" text-anchor="middle">{escape(tag)}</text>',
        f'<text class="panel-title" x="{x + 66}" y="{y + 39}">{escape(title)}</text>',
        _text_block(body, x=x + 24, y=y + 72, width_chars=max(18, int(width / 11))),
    ]
    return "\n  ".join(parts)


def _svg_frame(*, width: int, height: int, title: str, subtitle: str, body: list[str]) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">
  <title id="title">{escape(title)}</title>
  <desc id="desc">Publication-ready conceptual figure for Paper 1 v2.</desc>
  <defs>
    <marker id="arrowhead" markerWidth="10" markerHeight="8" refX="9" refY="4" orient="auto">
      <polygon points="0 0, 10 4, 0 8" fill="#24405c"/>
    </marker>
  </defs>
  <style>
    .bg {{ fill: #f7f3eb; }}
    .panel {{ fill: #fffdf8; stroke: #24405c; stroke-width: 2.2; }}
    .panel-accent {{ fill: #eef4ea; stroke: #46613d; stroke-width: 2.2; }}
    .panel-boundary {{ fill: #fff3e6; stroke: #9a5c17; stroke-width: 2.2; }}
    .footer {{ fill: #e8eef3; stroke: #61758a; stroke-width: 2.0; }}
    .tag {{ fill: #24405c; stroke: #24405c; stroke-width: 1.4; }}
    .title {{ font: 700 25px 'Georgia', 'Times New Roman', serif; fill: #16202a; }}
    .subtitle {{ font: 600 15px 'Georgia', 'Times New Roman', serif; fill: #44515d; }}
    .panel-title {{ font: 700 15px 'DejaVu Sans', 'Liberation Sans', sans-serif; fill: #16202a; }}
    .body {{ font: 500 13px 'DejaVu Sans', 'Liberation Sans', sans-serif; fill: #1f2a33; }}
    .tag-text {{ font: 700 14px 'DejaVu Sans', 'Liberation Sans', sans-serif; fill: #fdfcf8; }}
    .arrow {{ stroke: #24405c; stroke-width: 2.3; }}
  </style>
  <rect class="bg" x="0" y="0" width="{width}" height="{height}" />
  <text class="title" x="40" y="48">{escape(title)}</text>
  <text class="subtitle" x="40" y="76">{escape(subtitle)}</text>
  {' '.join(body)}
</svg>
"""


def _figure01() -> str:
    body = [
        _panel(
            40,
            118,
            250,
            198,
            tag="A",
            title="Latent state",
            body=(
                "x_t = [L_t, C_t, N_t]^T\n"
                "L_t axial length [mm]\n"
                "C_t fast inhibitory term [mm/month]\n"
                "N_t non-axial refractive component [D]"
            ),
            css_class="panel-accent",
        ),
        _panel(
            336,
            118,
            272,
            198,
            tag="B",
            title="Deterministic monthly update",
            body=(
                "L_{t+1} = L_t + (g_em + mu_t - C_t)\n"
                "C_{t+1} = rho_C C_t + (1-rho_C)(q_eff(L_t-L_em) + xi beta_C^T u_t)\n"
                "N_{t+1} = rho_N N_t + (1-rho_N)n_ref + kappa_N beta_N^T u_t"
            ),
            css_class="panel",
        ),
        _panel(
            654,
            118,
            266,
            198,
            tag="C",
            title="Interpretive boundary",
            body=(
                "AL remains the primary structural endpoint.\n"
                "SER/SE remains the required secondary output.\n"
                "No extra latent states or free process noise are introduced.\n"
                "The ortho-k optical/corneal channel remains distinct from structure."
            ),
            css_class="panel-boundary",
        ),
        _rect(40, 346, 880, 76, "footer"),
        _text_block(
            "Hard guard: g_em(a_t) + mu_t - C_t >= 0. This figure is a conceptual model-definition surface; it is not a validation plot or treatment comparison.",
            x=60,
            y=376,
            width_chars=110,
        ),
    ]
    body.insert(2, _arrow(290, 217, 336, 217))
    body.insert(4, _arrow(608, 217, 654, 217))
    return _svg_frame(
        width=960,
        height=450,
        title="Figure 1. Canonical deterministic backbone",
        subtitle="A compact reading of the three-state monthly core and its interpretive boundary.",
        body=body,
    )


def _figure02() -> str:
    body = [
        _panel(
            40,
            118,
            250,
            186,
            tag="A",
            title="Latent state",
            body=(
                "Structure and refractive offset remain internal to x_t.\n"
                "State is not identical to visit-level observation."
            ),
            css_class="panel-accent",
        ),
        _panel(
            336,
            118,
            272,
            186,
            tag="B",
            title="Observations with provenance",
            body=(
                "Axial length anchor\n"
                "SER with cycloplegia when available\n"
                "Device lineage and measurement order\n"
                "Washout or contamination gating"
            ),
            css_class="panel",
        ),
        _panel(
            654,
            118,
            266,
            186,
            tag="C",
            title="Controls and ortho-k branch",
            body=(
                "Effective exposure u_t drives interpretation.\n"
                "Counterfactual outputs remain model-conditioned.\n"
                "The beta_N branch keeps direct optical/corneal effects separate.\n"
                "Refractive change is not automatically structural slowing."
            ),
            css_class="panel-boundary",
        ),
        _rect(40, 332, 880, 92, "footer"),
        _text_block(
            "When provenance is degraded, the correct reading is low-confidence output, restricted canonicality, or abstention; never silent harmonization or silent upgrade.",
            x=60,
            y=364,
            width_chars=109,
        ),
    ]
    body.insert(2, _arrow(290, 211, 336, 211))
    body.insert(4, _arrow(608, 211, 654, 211))
    return _svg_frame(
        width=960,
        height=448,
        title="Figure 2. Observation, provenance, and control semantics",
        subtitle="Visit-level measurements, provenance, and treatment exposure remain separate from the latent state.",
        body=body,
    )


def _figure03() -> str:
    body = [
        _panel(
            40,
            118,
            190,
            200,
            tag="A",
            title="Regime A",
            body="SER only.\nNo direct structural anchor.\nNo individual q_eff, mu_0, or xi claim.",
            css_class="panel",
        ),
        _panel(
            255,
            118,
            190,
            200,
            tag="B",
            title="Regime B",
            body="SER plus K.\nBetter refractive decomposition.\nStill not axial-length equivalent.",
            css_class="panel",
        ),
        _panel(
            470,
            118,
            190,
            200,
            tag="C",
            title="Regime C",
            body="SER plus AL.\nStructural state contracts tighten.\nq_eff and net drive may become supportable.",
            css_class="panel-accent",
        ),
        _panel(
            685,
            118,
            220,
            200,
            tag="D",
            title="Regime D",
            body="SER, AL, and treatment history.\nxi only with informative exposure variation and closed provenance.",
            css_class="panel-accent",
        ),
        _rect(40, 348, 880, 92, "footer"),
        _text_block(
            "Across all regimes, set-valued inference and abstention remain valid outputs. Regime labels define inferential ceilings; they are not validation tiers, therapeutic hierarchies, or causal ladders.",
            x=60,
            y=380,
            width_chars=109,
        ),
    ]
    body.insert(1, _arrow(230, 218, 255, 218))
    body.insert(3, _arrow(445, 218, 470, 218))
    body.insert(5, _arrow(660, 218, 685, 218))
    return _svg_frame(
        width=960,
        height=462,
        title="Figure 3. Regimes and inferential boundary",
        subtitle="Regimes A-D summarize what the current observation surface can and cannot support.",
        body=body,
    )


def _figure04() -> str:
    body = [
        _panel(
            40,
            118,
            270,
            206,
            tag="A",
            title="Theory and proof surfaces",
            body=(
                "Claims ledger and proof appendix surfaces keep the manuscript's truth hierarchy visible.\n"
                "These companion materials support auditability, not scientific inflation."
            ),
            css_class="panel-accent",
        ),
        _panel(
            346,
            118,
            258,
            206,
            tag="B",
            title="Governance and metadata",
            body=(
                "Software metadata, credibility materials, device qualification, pilot policy, and output policy define the governed companion surface."
            ),
            css_class="panel",
        ),
        _panel(
            640,
            118,
            280,
            206,
            tag="C",
            title="Availability boundary",
            body=(
                "Research-only scope.\n"
                "Clinical decision support blocked.\n"
                "Pilot ingestion partial.\n"
                "Multimodal gate remains research-only.\n"
                "No DOI-backed public archive or final public release."
            ),
            css_class="panel-boundary",
        ),
        _rect(40, 354, 880, 76, "footer"),
        _text_block(
            "Companion materials improve auditability and reproducibility posture. They do not imply validated software, archive completion, public-release closure, or clinical readiness.",
            x=60,
            y=384,
            width_chars=109,
        ),
    ]
    body.insert(2, _arrow(310, 221, 346, 221))
    body.insert(4, _arrow(604, 221, 640, 221))
    return _svg_frame(
        width=960,
        height=456,
        title="Figure 4. Companion and availability boundary",
        subtitle="The companion surface clarifies auditability, governance, and availability limits without becoming a results figure.",
        body=body,
    )


def _truth_table() -> str:
    rows = [
        "| truth tier | what stays in scope | interpretation to avoid |",
        "|---|---|---|",
        "| Evidence established | Axial length remains the primary structural endpoint; SER/SE remains the required secondary output; the ortho-k optical/corneal channel remains distinct from structure. | Refractive change alone demonstrates structural slowing or therapeutic success. |",
        "| Working hypothesis | A low-dimensional deterministic formulation may remain useful under sparse longitudinal follow-up if falsifiers stay visible. | The present paper already validates the formulation across real cohorts. |",
        "| Design choice | The current release freezes the three-state backbone, provenance-aware observation, set-valued inference, abstention, and multimodal restriction. | These choices are universal biological truths or externally validated requirements. |",
        "| Outside the present claim surface | Clinical decision support, causal ranking, therapeutic superiority, universal transportability, and public-archive-complete release remain outside the paper. | The work is a validated twin, a deployable product, or a final public release. |",
    ]
    return "\n".join(rows)


def _limitations_table() -> str:
    rows = [
        "| surface | limitation or falsifier | manuscript-facing reading |",
        "|---|---|---|",
        "| Structural rollout | Monotonicity violations are required to fit canonical AL-anchored data. | That counts against the adequacy of the present formulation. |",
        "| Regime ladder | Moving from refractive-only histories to AL-anchored histories fails to tighten the feasible interpretation set. | That weakens the practical value of the regime distinction. |",
        "| Observation provenance | Device, protocol, cycloplegia, or washout provenance is unresolved. | The correct output is degraded interpretation or abstention, not silent harmonization. |",
        "| Auxiliary and pilot surfaces | Pilot or multimodal materials are read as validation evidence. | That reading is prohibited; these surfaces remain bounded and research-only. |",
        "| Availability posture | Archive and public-release facts remain unresolved. | This is an availability blocker, not evidence for or against the scientific claims. |",
    ]
    return "\n".join(rows)


def _availability_table() -> str:
    rows = [
        "| surface | current posture | manuscript-facing reading |",
        "|---|---|---|",
        "| Software metadata | present and synchronized | Citable companion metadata, not a public archive record. |",
        "| Archive readiness | incomplete | No DOI, no frozen canonical public repository URL, and no frozen reuse license are being claimed. |",
        "| Public software release | blocked | Companion materials do not imply a final public software release. |",
        "| Clinical use boundary | blocked | No care-facing recommendation or deployment claim is authorized. |",
        "| Pilot ingestion | partial | Bounded governance exists, but real local execution still lies outside the closed surface. |",
        "| Multimodal translators | research-only | Auxiliary hint surfaces only; no validated translator claim and no care-facing use. |",
    ]
    return "\n".join(rows)


def _clear_previous_outputs(output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    for path in output_dir.glob("P1_v2_*"):
        if path.is_file():
            path.unlink()


def build_assets(output_dir: Path) -> dict[str, object]:
    _clear_previous_outputs(output_dir)

    asset_defs = [
        {
            "asset_id": "P1_v2_Fig01_Backbone_Model",
            "kind": "figure",
            "surface_role": "journal_upload_figure_asset",
            "filename": "P1_v2_Fig01_Backbone_Model.svg",
            "caption_doc_id": "Fig 1",
            "sources": [
                "papers/paper1/p1_v2/sections/03_canonical_state_space.tex",
                "docs/research/P1_CAPTIONS_v2.md",
            ],
            "content": _figure01(),
        },
        {
            "asset_id": "P1_v2_Fig02_Observation_Provenance_Control",
            "kind": "figure",
            "surface_role": "journal_upload_figure_asset",
            "filename": "P1_v2_Fig02_Observation_Provenance_Control.svg",
            "caption_doc_id": "Fig 2",
            "sources": [
                "papers/paper1/p1_v2/sections/04_observation_treatment_semantics.tex",
                "docs/research/P1_CAPTIONS_v2.md",
            ],
            "content": _figure02(),
        },
        {
            "asset_id": "P1_v2_Fig03_Regimes_And_Inferential_Boundary",
            "kind": "figure",
            "surface_role": "journal_upload_figure_asset",
            "filename": "P1_v2_Fig03_Regimes_And_Inferential_Boundary.svg",
            "caption_doc_id": "Fig 3",
            "sources": [
                "papers/paper1/p1_v2/sections/05_inferential_boundary.tex",
                "docs/research/P1_CAPTIONS_v2.md",
            ],
            "content": _figure03(),
        },
        {
            "asset_id": "P1_v2_Fig04_Companion_And_Availability_Boundary",
            "kind": "figure",
            "surface_role": "journal_upload_figure_asset",
            "filename": "P1_v2_Fig04_Companion_And_Availability_Boundary.svg",
            "caption_doc_id": "Fig 4",
            "sources": [
                "papers/paper1/p1_v2/sections/09_software_companion.tex",
                "docs/research/P1_CAPTIONS_v2.md",
            ],
            "content": _figure04(),
        },
        {
            "asset_id": "P1_v2_Table01_Truth_Hierarchy_Claims_Boundary",
            "kind": "table",
            "surface_role": "manuscript_embedded_table_source",
            "filename": "P1_v2_Table01_Truth_Hierarchy_Claims_Boundary.md",
            "caption_doc_id": "Table 1",
            "sources": [
                "papers/paper1/p1_v2/sections/08_discussion.tex",
                "docs/research/P1_CAPTIONS_v2.md",
            ],
            "content": _truth_table(),
        },
        {
            "asset_id": "P1_v2_Table02_Limitations_And_Falsifiers",
            "kind": "table",
            "surface_role": "manuscript_embedded_table_source",
            "filename": "P1_v2_Table02_Limitations_And_Falsifiers.md",
            "caption_doc_id": "Table 2",
            "sources": [
                "papers/paper1/p1_v2/sections/08_discussion.tex",
                "docs/research/P1_CAPTIONS_v2.md",
            ],
            "content": _limitations_table(),
        },
        {
            "asset_id": "P1_v2_Table03_Availability_And_Companion_Boundary",
            "kind": "table",
            "surface_role": "manuscript_embedded_table_source",
            "filename": "P1_v2_Table03_Availability_And_Companion_Boundary.md",
            "caption_doc_id": "Table 3",
            "sources": [
                "papers/paper1/p1_v2/sections/09_software_companion.tex",
                "docs/research/P1_CAPTIONS_v2.md",
            ],
            "content": _availability_table(),
        },
    ]

    for item in asset_defs:
        _write_text(output_dir / item["filename"], str(item["content"]))

    inventory = {
        "contract_version": "p1-v2-figure-inventory-v1",
        "generated_by": "scripts/generate_p1_figures.py",
        "output_dir": str(output_dir.relative_to(REPO_ROOT)),
        "paper_source": "papers/paper1/p1_v2/P1_v2_main.tex",
        "assets": [
            {
                "asset_id": item["asset_id"],
                "kind": item["kind"],
                "surface_role": item["surface_role"],
                "filename": item["filename"],
                "caption_doc_id": item["caption_doc_id"],
                "sources": item["sources"],
            }
            for item in asset_defs
        ],
        "repo_only_items": [
            {
                "asset_id": "P1_v2_Fig00_Clinical_Problem_And_Scope",
                "status": "not_selected_for_point6_visual_freeze",
            },
            {
                "asset_id": "P1_v2_Table04_Frozen_Operating_Point_Summary",
                "status": "not_selected_for_point6_visual_freeze",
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
