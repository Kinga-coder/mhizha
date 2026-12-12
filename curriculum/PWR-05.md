# PWR-05 — Voltage control

Baseline v0.11 | Starter teaching draft | Not reviewed or approved

## Learning outcome
Explain Voltage control; predict, test and justify the result in the stated fixture.

## Core explanation
Reactive power and tap changes influence voltage.

## Worked investigation / embedded explainer specification
Compare capacitor switching and tap adjustment in radial feeder.

Begin with a prediction, expose the relevant input as a control where meaningful, display the measured or calculated output with units, and compare with the prediction. For non-simulation topics use a data or decision exercise instead. Provide a text/table equivalent and a reset. The stated fixture is virtual; it is not an instruction to work on live equipment.

## Standards application
Candidate references: IEC 60909; IEC 60038; IEC 61936-1; IEC 62271; local grid code.

Select network study method, voltage base and equipment rating requirements; compare results against authorised criteria. These are discovery references, not confirmed clause citations. Record the applicable edition, jurisdiction, clause, authorised source, requirement, evidence and conclusion before publishing a compliance exercise. If no normative requirement applies to the underlying theory, explain that distinction.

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
Reactive power and impedance affect voltage; approximate radial drop in pu is RP+XQ near 1 pu.

### Worked reference case
R=0.02, X=0.1, P=0.8, Q=0.4 gives drop 0.056 pu.

### Interactive fixture contract
Sweep Q and show approximate drop; compare compensated case; exclude large voltage deviations. Provide reset, keyboard controls, units and accessible text/table output. Compare with reference case before release.

### Equipment and misconceptions
Identify capacitor bank and tap changer; reactive compensation is not always beneficial.

### Standards exercise
Select network study method, voltage base and equipment rating requirements; compare results against authorised criteria. Candidate references: IEC 60909; IEC 60038; IEC 61936-1; IEC 62271; local grid code. Identify edition, jurisdiction, authorised requirement and evidence; otherwise record indeterminate.

### Independent assessment and answer key
At Q=0.1 drop is 0.026 pu. Require reasoning, units and limitations; hide answer until submission.

### Release status
Draft only; independent verification, simulation, illustrations, detailed derivations and standards review pending.