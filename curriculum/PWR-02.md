# PWR-02 — Per unit

Baseline v0.11 | Starter teaching draft | Not reviewed or approved

## Learning outcome
Explain Per unit; predict, test and justify the result in the stated fixture.

## Core explanation
Per-unit normalises quantities on declared bases.

## Worked investigation / embedded explainer specification
For 100 MVA and 11 kV base find Zbase=1.21 ohm.

Begin with a prediction, expose the relevant input as a control where meaningful, display the measured or calculated output with units, and compare with the prediction. For non-simulation topics use a data or decision exercise instead. Provide a text/table equivalent and a reset. The stated fixture is virtual; it is not an instruction to work on live equipment.

## Standards application
Candidate references: IEC 60909; IEC 60038; IEC 61936-1; IEC 62271; local grid code.

Select network study method, voltage base and equipment rating requirements; compare results against authorised criteria. These are discovery references, not confirmed clause citations. Record the applicable edition, jurisdiction, clause, authorised source, requirement, evidence and conclusion before publishing a compliance exercise. If no normative requirement applies to the underlying theory, explain that distinction.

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
Per-unit quantities normalise to consistent voltage and power bases; Zbase=VLL²/S3ph.

### Worked reference case
11 kV and 10 MVA bases give 12.1 ohm; 1.21 ohm is 0.1 pu.

### Interactive fixture contract
Change base and preserve physical impedance; display base current and impedance. Provide reset, keyboard controls, units and accessible text/table output. Compare with reference case before release.

### Equipment and misconceptions
Identify transformer impedance nameplate; percentage impedance needs its base.

### Standards exercise
Select network study method, voltage base and equipment rating requirements; compare results against authorised criteria. Candidate references: IEC 60909; IEC 60038; IEC 61936-1; IEC 62271; local grid code. Identify edition, jurisdiction, authorised requirement and evidence; otherwise record indeterminate.

### Independent assessment and answer key
At 20 MVA same voltage, Zbase=6.05 ohm and impedance=0.2 pu. Require reasoning, units and limitations; hide answer until submission.

### Release status
Draft only; independent verification, simulation, illustrations, detailed derivations and standards review pending.