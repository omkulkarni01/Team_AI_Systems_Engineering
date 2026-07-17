# Case Study: Airbus A400M Software Configuration Failure

## Incident Overview
In May 2015, an Airbus A400M military transport aircraft crashed during a test flight in Seville, Spain. The crash was traced back to a critical software configuration error in the Electronic Control Units (ECUs) of three of its four engines.

## Requirements and Traceability Failure
- **Data Erasure**: During a ground software installation, critical engine calibration data (torque calibration parameters) was accidentally erased or overwritten.
- **Undetected Interdependency**: The system failed to recognize that the software update had invalidated the calibration data. There was a lack of "automated interdependency checking" between the software version and the specific data parameters required for flight.
- **Traceability Gap**: The traceability between the "as-built" software configuration and the "as-flying" engine parameters was broken. The pilots received no warning that the engines were operating with default or invalid parameters until they were in the air.
- **Process Failure**: The "Requirement Selection" process for the ground support equipment (GSE) failed to include a fail-safe requirement that would prevent engine start if calibration data was missing.

# Case Study: Airbus A350 XWB and the MBSE Transition

## Context
The A350 XWB was one of the first major Airbus programs to heavily leverage Model-Based Systems Engineering (MBSE) to avoid the integration disasters of the A380.

## Lessons from Legacy Failures
- **Complexity Management**: Airbus recognized that traditional document-based requirements (legacy SE) could not manage the millions of interdependencies in a composite-heavy aircraft.
- **Single Source of Truth**: The program shifted towards a unified digital mock-up and integrated requirements model to ensure that all engineering disciplines (structural, electrical, systems) were aligned.
- **Requirement Refinement**: MBSE allowed for earlier "virtual integration" and refinement of requirements, identifying conflicts months or years before physical assembly.
- **Interdependency Visualization**: Tools like ISAMI (Improved Structural Analysis through Multidisciplinary Integration) were used to manage the complex interdependencies between structural requirements and weight/performance targets.
