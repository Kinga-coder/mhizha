# IND-08 — Commissioning and troubleshooting

Baseline v0.11 | Starter teaching draft | Not reviewed or approved

## Learning outcome
Explain Commissioning and troubleshooting; predict, test and justify the result in the stated fixture.

## Core explanation
Commissioning verifies installation against drawings and functional requirements.

## Worked investigation / embedded explainer specification
Run virtual pre-start checklist and diagnose missing control supply.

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
Commissioning establishes evidence that equipment matches design and behaves as intended; troubleshooting uses hypotheses rather than random replacement.

### Worked reference case
Synthetic control source 24 V expected, measured 0 V, coil command true: missing supply is a plausible cause, not proof.

### Interactive fixture contract
Inject missing source, open coil or failed feedback; display virtual test evidence and require diagnosis. Provide reset, keyboard controls, units, and a text/table equivalent. Compare against the reference case before release.

### Equipment and misconceptions
Recognise commissioning checklist and test records; physical work requires competent supervision.

### Standards exercise
Map equipment and safety functions to applicable machine/panel requirements; record evidence and unresolved checks. Candidate references: IEC 60204-1; IEC 60947; IEC 61439; ISO 13850; IEC 62061 (as applicable). Learner must identify edition, jurisdiction, authorised requirement and evidence; otherwise record indeterminate.

### Independent assessment and answer key
If source is 24 V but coil path open, investigate path rather than source. Require reasoning, units where applicable and model limitations. Keep answer hidden until submission.

### Release status
Draft only; numerical reference cases not independently verified; simulation, illustrations, detailed derivations and standards review pending.