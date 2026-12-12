# DRV-03 — DC converters

Baseline v0.11 | Starter teaching draft | Not reviewed or approved

## Learning outcome
Explain DC converters; predict, test and justify the result in the stated fixture.

## Core explanation
Ideal continuous buck converter gives Vout=D Vin.

## Worked investigation / embedded explainer specification
At 48 V and duty 0.25 find 12 V; inspect ripple with finite inductance.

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
An ideal buck converter in continuous conduction obeys volt-second balance: Vo=D Vin.

### Worked reference case
48 V input, D=0.25 gives 12 V.

### Interactive fixture contract
Sweep duty 0.1–0.9; display average output and label ripple excluded. Provide reset, keyboard controls, units and accessible text/table output. Compare with reference case before release.

### Equipment and misconceptions
Identify inductor, switch and freewheel path; conversion is not resistive voltage division.

### Standards exercise
Identify drive ratings, EMC and safety requirements; distinguish model results from conformity tests. Candidate references: IEC 61800 series; IEC 62477-1. Identify edition, jurisdiction, authorised requirement and evidence; otherwise record indeterminate.

### Independent assessment and answer key
At D=0.75 output is 36 V. Require reasoning, units and limitations; hide answer until submission.

### Release status
Draft only; independent verification, simulation, illustrations, detailed derivations and standards review pending.