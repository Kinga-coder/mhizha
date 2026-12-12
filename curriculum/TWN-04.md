# TWN-04 — Operational calibration

Baseline v0.11 | Starter teaching draft | Not reviewed or approved

## Learning outcome
Explain Operational calibration; predict, test and justify the result in the stated fixture.

## Core explanation
Calibration fits parameters to observations; validation uses separate data.

## Worked investigation / embedded explainer specification
Fit feeder impedance on training data and compare held-out voltage.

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
Calibration estimates parameters using training observations; held-out observations test generalisation.

### Worked reference case
For a DC equivalent Vdrop=IR, training 10 A/2 V gives R=0.2 ohm; at 15 A predict 3 V. Observed 3.2 V gives residual 0.2 V.

### Interactive experiment specification
Fit resistance using training points and lock it before exposing validation points. Include prediction, reset, accessible numerical table and exportable inputs/results.

### Independent assessment and answer key (author draft)
20 A with fitted 0.2 ohm predicts 4 V; measured 4.5 V leaves 0.5 V residual. Require the learner to show reasoning and identify assumptions before revealing the answer.

### Assurance and standards
Candidate references: ISO 55001; IEC 61850; IEC 60255-24 (event data where applicable). Verify applicability and edition before normative claims. Synthetic teaching cases only; no independent verification or implementation.
