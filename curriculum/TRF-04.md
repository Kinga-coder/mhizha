# TRF-04 — Open and short circuit tests

Baseline v0.11 | Starter teaching draft | Not reviewed or approved

## Learning outcome
Explain Open and short circuit tests; predict, test and justify the result in the stated fixture.

## Core explanation
Open-circuit and short-circuit tests estimate different equivalent parameters.

## Worked investigation / embedded explainer specification
Use synthetic test data; derive no-load loss and series impedance with stated side.

Begin with a prediction, expose the relevant input as a control where meaningful, display the measured or calculated output with units, and compare with the prediction. For non-simulation topics use a data or decision exercise instead. Provide a text/table equivalent and a reset. The stated fixture is virtual; it is not an instruction to work on live equipment.

## Standards application
Candidate references: IEC 60076 series.

Identify applicable transformer rating/test/cooling requirements; compare nameplate and test evidence. These are discovery references, not confirmed clause citations. Record the applicable edition, jurisdiction, clause, authorised source, requirement, evidence and conclusion before publishing a compliance exercise. If no normative requirement applies to the underlying theory, explain that distinction.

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

## Expanded teaching lesson — v0.13 (unreviewed)

### Concept and learning outcome
Open-circuit data estimate excitation branch; short-circuit data estimate series impedance when stated assumptions hold. Explain the physical mechanism, predict the result and distinguish model assumptions from equipment behaviour.

### Engineering mathematics
Single-phase Rc=V²/P; Xm=V/√(I²−(P/V)²); Zsc=Vsc/Isc; Rsc=Psc/Isc²; Xsc=√(Zsc²−Rsc²).

### Worked example and reference result
Synthetic same-side OC 230 V,1 A,46 W: Rc=1150 Ω,Xm=234.74 Ω. SC 10 V,5 A,25 W: Z=2 Ω,R=1 Ω,X=1.732 Ω.

### Interactive fixture contract
Use virtual test datasets; vary readings; reject impossible P>VI; label referred side and temperature.

Use the worked case as reset and reference fixture. Show input units, output units, assumptions, prediction prompt and accessible table alternative. Reject nonphysical inputs; distinguish unsupported behaviour from zero. Virtual only.

### Independent assessment (answer key restricted in assessment mode)
Task: Find Rsc if Psc=50 W and Isc=5 A.

Answer: 2 Ω; other readings must be checked for consistency.

Rubric /10: method 3, substitution or reasoning 2, result and units 3, interpretation and assumptions 2. Accept equivalent valid methods.

### Equipment and standards application
IEC 60076 candidate test methods; no physical short-circuit test instructions. Record authorised edition, clause, jurisdiction, applicability and evidence before asserting compliance. Candidate references are unverified.

### Release gates
- [ ] Independent mathematical and engineering review
- [ ] Verify source and applicable standards edition
- [ ] Implement fixture and benchmark against reference
- [ ] Add equipment visuals or accessible equivalent
- [ ] Review learner experience and assessment validity