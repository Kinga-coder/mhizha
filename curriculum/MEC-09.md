# MEC-09 — Coupled multiphysics

Baseline v0.11 | Starter teaching draft | Not reviewed or approved

## Learning outcome
Explain Coupled multiphysics; predict, test and justify the result in the stated fixture.

## Core explanation
Coupled physics exchanges quantities consistently across domains.

## Worked investigation / embedded explainer specification
Couple resistor Joule heating to temperature-dependent resistance; check energy balance.

Begin with a prediction, expose the relevant input as a control where meaningful, display the measured or calculated output with units, and compare with the prediction. For non-simulation topics use a data or decision exercise instead. Provide a text/table equivalent and a reset. The stated fixture is virtual; it is not an instruction to work on live equipment.

## Standards application
Candidate references: ASME V&V 10/20 (domain-specific); ISO 12100; ISO 20816 (vibration where applicable).

Select domain-specific verification or equipment safety guidance; compare benchmark evidence and model envelope. These are discovery references, not confirmed clause citations. Record the applicable edition, jurisdiction, clause, authorised source, requirement, evidence and conclusion before publishing a compliance exercise. If no normative requirement applies to the underlying theory, explain that distinction.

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
Coupled models exchange state variables; electrical resistance can depend on temperature and heat generation on resistance.

### Worked reference case
At constant 2 A, R0=10 ohm, alpha=0.004/K and rise 25 K, R=11 ohm and heat=44 W. With thermal resistance 0.5 K/W steady rise solves theta=0.5*40*(1+0.004theta)=21.739 K.

### Interactive experiment specification
Integrate thermal ODE with temperature-dependent resistance; check electrical heat minus cooling equals stored energy rate. Include prediction, reset, accessible numerical table and exportable inputs/results.

### Independent assessment and answer key (author draft)
At constant voltage instead, increasing resistance reduces Joule heat; state source assumption explicitly. Require the learner to show reasoning and identify assumptions before revealing the answer.

### Assurance and standards
Candidate references: ASME V&V 10/20 (domain-specific); ISO 12100; ISO 20816 (vibration where applicable). Verify applicability and edition before normative claims. Synthetic teaching cases only; no independent verification or implementation.
