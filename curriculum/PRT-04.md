# PRT-04 — Differential protection

Baseline v0.11 | Starter teaching draft | Not reviewed or approved

## Learning outcome
Explain Differential protection; predict, test and justify the result in the stated fixture.

## Core explanation
Differential protection compares compensated currents at zone boundaries.

## Worked investigation / embedded explainer specification
Compare internal and external faults with ideal CTs then mismatch.

Begin with a prediction, expose the relevant input as a control where meaningful, display the measured or calculated output with units, and compare with the prediction. For non-simulation topics use a data or decision exercise instead. Provide a text/table equivalent and a reset. The stated fixture is virtual; it is not an instruction to work on live equipment.

## Standards application
Candidate references: IEC 60255; IEC 61869; IEC 60909; IEEE C37 series (as applicable).

Identify relay characteristic and device test requirements; verify settings against supplied curves and fault study. These are discovery references, not confirmed clause citations. Record the applicable edition, jurisdiction, clause, authorised source, requirement, evidence and conclusion before publishing a compliance exercise. If no normative requirement applies to the underlying theory, explain that distinction.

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
Differential protection compares currents referred to a common ratio and polarity; restraint improves security.

### Worked reference case
Referred entering 100 A and leaving 95 A: operate current 5 A, average restraint 97.5 A.

### Interactive fixture contract
Sweep through-current mismatch; synthetic threshold 0.2×restraint+2 A; plot operating region. Provide reset, keyboard controls, units and accessible text/table output. Compare with reference case before release.

### Equipment and misconceptions
Identify CT polarity and zone boundary; ratio mismatch can mimic internal fault.

### Standards exercise
Identify relay characteristic and device test requirements; verify settings against supplied curves and fault study. Candidate references: IEC 60255; IEC 61869; IEC 60909; IEEE C37 series (as applicable). Identify edition, jurisdiction, authorised requirement and evidence; otherwise record indeterminate.

### Independent assessment and answer key
Entering 100 A, leaving 20 A gives operate 80 A, restraint 60 A, threshold 14 A; operates. Require reasoning, units and limitations; hide answer until submission.

### Release status
Draft only; independent verification, simulation, illustrations, detailed derivations and standards review pending.