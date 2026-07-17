# Research Summary — AI for Systems Engineering (TUM × Airbus Challenge)

**Author:** abc · **Period:** April – July 2026 · **Context:** TUM "AI for Systems Engineering: Smarter Workflows, Better Decisions" challenge (Airbus)

## 1. Challenge Context

Complex products in aviation rely on Systems Engineering (SE) to manage requirements, interfaces and risks across the full development cycle. Today these processes are largely manual, tool-fragmented and knowledge-intensive, causing delays, inconsistencies and limited traceability. This project investigated where AI can concretely improve SE workflows in the Airbus mission context, and produced two converging product concepts backed by deep research.

## 2. Work Performed (chronological)

### Phase 1 — Legacy SE shortcomings & Airbus case studies (April)
Deep research into why document-centric SE fails in high-stakes programs, distilled into a 9-page research report (`docs/reports/Legacy_SE_Shortcomings_Research_Report.pdf`) and 10 topic-specific research notes covering:

- **A380 wiring harness failure**: CATIA V4/V5 version mismatch across plants → 530 km of wiring did not fit → ~€6B loss. Root cause: no single source of truth, broken configuration management.
- **A400M crash (2015)**: ECU torque calibration data erased during ground software install; no automated interdependency check between software version and calibration parameters → catastrophic hidden-dependency failure.
- **Certification pressure**: DO-178C / ARP4754A demand bidirectional traceability that manual matrices cannot sustain at scale (the "verification gap").
- **Toolchain fragmentation**: DOORS / CATIA / MATLAB data islands, attribute-only linking, static impact analysis, loss of institutional knowledge (the "semantic gap").
- **A350 MBSE transition & Airbus DDMS** as evidence the industry is moving toward digital threads.

### Phase 2 — The SSDT framework proposal (April)
Synthesized an innovative solution: the **Statistical-Semantic Digital Thread (SSDT)** — a 9-page technical proposal (`docs/reports/Innovative_SSDT_Framework_Proposal.pdf`) plus presentation deck and architecture diagram. Three pillars, each grounded in 2025 literature:

1. **Bayesian Requirement Risk Engine (BRRE)** — requirements as nodes in a Bayesian network; belief propagation quantifies how a change moves failure risk across the whole set; supports "what-if" intervention reasoning (would have exposed the A400M hidden dependency).
2. **Heterogeneous-graph traceability recovery (HGNNLink, 2025 SOTA)** — LLM embeddings + graph neural networks to recover requirement↔design↔code↔test links automatically, closing the certification verification gap (28%+ over IR baselines in literature).
3. **Semantic ontology digital thread (OWL 2)** — tool-agnostic semantic layer over CATIA/DOORS/MATLAB with description-logic conflict detection, eliminating version-mismatch failures.

Plus **market validation**: MBSE tools market ~$3.4B (2024) → $4.1B (2030); primary targets A&D OEMs (Airbus, Boeing), secondary Tier-1/2 suppliers, tertiary medical/automotive/Industry-6.0.

### Phase 3 — Airbus space-mission SE & anomaly response (July)
Second deep-research track (`docs/research-notes/airbus_space_mission_deep_research.md`, ~3,100 lines) on Airbus's system approach in complex space missions:

- **Orion European Service Module** case study: interface/boundary management between ESA/Airbus and NASA/Lockheed sides.
- **Mars Express anomaly response** case study: how Airbus handles deep-space anomalies with hours-long light delay — the driver for onboard/ground AI anomaly detection.
- Identification of the three critical technical niches: **boundary definition ambiguity, interface completeness gaps, change impact opacity**.

### Phase 4 — MBIB-IP product definition & AI model selection (April–July)
Defined the **Model-Based Interface & Boundary Intelligence Platform (MBIB-IP)** — a 6-page technical report (`docs/reports/Technical Research Report_ AI-Supported Interface.pdf`) and product deck (`MBIB_IP_Product_Presentation.pptx`): boundary intelligence engine, interface lifecycle manager, change-impact traceability to ISO 15288.

Then a systematic **AI pattern selection across 30 ASE anomaly-detection techniques** (`docs/reports/Best AI patterns from 30 ASE techniques for anomal.pdf`), concluding a phased strategy: **Phase 1 Isolation Forest + rules** (unsupervised, interpretable, no labeled failures needed), Phase 2 autoencoder reconstruction error, Phase 3 LOF for subsystem clustering.

### Phase 5 — Team & tooling groundwork
- Role-archetype study for the challenge team (Researcher/Visionary/Storyteller/Challenger/Catalyst) with a 15-item quiz and scoring model (`docs/research-notes/team_roles_researcher_profile.md`).
- 2025 SE automation tools landscape survey (`docs/research-notes/sys_eng_automation_tools_2025.html`).

### Phase 6 — Working prototype (this repository)
Translated the research into runnable code (`src/ssdt/`, 13 passing tests): requirement quality gate, TF-IDF traceability recovery with orphan detection, Bayesian risk propagation with do-operator what-if analysis, Isolation Forest interface anomaly detection, and a `DigitalThread` facade for change-impact reports. The demo (`examples/demo.py`) reproduces the A400M-style hidden-dependency scenario and MIL-STD-1553 bus anomaly monitoring on Airbus-flavored sample data.

## 3. Key Findings

1. Legacy SE failures at Airbus scale are traceability and interdependency failures, not design failures — both flagship losses (A380, A400M) trace to broken digital threads.
2. Deterministic traceability is not enough; risk must be **probabilistic** (Bayesian) because dependencies are uncertain and non-linear.
3. Certification (DO-178C/ARP4754A) is the strongest commercial lever: automated, evidenced traceability is what compliance officers will pay for.
4. For space-mission anomaly detection, unsupervised + interpretable methods (Isolation Forest) win because labeled failure data does not exist for rare deep-space anomalies.
5. SSDT (requirements thread) and MBIB-IP (interface/boundary thread) are two views of one product: an AI-governed digital thread.

## 4. Effort Overview

| Workstream | Deliverables |
|---|---|
| Legacy SE research | 9-page report + 10 research-note files + 2 detailed case studies |
| SSDT framework | 9-page technical proposal, synthesis doc, deck, architecture diagram, market research |
| Space-mission deep research | ~3,100-line research document, 2 case studies (Orion ESM, Mars Express) |
| MBIB-IP product | 6-page technical report, product presentation, 30-technique AI pattern evaluation |
| Team & tools | Role model + 15-item quiz, tools landscape survey |
| Prototype | 5 Python modules, 13 unit tests, demo, sample dataset |

Roughly 25 distinct artifacts across research, product definition, and implementation over April–July 2026.

## 5. Next Steps

- Replace TF-IDF with sentence-transformer embeddings; benchmark against HGNNLink on public traceability datasets (e.g., CM-1, EasyClinic).
- Learn Bayesian CPTs from historical change-request data instead of expert priors.
- OSLC/ReqIF adapters for DOORS and Capella to test the ontology layer on real models.
- Phase-2 autoencoder for model-validation anomalies; pilot on simulated Orion ESM interface data.
