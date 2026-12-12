# WIR-06 — Earthing and bonding

Baseline v0.11 | Starter teaching draft | Not reviewed or approved

## Learning outcome
Explain Earthing and bonding; predict, test and justify the result in the stated fixture.

## Core explanation
Earthing and bonding limit hazardous potential differences and support fault clearing.

## Worked investigation / embedded explainer specification
Compare virtual intact and broken PE path; explain why neutral is not interchangeable.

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
Protective bonding reduces potential differences; PE and neutral serve different functions. Fault current depends on the complete return path and source impedance.

### Worked reference case
Synthetic 230 V source and 1 ohm fault loop give 230 A prospective current; an open PE invalidates that loop assumption.

### Interactive fixture contract
Compare intact and open protective path in a virtual network; show unknown touch voltage unless all paths modelled. Provide reset, keyboard controls, units, and a text/table equivalent. Compare against the reference case before release.

### Equipment and misconceptions
Identify bonding and earthing terminals; never infer safe touch voltage from PE presence alone.

### Standards exercise
Select applicable national installation rules, installation method and protective device; compare authorised limits with calculated values. Candidate references: IEC 60364; IEC 60287; IEC 60898-1; IEC 61008-1/61009-1 (select by device). Learner must identify edition, jurisdiction, authorised requirement and evidence; otherwise record indeterminate.

### Independent assessment and answer key
If loop impedance doubles, prospective current is 115 A. Require reasoning, units where applicable and model limitations. Keep answer hidden until submission.

### Release status
Draft only; numerical reference cases not independently verified; simulation, illustrations, detailed derivations and standards review pending.