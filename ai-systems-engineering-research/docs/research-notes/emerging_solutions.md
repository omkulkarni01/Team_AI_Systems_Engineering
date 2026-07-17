# Research Notes: MBSE and Emerging Solutions

## Transition to MBSE (Model-Based Systems Engineering)
- **From Documents to Models**: MBSE replaces static requirement documents with a dynamic, interconnected model. This ensures that a change in one place (e.g., a power requirement) automatically updates or flags all dependent components (e.g., battery sizing, thermal load).
- **SysML (Systems Modeling Language)**: Provides a standardized graphical language to capture requirements, behavior, and structure. Unlike natural language, SysML models are semantically rigorous, reducing ambiguity.
- **SysML v2 Improvements**: The upcoming SysML v2 includes a more powerful API and a formal metamodel, making it easier to automate interdependency checking and integrate with other engineering tools.

## Addressing Legacy Shortcomings
- **Requirement Selection**: Models allow for early trade-off analysis and simulation, ensuring that the "right" requirements are selected based on performance data rather than intuition.
- **Requirement Refinement**: MBSE enables "recursive refinement" where high-level requirements are decomposed into lower-level ones within the same model, maintaining perfect traceability.
- **Interdependency Management**: Tools like Cameo Systems Modeler or Capella provide "impact analysis" views that visualize the web of dependencies, preventing the "hidden dependency" issues seen in the A400M crash.
- **Traceability**: Digital threads connect requirements to CAD models (PLM), simulation results (MATLAB), and test cases, providing a "Single Source of Truth."

## Impact on Certification (DO-178C, ARP4754A)
- **DO-331 (Model-Based Development Supplement)**: Provides guidance on using models to satisfy DO-178C objectives. MBSE can automate the generation of traceability matrices required by regulators.
- **Reduced Verification Time**: By catching interdependency errors during the design phase (virtual integration), companies like Airbus can significantly reduce the time spent in physical testing and rework.
- **Evidence Generation**: Models provide a clear, auditable trail of how requirements were derived and verified, simplifying the path to certification with EASA/FAA.

## Airbus Case: The "Digital Design, Manufacturing and Services" (DDMS) Initiative
- Airbus is implementing DDMS to move beyond legacy SE. This initiative aims to create a fully digital end-to-end process, where requirements are linked to manufacturing instructions and in-service data, ensuring traceability throughout the aircraft's lifecycle.
