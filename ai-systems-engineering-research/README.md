# SSDT — Statistical-Semantic Digital Thread

**AI for Systems Engineering research prototype** · TUM × Airbus challenge *"AI for Systems Engineering: Smarter Workflows, Better Decisions"*

Legacy systems engineering failed Airbus twice at flagship scale: the **A380** wiring harness (CATIA V4/V5 mismatch, ~€6B) and the **A400M** crash (erased ECU calibration data, an undetected hidden dependency). Both were failures of **traceability and interdependency management**, not design. This repo contains the research behind that diagnosis and a working prototype of the proposed fix: an AI-governed digital thread that makes dependencies explicit, probabilistic, and continuously verified.

📄 **Start here:** [RESEARCH_SUMMARY.md](RESEARCH_SUMMARY.md) — full account of the research effort (April–July 2026).

## What the prototype does

| Module | Idea from the research | What it implements |
|---|---|---|
| `ssdt.quality` | The "semantic gap" — ambiguous natural-language requirements | Rule-based quality gate: ambiguity, escape clauses, weak imperatives, unverifiable statements |
| `ssdt.traceability` | HGNNLink automated trace recovery (2025 SOTA) | TF-IDF semantic link recovery + orphan/verification-gap detection |
| `ssdt.risk_engine` | Bayesian Requirement Risk Engine (BRRE) | Noisy-OR belief propagation over the requirement DAG + do-operator "what-if" intervention |
| `ssdt.anomaly` | MBIB-IP Phase-1 pattern (best of 30 ASE techniques) | Isolation Forest interface/boundary anomaly detection with per-feature interpretability |
| `ssdt.digital_thread` | The digital thread itself | Change-impact reports: downstream requirements, linked artifacts, risk deltas |

## Quick start

```bash
pip install -r requirements.txt
python -m pytest            # 13 tests
python examples/demo.py     # end-to-end demo on Airbus-flavored data
```

The demo reproduces an A400M-style scenario: force the battery-mass requirement toward failure and watch risk propagate through power → comms/thermal → navigation, then detect injected anomalies in simulated MIL-STD-1553 bus telemetry.

## Repository layout

```
src/ssdt/            prototype package (quality, traceability, risk, anomaly, thread)
tests/               unit tests (pytest)
examples/demo.py     end-to-end demonstration
data/                sample aerospace requirements & design artifacts
docs/research-notes/ 13 research documents (case studies, certification, market, roles)
docs/reports/        PDF reports & presentation decks (SSDT proposal, MBIB-IP, AI patterns)
docs/diagrams/       SSDT architecture diagram (mermaid + png)
```

## Research artifacts

- **Legacy SE shortcomings report** (9 p.) — A380/A400M case studies, DO-178C/ARP4754A verification gap, toolchain fragmentation
- **SSDT technical proposal** (9 p.) — Bayesian networks + heterogeneous GNN traceability + OWL 2 ontology thread, with 2025 literature references
- **MBIB-IP technical report** (6 p.) — Model-Based Interface & Boundary Intelligence Platform for boundary ambiguity, interface completeness, change-impact opacity
- **AI pattern study** — Isolation Forest / autoencoder / LOF selected from 30 ASE anomaly-detection techniques, phased rollout strategy
- **Space-mission deep research** — Orion European Service Module and Mars Express anomaly-response case studies
- **Market research** — MBSE tools market $3.4B→$4.1B (2030); target segments and value proposition

## Roadmap

Sentence-transformer embeddings → HGNN traceability benchmark (CM-1/EasyClinic) → learned CPTs from change-request history → OSLC/ReqIF adapters (DOORS, Capella) → autoencoder phase-2 anomaly detection.

## License

MIT
