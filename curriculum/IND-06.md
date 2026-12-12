# IND-06 — Emergency stops

Baseline v0.11 | Starter teaching draft | Not reviewed or approved

## Learning outcome
Explain Emergency stops; predict, test and justify the result in the stated fixture.

## Core explanation
Emergency stop is a safety function, not ordinary operational stop.

## Worked investigation / embedded explainer specification
Virtual hazard scenario; distinguish reset from restart and assess safety architecture.

Begin with a prediction, expose the relevant input as a control where meaningful, display the measured or calculated output with units, and compare with the prediction. For non-simulation topics use a data or decision exercise instead. Provide a text/table equivalent and a reset. The stated fixture is virtual; it is not an instruction to work on live equipment.

## Standards application
Candidate references: IEC 60204-1; IEC 60947; IEC 61439; ISO 13850; IEC 62061 (as applicable).

Map equipment and safety functions to applicable machine/panel requirements; record evidence and unresolved checks. These are discovery references, not confirmed clause citations. Record the applicable edition, jurisdiction, clause, authorised source, requirement, evidence and conclusion before publishing a compliance exercise. If no normative requirement applies to the underlying theory, explain that distinction.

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
Emergency stop is a protective function, not normal control or isolation. Reset should not itself initiate hazardous motion.

### Worked reference case
Virtual state running becomes stopped on E-stop; reset returns to ready, not running.

### Interactive fixture contract
Exercise state machine with stop, reset and separate start; reject automatic restart. Provide reset, keyboard controls, units, and a text/table equivalent. Compare against the reference case before release.

### Equipment and misconceptions
Recognise safety relay and emergency actuator; safety performance requires risk assessment and validated architecture.

### Standards exercise
Map equipment and safety functions to applicable machine/panel requirements; record evidence and unresolved checks. Candidate references: IEC 60204-1; IEC 60947; IEC 61439; ISO 13850; IEC 62061 (as applicable). Learner must identify edition, jurisdiction, authorised requirement and evidence; otherwise record indeterminate.

### Independent assessment and answer key
After reset without start, state remains ready. Require reasoning, units where applicable and model limitations. Keep answer hidden until submission.

### Release status
Draft only; numerical reference cases not independently verified; simulation, illustrations, detailed derivations and standards review pending.