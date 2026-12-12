# MCH-12 — Motor protection

Baseline v0.11 | Starter teaching draft | Not reviewed or approved

## Learning outcome
Explain Motor protection; predict, test and justify the result in the stated fixture.

## Core explanation
Motor protection addresses overload, short circuit and abnormal conditions.

## Worked investigation / embedded explainer specification
Compare starting trajectory with overload curve; avoid treating overload relay as short-circuit protection.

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
Motor protection must distinguish overload, short circuit, earth fault and abnormal starting. Time-current coordination uses device-specific curves.

### Worked reference case
Synthetic start lasts 4 s at 6 pu; supplied illustrative trip time 8 s at 6 pu leaves 4 s margin for this point only.

### Interactive fixture contract
Overlay start trajectory and synthetic curve; flag missing interrupting capacity and thermal history. Provide reset, keyboard controls, units, and a text/table equivalent. Compare against the reference case before release.

### Equipment and misconceptions
Recognise overload relay and breaker; a single curve point does not establish coordination.

### Standards exercise
Identify duty, rating, efficiency or test requirements relevant to the machine; compare supplied data. Candidate references: IEC 60034 series; IEC 60947-4-1; IEC 61800 series (drives). Learner must identify edition, jurisdiction, authorised requirement and evidence; otherwise record indeterminate.

### Independent assessment and answer key
If start lasts 10 s at 6 pu, it exceeds the illustrative trip time. Require reasoning, units where applicable and model limitations. Keep answer hidden until submission.

### Release status
Draft only; numerical reference cases not independently verified; simulation, illustrations, detailed derivations and standards review pending.