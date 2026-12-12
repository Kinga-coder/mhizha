# SAF-07 — Reliability

Mhizha v0.16 | Expanded teaching draft | Unreviewed

## Learning outcome
Explain the governing principle, reproduce the reference case, investigate a changed condition and justify limitations.

## Concept and engineering principle
Reliability is survival probability; constant hazard gives exponential survival.

## Worked reference case
R(t)=exp(-λt); λ=0.001/h, t=100 h gives 0.90484; failure probability 0.09516.

## Interactive laboratory specification
Plot survival and compare hazard rates; distinguish reliability from availability. Begin with a prediction; expose inputs with units, show output and intermediate states, provide reset and accessible tabular equivalent. Record model revision and input values. All scenarios are virtual.

## Independent assessment and answer key
Use the following changed case as a hidden-answer exercise; require calculation or state trace, interpretation and limitations.

Instructor reference answer: At 200 h R=0.81873.

Rubric: concept 20, method 25, result 25, interpretation 20, evidence and limitations 10. Safety-critical errors block acceptance.

## Model boundaries and misconception feedback
Constant hazard excludes ageing and repair; validate distribution against data.

## Standards application
Candidate references: IEC 60364; EN 50110 (where adopted); IEEE 1584; NFPA 70E; ISO 31000; local law.

Identify jurisdiction, authorised procedure and applicable safety standard; assess evidence without authorising live work. These are discovery references, not confirmed clause citations. Record the applicable edition, jurisdiction, clause, authorised source, requirement, evidence and conclusion before publishing a compliance exercise. If no normative requirement applies to the underlying theory, explain that distinction.

## Release gates
- [ ] Independent numerical or logical benchmark and source review
- [ ] Standards edition and applicability verification
- [ ] Implement simulation or data exercise and accessibility tests
- [ ] Expand teaching depth, equipment recognition and assessment bank
- [ ] Independent engineering and learner acceptance