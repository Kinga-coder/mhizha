# DRV-01 — Power semiconductor switches

Baseline v0.11 | Starter teaching draft | Not reviewed or approved

## Learning outcome
Explain Power semiconductor switches; predict, test and justify the result in the stated fixture.

## Core explanation
Power switches have conduction and switching losses.

## Worked investigation / embedded explainer specification
Compare ideal switch and finite on-resistance at 10 A.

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
A semiconductor switch trades conduction loss against switching loss; the gate controls state, not unlimited current.

### Worked reference case
For a MOSFET with 0.02 ohm on resistance carrying 10 A continuously, P=I²R=2 W.

### Interactive fixture contract
Sweep current 0–20 A and plot conduction loss; exclude switching and temperature dependence. Provide reset, keyboard controls, units and accessible text/table output. Compare with reference case before release.

### Equipment and misconceptions
Identify MOSFET gate, drain and source; a closed switch is not lossless.

### Standards exercise
Identify drive ratings, EMC and safety requirements; distinguish model results from conformity tests. Candidate references: IEC 61800 series; IEC 62477-1. Identify edition, jurisdiction, authorised requirement and evidence; otherwise record indeterminate.

### Independent assessment and answer key
At 15 A, loss is 4.5 W. Require reasoning, units and limitations; hide answer until submission.

### Release status
Draft only; independent verification, simulation, illustrations, detailed derivations and standards review pending.