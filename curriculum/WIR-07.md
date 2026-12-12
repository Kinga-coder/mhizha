# WIR-07 — Overcurrent protection

Baseline v0.11 | Starter teaching draft | Not reviewed or approved

## Learning outcome
Explain Overcurrent protection; predict, test and justify the result in the stated fixture.

## Core explanation
Overcurrent devices protect conductors within rated conditions.

## Worked investigation / embedded explainer specification
Overlay load and cable limits with a supplied breaker curve; flag mismatch.

Begin with a prediction, expose the relevant input as a control where meaningful, display the measured or calculated output with units, and compare with the prediction. For non-simulation topics use a data or decision exercise instead. Provide a text/table equivalent and a reset. The stated fixture is virtual; it is not an instruction to work on live equipment.

## Standards application
Candidate references: IEC 60364; IEC 60287; IEC 60898-1; IEC 61008-1/61009-1 (select by device).

Select applicable national installation rules, installation method and protective device; compare authorised limits with calculated values. These are discovery references, not confirmed clause citations. Record the applicable edition, jurisdiction, clause, authorised source, requirement, evidence and conclusion before publishing a compliance exercise. If no normative requirement applies to the underlying theory, explain that distinction.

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
Overcurrent devices protect against specified overload and fault conditions. Coordination requires load current, conductor capacity, device curve and interrupting rating.

### Worked reference case
Synthetic load 18 A, cable capacity 24 A, device rating 20 A satisfy the simple ordering 18≤20≤24; other checks remain.

### Interactive fixture contract
Change load and cable capacity; overlay supplied synthetic curve and flag missing fault rating. Provide reset, keyboard controls, units, and a text/table equivalent. Compare against the reference case before release.

### Equipment and misconceptions
Recognise fuse and breaker ratings; nominal current is not instantaneous trip current.

### Standards exercise
Select applicable national installation rules, installation method and protective device; compare authorised limits with calculated values. Candidate references: IEC 60364; IEC 60287; IEC 60898-1; IEC 61008-1/61009-1 (select by device). Learner must identify edition, jurisdiction, authorised requirement and evidence; otherwise record indeterminate.

### Independent assessment and answer key
A 25 A device exceeds the 24 A capacity; reject simple ordering. Require reasoning, units where applicable and model limitations. Keep answer hidden until submission.

### Release status
Draft only; numerical reference cases not independently verified; simulation, illustrations, detailed derivations and standards review pending.