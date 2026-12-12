# MEC-05 — CFD discretisation

Baseline v0.11 | Starter teaching draft | Not reviewed or approved

## Learning outcome
Explain CFD discretisation; predict, test and justify the result in the stated fixture.

## Core explanation
CFD discretisation approximates conservation equations; mesh and timestep matter.

## Worked investigation / embedded explainer specification
Solve 1D diffusion benchmark on three grids; inspect residual and error.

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
Finite volume diffusion balances face fluxes; residual convergence and discretisation error are distinct.

### Worked reference case
For -u''=2 on [0,1], u(0)=u(1)=0, exact u=x(1-x), midpoint 0.25. Uniform central differences reproduce quadratic nodal values.

### Interactive experiment specification
Solve on 10,20,40 intervals; check residual and exact nodal error; add sine manufactured solution for nonzero truncation error. Include prediction, reset, accessible numerical table and exportable inputs/results.

### Independent assessment and answer key (author draft)
For -u''=pi² sin(pi x), exact u=sin(pi x); midpoint 1; expect second-order spatial convergence for smooth solution. Require the learner to show reasoning and identify assumptions before revealing the answer.

### Assurance and standards
Candidate references: ASME V&V 10/20 (domain-specific); ISO 12100; ISO 20816 (vibration where applicable). Verify applicability and edition before normative claims. Synthetic teaching cases only; no independent verification or implementation.
