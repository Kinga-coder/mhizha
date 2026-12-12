# DRV-02 — Controlled rectifiers

Baseline v0.11 | Starter teaching draft | Not reviewed or approved

## Learning outcome
Explain Controlled rectifiers; predict, test and justify the result in the stated fixture.

## Core explanation
Controlled rectifiers vary average output with firing angle under stated conduction assumptions.

## Worked investigation / embedded explainer specification
Sweep firing angle in ideal continuous-current bridge; observe average voltage.

Begin with a prediction, expose the relevant input as a control where meaningful, display the measured or calculated output with units, and compare with the prediction. For non-simulation topics use a data or decision exercise instead. Provide a text/table equivalent and a reset. The stated fixture is virtual; it is not an instruction to work on live equipment.

## Standards application
Candidate references: IEC 61800 series; IEC 62477-1.

Identify drive ratings, EMC and safety requirements; distinguish model results from conformity tests. These are discovery references, not confirmed clause citations. Record the applicable edition, jurisdiction, clause, authorised source, requirement, evidence and conclusion before publishing a compliance exercise. If no normative requirement applies to the underlying theory, explain that distinction.

## Independent assessment
Change one input or introduce a relevant fault in the fixture without showing the solution. Require a prediction, method, result with units, explanation and limitations. Proposed rubric: concept 20, method 25, result 25, interpretation 20, evidence/limitations 10. Safety-critical errors require separate review; no automatic certification.

## Completion gates
- [ ] Expand into beginner, engineering and advanced lessons with specific prerequisites and derivations.
- [ ] Verify numerical example and add independent benchmark, answer key and alternative valid solutions.
- [ ] Verify sources, standards editions and applicability; obtain permissions where needed.
- [ ] Implement and test interactive fixture or accessible alternative.
- [ ] Add equipment recognition, practical application and misconception feedback where applicable.
- [ ] Review assessment, accessibility and learner outcomes.
- [ ] Independent engineering/content acceptance for intended use.


## v0.15 expanded teaching draft

### Concept and engineering model
A fully controlled single-phase bridge with continuous DC current has average voltage 2Vm cos(alpha)/pi under ideal commutation.

### Worked reference case
Vm=100 V, firing angle 60 degrees: average 31.83 V.

### Interactive fixture contract
Sweep firing angle 0–90 degrees; plot average and waveform assuming continuous current and ideal supply. Provide reset, keyboard controls, units and accessible text/table output. Compare with reference case before release.

### Equipment and misconceptions
Identify thyristor and firing circuit; firing angle is not duty cycle.

### Standards exercise
Identify drive ratings, EMC and safety requirements; distinguish model results from conformity tests. Candidate references: IEC 61800 series; IEC 62477-1. Identify edition, jurisdiction, authorised requirement and evidence; otherwise record indeterminate.

### Independent assessment and answer key
At 0 degrees average is 63.66 V. Require reasoning, units and limitations; hide answer until submission.

### Release status
Draft only; independent verification, simulation, illustrations, detailed derivations and standards review pending.