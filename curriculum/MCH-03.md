# MCH-03 — Electromechanical conversion

Baseline v0.11 | Starter teaching draft | Not reviewed or approved

## Learning outcome
Explain Electromechanical conversion; predict, test and justify the result in the stated fixture.

## Core explanation
Electromechanical conversion links torque and angular speed to power.

## Worked investigation / embedded explainer specification
At 10 Nm and 100 rad/s calculate 1 kW mechanical power.

Begin with a prediction, expose the relevant input as a control where meaningful, display the measured or calculated output with units, and compare with the prediction. For non-simulation topics use a data or decision exercise instead. Provide a text/table equivalent and a reset. The stated fixture is virtual; it is not an instruction to work on live equipment.

## Standards application
Candidate references: IEC 60034 series; IEC 60947-4-1; IEC 61800 series (drives).

Identify duty, rating, efficiency or test requirements relevant to the machine; compare supplied data. These are discovery references, not confirmed clause citations. Record the applicable edition, jurisdiction, clause, authorised source, requirement, evidence and conclusion before publishing a compliance exercise. If no normative requirement applies to the underlying theory, explain that distinction.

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


## v0.14 expanded teaching draft

### Concept and engineering model
Mechanical rotational power is torque times angular speed. Electrical input equals mechanical output plus losses and stored-energy rate.

### Worked reference case
10 Nm at 100 rad/s gives 1000 W; with 1200 W steady input efficiency is 83.33%.

### Interactive fixture contract
Sweep torque and speed; show energy balance and reject efficiency above unity. Provide reset, keyboard controls, units, and a text/table equivalent. Compare against the reference case before release.

### Equipment and misconceptions
Recognise shaft and coupling; torque is not power.

### Standards exercise
Identify duty, rating, efficiency or test requirements relevant to the machine; compare supplied data. Candidate references: IEC 60034 series; IEC 60947-4-1; IEC 61800 series (drives). Learner must identify edition, jurisdiction, authorised requirement and evidence; otherwise record indeterminate.

### Independent assessment and answer key
At 20 Nm and 50 rad/s output remains 1000 W. Require reasoning, units where applicable and model limitations. Keep answer hidden until submission.

### Release status
Draft only; numerical reference cases not independently verified; simulation, illustrations, detailed derivations and standards review pending.