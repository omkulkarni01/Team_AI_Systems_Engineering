# Research Notes: Toolchain Limitations and the Semantic Gap

## Legacy Tool Constraints (e.g., IBM DOORS Classic)
- **Attribute-Based Linking**: Links are often just attributes in a database without semantic meaning (e.g., "Requirement A is linked to Requirement B," but not *why* or *how*).
- **Static Impact Analysis**: Analyzing the impact of a change requires manual traversal of links, which is unfeasible for complex systems with thousands of interdependencies.
- **Inflexible Schema**: Modifying the data model to capture new types of interdependencies (e.g., thermal-electrical coupling) is difficult and can break existing integrations.
- **Lack of Visualization**: Legacy tools typically present requirements in a spreadsheet-like view, making it impossible to "see" the web of interdependencies.

## The Semantic Gap in Requirements Engineering
- **Natural Language Ambiguity**: Requirements written in English are subject to interpretation. Legacy SE lacks a "formal language" (like SysML) to define requirements precisely.
- **Implicit Dependencies**: Many dependencies are known to senior engineers but are never documented in the tool. When these engineers retire, the "institutional knowledge" is lost.
- **Refinement Disconnect**: The transition from high-level stakeholder needs to low-level technical requirements often happens in different tools, breaking the digital thread.

## PLM and RM Integration Challenges
- **Synchronization Lag**: Changes in the PLM system (CAD models) are not reflected in real-time in the RM system (Requirements). This led to the Airbus A380 wiring mismatch.
- **Data Granularity**: PLM systems track "parts," while RM systems track "text." Mapping a requirement to a specific geometric feature in a CAD model is historically a manual and error-prone process.
- **Supplier Silos**: Suppliers often use different versions of tools, leading to "data translation" errors (e.g., CATIA V4 vs. V5).

## High-Stake Impact
- **Rework Costs**: Discovering an interdependency failure during assembly (like the A380) is orders of magnitude more expensive than finding it during design.
- **Certification Risk**: If traceability is broken, the entire system may need to be re-verified, leading to massive schedule delays.
- **Safety**: Undocumented interdependencies (like the A400M calibration data) can lead to catastrophic system failures.
