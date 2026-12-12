# REN-07 — Microgrid control

Baseline v0.11 | Starter teaching draft | Not reviewed or approved

## Learning outcome
Explain Microgrid control; predict, test and justify the result in the stated fixture.

## Core explanation
Microgrid control balances power and maintains voltage/frequency.

## Worked investigation / embedded explainer specification
Inject load step in islanded virtual microgrid; compare droop response.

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
Droop control shares power by adjusting frequency reference with output power.

### Worked reference case
Two identical ideal droop sources with equal no-load frequency share 20 kW equally.

### Interactive fixture contract
Sweep total load and droop slopes; solve common frequency with no saturation. Provide reset, keyboard controls, units and accessible text/table output. Compare with reference case before release.

### Equipment and misconceptions
Identify grid-forming source; droop alone does not ensure transient stability.

### Standards exercise
Identify technology-specific installation, product and grid connection requirements; record local applicability. Candidate references: IEC 62548-1; IEC 62446-1; IEC 62109; IEC 62619; IEC 61400 (select by technology); local grid code. Identify edition, jurisdiction, authorised requirement and evidence; otherwise record indeterminate.

### Independent assessment and answer key
At 30 kW equal sources each supply 15 kW. Require reasoning, units and limitations; hide answer until submission.

### Release status
Draft only; independent verification, simulation, illustrations, detailed derivations and standards review pending.