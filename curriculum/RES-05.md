# RES-05 — Convergence studies

Baseline v0.11 | Starter teaching draft | Not reviewed or approved

## Learning outcome
Explain Convergence studies; predict, test and justify the result in the stated fixture.

## Core explanation
Convergence studies quantify discretisation sensitivity.

## Worked investigation / embedded explainer specification
Run three time steps for decay ODE; estimate observed order.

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
Convergence measures error reduction as discretisation is refined.

### Worked reference case
Errors 0.04,0.02,0.01 at steps 0.2,0.1,0.05 imply observed order log(2)/log(2)=1.

### Interactive experiment specification
Run explicit Euler decay at three stable steps; compare final error against exact solution. Include prediction, reset, accessible numerical table and exportable inputs/results.

### Independent assessment and answer key (author draft)
Errors 0.04,0.01,0.0025 under halving imply order 2 in the observed range. Require the learner to show reasoning and identify assumptions before revealing the answer.

### Assurance and standards
Candidate references: JCGM 100; ISO/IEC 17025 (laboratory competence where applicable); ASME V&V series (domain-specific). Verify applicability and edition before normative claims. Synthetic teaching cases only; no independent verification or implementation.
