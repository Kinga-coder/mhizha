# IND-07 — Panel wiring

Baseline v0.11 | Starter teaching draft | Not reviewed or approved

## Learning outcome
Explain Panel wiring; predict, test and justify the result in the stated fixture.

## Core explanation
Panel wiring requires segregation, identification and documented terminals.

## Worked investigation / embedded explainer specification
Create terminal schedule and detect conflicting wire identifiers.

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
Terminal schedules link physical terminals to electrical nets and wire identifiers. Duplicate labels can obscure maintenance evidence.

### Worked reference case
Synthetic W101 joins X1:1 to K1:A1; a second unrelated net labelled W101 is a conflict.

### Interactive fixture contract
Edit terminal mapping and detect duplicate IDs across distinct nets; allow documented same-net convention. Provide reset, keyboard controls, units, and a text/table equivalent. Compare against the reference case before release.

### Equipment and misconceptions
Recognise terminal blocks, ferrules and wire labels; numbering convention is project-specific.

### Standards exercise
Map equipment and safety functions to applicable machine/panel requirements; record evidence and unresolved checks. Candidate references: IEC 60204-1; IEC 60947; IEC 61439; ISO 13850; IEC 62061 (as applicable). Learner must identify edition, jurisdiction, authorised requirement and evidence; otherwise record indeterminate.

### Independent assessment and answer key
Two different nets sharing W102 must be flagged. Require reasoning, units where applicable and model limitations. Keep answer hidden until submission.

### Release status
Draft only; numerical reference cases not independently verified; simulation, illustrations, detailed derivations and standards review pending.