# MAT-08 — Numerical methods

Baseline v0.12 | Starter teaching draft | Not reviewed or approved

## Learning outcome
Explain Numerical methods; predict, test and justify the result in the stated fixture.

## Core explanation
Discretisation introduces error; refinement and residual checks are distinct.

## Worked investigation / embedded explainer specification
Integrate y'= -y with Euler steps 0.2 and 0.1; compare exp(-t).

Begin with a prediction, expose the relevant input as a control where meaningful, display the measured or calculated output with units, and compare with the prediction. For non-simulation topics use a data or decision exercise instead. Provide a text/table equivalent and a reset. The stated fixture is virtual; it is not an instruction to work on live equipment.

## Standards application
Candidate references: ISO 80000; JCGM 100 (uncertainty).

Identify quantity, unit and uncertainty conventions; document dimensional checks. These are discovery references, not confirmed clause citations. Record the applicable edition, jurisdiction, clause, authorised source, requirement, evidence and conclusion before publishing a compliance exercise. If no normative requirement applies to the underlying theory, explain that distinction.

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

## Expanded teaching lesson — v0.12 (unreviewed)

### Concept and learning outcome
Numerical methods approximate continuous equations. Refinement and residuals reveal discretisation error but do not validate the physical model. The learner should be able to explain the relationship, calculate a result and identify when the model is unsuitable.

### Engineering mathematics
Euler: y[n+1]=y[n]+h f(t[n],y[n]); for y′=−y, exact y=e^(−t).

### Worked example and reference result
y(0)=1, h=0.5, t=1: Euler 0.25 vs exact 0.367879.

### Interactive fixture contract
Vary step 0.01–1 s; plot numerical/exact and endpoint error; compare refinement.

Use the worked example as reset state and reference check. Show units, assumptions, accessible table output and prediction before revealing results in guided mode. Reject invalid inputs explicitly. This is a virtual experiment specification, not implemented software.

### Independent assessment (answer key restricted in assessment mode)
Task: Use h=0.25 to t=1.

Answer: 0.75⁴=0.31640625; absolute error≈0.051473.

Rubric /10: method 3, substitution 2, result and units 3, interpretation and assumptions 2. Accept equivalent valid methods.

### Standards application
Record convergence evidence; ASME V&V candidate scope requires verification. Record authorised edition, clause, jurisdiction, applicability and evidence before making compliance claims. Candidate references remain unverified.

### Release gates
- [ ] Independent mathematical and engineering review
- [ ] Verify source and applicable standards edition
- [ ] Implement fixture and benchmark against reference
- [ ] Add equipment visuals or accessible equivalent where applicable
- [ ] Review learner experience and assessment validity