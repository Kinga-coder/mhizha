# TWN-03 — Functional twin

Baseline v0.11 | Starter teaching draft | Not reviewed or approved

## Learning outcome
Explain Functional twin; predict, test and justify the result in the stated fixture.

## Core explanation
Functional twins include control, protection and operating sequences.

## Worked investigation / embedded explainer specification
Model pump control and test trip/reset sequence.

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
Functional twins model states and transitions separately from electrical power flow.

### Worked reference case
A pump with run permissive P and command C runs only if P AND C; a latched trip overrides both.

### Interactive experiment specification
Toggle permissive, trip and reset; require a fresh start after reset in this fixture. Include prediction, reset, accessible numerical table and exportable inputs/results.

### Independent assessment and answer key (author draft)
Trip active with P=C=true: output false. Reset alone must not restart. Require the learner to show reasoning and identify assumptions before revealing the answer.

### Assurance and standards
Candidate references: ISO 55001; IEC 61850; IEC 60255-24 (event data where applicable). Verify applicability and edition before normative claims. Synthetic teaching cases only; no independent verification or implementation.
