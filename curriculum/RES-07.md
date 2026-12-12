# RES-07 — Sensitivity and Monte Carlo

Baseline v0.11 | Starter teaching draft | Not reviewed or approved

## Learning outcome
Explain Sensitivity and Monte Carlo; predict, test and justify the result in the stated fixture.

## Core explanation
Sensitivity and Monte Carlo quantify influence and propagated uncertainty.

## Worked investigation / embedded explainer specification
Sample declared R,C distributions with fixed seed; report tau quantiles.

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
Monte Carlo propagates declared distributions and dependencies; sensitivity measures response to inputs.

### Worked reference case
For tau=RC, independent small relative standard uncertainties 3% and 4% give approximately 5% combined uncertainty.

### Interactive experiment specification
Sample positive R,C with declared distributions and fixed seed; compare empirical spread to linear approximation. Include prediction, reset, accessible numerical table and exportable inputs/results.

### Independent assessment and answer key (author draft)
Independent 6% and 8% give approximately 10%; correlation changes result. Require the learner to show reasoning and identify assumptions before revealing the answer.

### Assurance and standards
Candidate references: JCGM 100; ISO/IEC 17025 (laboratory competence where applicable); ASME V&V series (domain-specific). Verify applicability and edition before normative claims. Synthetic teaching cases only; no independent verification or implementation.
