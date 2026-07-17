# Research Notes: Certification and Toolchain Challenges

## Certification Standards (DO-178C, ARP4754A)
- **DO-178C (Software)**: Requires rigorous bidirectional traceability between high-level requirements, low-level requirements, source code, and test cases. Legacy systems often struggle to maintain this "traceability matrix" as complexity increases.
- **ARP4754A (Systems)**: Focuses on the development of civil aircraft systems. It emphasizes the "Safety Assessment Process" and requires clear allocation of requirements to subsystems.
- **The "Verification Gap"**: Legacy tools often lack automated verification features, requiring manual checks that are time-consuming and prone to missing subtle interdependencies.

## Interdependency Management Shortcomings
- **Linearity Bias**: Legacy SE often assumes linear dependencies (A depends on B). In high-stakes systems like the Airbus A350 or A380, dependencies are highly non-linear and cross-functional (e.g., thermal effects on electrical wiring).
- **Emergent Properties**: Legacy approaches struggle to predict "emergent behaviors" that arise from the interaction of multiple subsystems, which can lead to safety risks.
- **Impact Analysis**: When a requirement changes, legacy tools often fail to identify all affected downstream artifacts, leading to incomplete updates and potential failures.

## Toolchain Fragmentation
- **Data Islands**: Requirement tools (DOORS), design tools (CATIA), and simulation tools (MATLAB/Simulink) often exist in silos.
- **Manual Data Transfer**: Transferring data between these tools often involves exporting to intermediate formats (Excel, CSV), which breaks live traceability and introduces version control risks.
- **Lack of "Single Source of Truth"**: Without a unified digital thread, different teams may be working from slightly different versions of the "latest" requirements.

## Airbus Specific Challenges (A350/A380)
- **Scale of Traceability**: Managing millions of traceability links across thousands of suppliers.
- **Regulatory Pressure**: EASA/FAA requirements for "proof of compliance" are increasingly difficult to meet with manual or legacy document-based methods.
- **Transition to MBSE**: Airbus is actively moving towards Model-Based Systems Engineering (MBSE) to address these legacy shortcomings, using tools like Capella and Cameo.
