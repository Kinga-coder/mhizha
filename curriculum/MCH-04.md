# MCH-04 — DC generators and motors

Baseline v0.11 | Starter teaching draft | Not reviewed or approved

## Learning outcome
Explain DC generators and motors; predict, test and justify the result in the stated fixture.

## Core explanation
DC machine emf scales with flux and speed; torque scales with flux and armature current.

## Worked investigation / embedded explainer specification
Vary armature voltage under fixed flux; compare speed and current.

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
For a fixed-flux DC motor, V=E+IaRa and E=kω; torque is kIa in consistent SI units.

### Worked reference case
V=100 V, Ia=10 A, Ra=1 ohm, k=0.5 gives E=90 V, ω=180 rad/s and torque 5 Nm.

### Interactive fixture contract
Sweep voltage at fixed current and flux; display copper loss and speed. Provide reset, keyboard controls, units, and a text/table equivalent. Compare against the reference case before release.

### Equipment and misconceptions
Recognise commutator and brushes; neglect brush drop and mechanical losses.

### Standards exercise
Identify duty, rating, efficiency or test requirements relevant to the machine; compare supplied data. Candidate references: IEC 60034 series; IEC 60947-4-1; IEC 61800 series (drives). Learner must identify edition, jurisdiction, authorised requirement and evidence; otherwise record indeterminate.

### Independent assessment and answer key
At 80 V with same current speed is 140 rad/s. Require reasoning, units where applicable and model limitations. Keep answer hidden until submission.

### Release status
Draft only; numerical reference cases not independently verified; simulation, illustrations, detailed derivations and standards review pending.