# WIR-04 — Cable selection

Baseline v0.11 | Starter teaching draft | Not reviewed or approved

## Learning outcome
Explain Cable selection; predict, test and justify the result in the stated fixture.

## Core explanation
Cable selection considers ampacity, derating, voltage drop and fault withstand.

## Worked investigation / embedded explainer specification
Compare two conductor areas at equal load; use authorised table data before compliance decision.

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
Cable selection requires thermal capacity, voltage drop, fault withstand and coordination. Resistance scales inversely with cross-section at fixed material and temperature.

### Worked reference case
For synthetic copper resistivity 0.0175 ohm mm²/m and 40 m loop, 2.5 mm² gives 0.28 ohm and 4 mm² gives 0.175 ohm; at 20 A drops are 5.6 and 3.5 V.

### Interactive fixture contract
Sweep area and current; display I²R losses and drop; leave ampacity unknown until authorised data supplied. Provide reset, keyboard controls, units, and a text/table equivalent. Compare against the reference case before release.

### Equipment and misconceptions
Identify conductor, insulation and sheath; larger area alone does not prove compliance.

### Standards exercise
Select applicable national installation rules, installation method and protective device; compare authorised limits with calculated values. Candidate references: IEC 60364; IEC 60287; IEC 60898-1; IEC 61008-1/61009-1 (select by device). Learner must identify edition, jurisdiction, authorised requirement and evidence; otherwise record indeterminate.

### Independent assessment and answer key
At 10 A with 4 mm², drop is 1.75 V and loss 17.5 W. Require reasoning, units where applicable and model limitations. Keep answer hidden until submission.

### Release status
Draft only; numerical reference cases not independently verified; simulation, illustrations, detailed derivations and standards review pending.