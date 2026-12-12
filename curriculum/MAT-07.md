# MAT-07 — Probability and uncertainty

Baseline v0.12 | Starter teaching draft | Not reviewed or approved

## Learning outcome
Explain Probability and uncertainty; predict, test and justify the result in the stated fixture.

## Core explanation
Uncertainty describes dispersion, not simply error; independent variances add for sums.

## Worked investigation / embedded explainer specification
Combine independent standard uncertainties 3 and 4 V to obtain 5 V.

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
Random variation and systematic effects are different; repeated measurements estimate repeatability, not all uncertainty. The learner should be able to explain the relationship, calculate a result and identify when the model is unsuitable.

### Engineering mathematics
mean=Σxi/n; sample s=sqrt(Σ(xi−mean)²/(n−1)); standard uncertainty of mean=s/√n for independent repeats.

### Worked example and reference result
Readings 9,10,11 V: mean 10 V, s=1 V, u=0.577 V.

### Interactive fixture contract
Change readings and sample count; display mean and spread; add separate calibration uncertainty.

Use the worked example as reset state and reference check. Show units, assumptions, accessible table output and prediction before revealing results in guided mode. Reject invalid inputs explicitly. This is a virtual experiment specification, not implemented software.

### Independent assessment (answer key restricted in assessment mode)
Task: Readings 4,5,6 A; compute mean and sample s.

Answer: 5 A; 1 A.

Rubric /10: method 3, substitution 2, result and units 3, interpretation and assumptions 2. Accept equivalent valid methods.

### Standards application
JCGM 100 candidate: identify Type A and Type B contributions; do not equate repeatability with accuracy. Record authorised edition, clause, jurisdiction, applicability and evidence before making compliance claims. Candidate references remain unverified.

### Release gates
- [ ] Independent mathematical and engineering review
- [ ] Verify source and applicable standards edition
- [ ] Implement fixture and benchmark against reference
- [ ] Add equipment visuals or accessible equivalent where applicable
- [ ] Review learner experience and assessment validity