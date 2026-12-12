# REN-04 — Battery models

Baseline v0.11 | Starter teaching draft | Not reviewed or approved

## Learning outcome
Explain Battery models; predict, test and justify the result in the stated fixture.

## Core explanation
Battery state of charge integrates current with capacity and efficiency assumptions.

## Worked investigation / embedded explainer specification
Ideal 100 Ah battery discharging 10 A for 2 h loses 20 percentage points.

Begin with a prediction, expose the relevant input as a control where meaningful, display the measured or calculated output with units, and compare with the prediction. For non-simulation topics use a data or decision exercise instead. Provide a text/table equivalent and a reset. The stated fixture is virtual; it is not an instruction to work on live equipment.

## Standards application
Candidate references: IEC 62548-1; IEC 62446-1; IEC 62109; IEC 62619; IEC 61400 (select by technology); local grid code.

Identify technology-specific installation, product and grid connection requirements; record local applicability. These are discovery references, not confirmed clause citations. Record the applicable edition, jurisdiction, clause, authorised source, requirement, evidence and conclusion before publishing a compliance exercise. If no normative requirement applies to the underlying theory, explain that distinction.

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
A simple battery energy model tracks stored energy; terminal voltage and capacity vary with conditions.

### Worked reference case
10 kWh nominal, 80% initial SOC, discharge 2 kWh internally gives 60% SOC.

### Interactive fixture contract
Sweep discharge energy with bounds; distinguish internal and delivered energy. Provide reset, keyboard controls, units and accessible text/table output. Compare with reference case before release.

### Equipment and misconceptions
Identify BMS; SOC is estimated, not directly measured.

### Standards exercise
Identify technology-specific installation, product and grid connection requirements; record local applicability. Candidate references: IEC 62548-1; IEC 62446-1; IEC 62109; IEC 62619; IEC 61400 (select by technology); local grid code. Identify edition, jurisdiction, authorised requirement and evidence; otherwise record indeterminate.

### Independent assessment and answer key
Discharge 3 kWh internally from initial state gives 50% SOC. Require reasoning, units and limitations; hide answer until submission.

### Release status
Draft only; independent verification, simulation, illustrations, detailed derivations and standards review pending.