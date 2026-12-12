# TWN-08 — Industrial case study

Baseline v0.11 | Starter teaching draft | Not reviewed or approved

## Learning outcome
Explain Industrial case study; predict, test and justify the result in the stated fixture.

## Core explanation
Industrial case studies integrate engineering, evidence and risk.

## Worked investigation / embedded explainer specification
Investigate virtual plant outage; deliver SLD, calculations and qualified findings.

Begin with a prediction, expose the relevant input as a control where meaningful, display the measured or calculated output with units, and compare with the prediction. For non-simulation topics use a data or decision exercise instead. Provide a text/table equivalent and a reset. The stated fixture is virtual; it is not an instruction to work on live equipment.

## Standards application
Candidate references: ISO 55001; IEC 61850; IEC 60255-24 (event data where applicable).

Identify asset data and event format requirements; preserve provenance and distinguish inference from compliance. These are discovery references, not confirmed clause citations. Record the applicable edition, jurisdiction, clause, authorised source, requirement, evidence and conclusion before publishing a compliance exercise. If no normative requirement applies to the underlying theory, explain that distinction.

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

## Expanded teaching draft — v0.17

### Principle and engineering interpretation
A forensic report separates observations, calculations, assumptions and qualified conclusions.

### Worked reference case
A 400 V three-phase motor drawing 30 A at PF 0.8 consumes sqrt(3)*400*30*0.8=16.63 kW input; this does not prove overload without ratings and duty.

### Interactive experiment specification
Provide synthetic SLD, trip record and nameplate; compare hypotheses and request missing evidence. Include prediction, reset, accessible numerical table and exportable inputs/results.

### Independent assessment and answer key (author draft)
At 20 A and same voltage/PF input is 11.09 kW; shaft output requires efficiency. Require the learner to show reasoning and identify assumptions before revealing the answer.

### Assurance and standards
Candidate references: ISO 55001; IEC 61850; IEC 60255-24 (event data where applicable). Verify applicability and edition before normative claims. Synthetic teaching cases only; no independent verification or implementation.
