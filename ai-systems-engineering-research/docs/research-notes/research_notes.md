# Research Notes: Legacy Systems Engineering Shortcomings

## Foundational Issues in Legacy SE
- **Document-Centric vs. Model-Centric**: Legacy approaches rely heavily on static documents (PDFs, Word, Excel) which are difficult to keep synchronized.
- **Manual Traceability**: Establishing links between requirements, design, and testing is often a manual process prone to human error.
- **Siloed Engineering**: Different disciplines (mechanical, electrical, software) use different tools that don't communicate well, leading to "integration hell."

## Requirement Selection & Refinement Shortcomings
- **Lack of Semantic Clarity**: Requirements are often written in natural language, leading to ambiguity and misinterpretation during refinement.
- **Inadequate Prioritization**: Legacy systems often lack structured methods for requirement prioritization, leading to scope creep or mission-critical failures.
- **Static Refinement**: The refinement process is often a "one-and-done" activity rather than a continuous loop, making it hard to adapt to changes.

## Interdependency & Traceability Issues
- **Hidden Dependencies**: Legacy tools often fail to capture complex, non-linear interdependencies between subsystems.
- **Fragile Traceability**: Changes in one requirement can have cascading effects that are not automatically flagged, leading to "orphaned" requirements or design flaws.
- **Version Mismatches**: As seen in the Airbus A380 case, different versions of design tools (CATIA V4 vs. V5) can lead to catastrophic integration failures.

## Airbus A380 Case Study: Wiring Harness Failure
- **The Problem**: 530 km of wiring and 100,000+ wires did not fit into the fuselage during assembly.
- **Root Cause**: Incompatibility between CATIA V4 (used in German/Spanish plants) and CATIA V5 (used in French/British plants).
- **Impact**: €6 billion loss, years of delay, and massive rework.
- **SE Failure**: Lack of a "Single Source of Truth" and failure in configuration management and digital mock-up (DMU) synchronization.
- **Traceability Link**: The inability to trace physical cable harness requirements to the digital mock-up across different software versions.

## Legacy Tool Limitations (e.g., IBM DOORS)
- **Scale Issues**: Performance degrades significantly as the number of requirements and links grows.
- **Collaboration Barriers**: Difficult for multiple teams to work concurrently without locking files or causing conflicts.
- **Integration Gaps**: Poor integration with modern CAD/PLM tools, leading to data silos.
