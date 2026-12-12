# MCH-15 — Motor selection and design

Baseline v0.11 | Starter teaching draft | Not reviewed or approved

## Learning outcome
Explain Motor selection and design; predict, test and justify the result in the stated fixture.

## Core explanation
Motor selection depends on duty, torque, environment and starting constraints.

## Worked investigation / embedded explainer specification
Size a virtual 12 kW load with specified duty; compare candidate ratings and margin.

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
Motor selection considers output power, torque-speed envelope, duty, environment, starting and thermal limits.

### Worked reference case
12 kW at 1500 rpm requires 76.4 Nm; a synthetic 15 kW candidate has 25% nominal power margin relative to load.

### Interactive fixture contract
Compare candidate nameplates and duty profiles; flag missing starting torque and derating data. Provide reset, keyboard controls, units, and a text/table equivalent. Compare against the reference case before release.

### Equipment and misconceptions
Recognise duty and enclosure markings; power margin alone is insufficient.

### Standards exercise
Identify duty, rating, efficiency or test requirements relevant to the machine; compare supplied data. Candidate references: IEC 60034 series; IEC 60947-4-1; IEC 61800 series (drives). Learner must identify edition, jurisdiction, authorised requirement and evidence; otherwise record indeterminate.

### Independent assessment and answer key
At 1000 rpm, 12 kW requires 114.6 Nm. Require reasoning, units where applicable and model limitations. Keep answer hidden until submission.

### Release status
Draft only; numerical reference cases not independently verified; simulation, illustrations, detailed derivations and standards review pending.