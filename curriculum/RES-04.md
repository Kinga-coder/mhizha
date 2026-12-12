# RES-04 — Solver verification

Baseline v0.11 | Starter teaching draft | Not reviewed or approved

## Learning outcome
Explain Solver verification; predict, test and justify the result in the stated fixture.

## Core explanation
Verification asks whether equations are solved correctly; validation asks adequacy for use.

## Worked investigation / embedded explainer specification
Compare numerical RC solution to analytical curve and separate measured data.

Begin with a prediction, expose the relevant input as a control where meaningful, display the measured or calculated output with units, and compare with the prediction. For non-simulation topics use a data or decision exercise instead. Provide a text/table equivalent and a reset. The stated fixture is virtual; it is not an instruction to work on live equipment.

## Standards application
Candidate references: JCGM 100; ISO/IEC 17025 (laboratory competence where applicable); ASME V&V series (domain-specific).

Select relevant verification, uncertainty and laboratory guidance; document applicability and limitations. These are discovery references, not confirmed clause citations. Record the applicable edition, jurisdiction, clause, authorised source, requirement, evidence and conclusion before publishing a compliance exercise. If no normative requirement applies to the underlying theory, explain that distinction.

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
Verification asks whether equations are solved correctly; validation asks whether they represent reality.

### Worked reference case
RC charging at t=RC reaches 1-exp(-1)=0.63212 of final voltage; numerical 0.630 gives absolute error 0.00212.

### Interactive experiment specification
Compare solver outputs to analytical curve separately from synthetic measurement noise. Include prediction, reset, accessible numerical table and exportable inputs/results.

### Independent assessment and answer key (author draft)
Numerical 0.635 gives absolute error 0.00288; agreement alone is not physical validation. Require the learner to show reasoning and identify assumptions before revealing the answer.

### Assurance and standards
Candidate references: JCGM 100; ISO/IEC 17025 (laboratory competence where applicable); ASME V&V series (domain-specific). Verify applicability and edition before normative claims. Synthetic teaching cases only; no independent verification or implementation.
