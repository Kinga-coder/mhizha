# CTL-03 — Feedback and stability

Mhizha v0.16 | Expanded teaching draft | Unreviewed

## Learning outcome
Explain the governing principle, reproduce the reference case, investigate a changed condition and justify limitations.

## Concept and engineering principle
Feedback can reduce error but excessive gain with delay can destabilise a loop.

## Worked reference case
For discrete delayed model y[k+1]=y[k]-K y[k-1], characteristic z²-z+K=0; K=0.5 gives roots magnitude sqrt(0.5)=0.707.

## Interactive laboratory specification
Simulate from y[-1]=y[0]=1; sweep K from 0.1 to 1.5; plot response and poles. Begin with a prediction; expose inputs with units, show output and intermediate states, provide reset and accessible tabular equivalent. Record model revision and input values. All scenarios are virtual.

## Independent assessment and answer key
Use the following changed case as a hidden-answer exercise; require calculation or state trace, interpretation and limitations.

Instructor reference answer: K=1.2 gives magnitude 1.095, unstable.

Rubric: concept 20, method 25, result 25, interpretation 20, evidence and limitations 10. Safety-critical errors block acceptance.

## Model boundaries and misconception feedback
This is a synthetic discrete model, not a universal gain limit.

## Standards application
Candidate references: IEC 60751; IEC 60584; IEC 61511 (process safety where applicable).

Select sensor or control safety requirements as applicable; record range, uncertainty and failure behaviour. These are discovery references, not confirmed clause citations. Record the applicable edition, jurisdiction, clause, authorised source, requirement, evidence and conclusion before publishing a compliance exercise. If no normative requirement applies to the underlying theory, explain that distinction.

## Release gates
- [ ] Independent numerical or logical benchmark and source review
- [ ] Standards edition and applicability verification
- [ ] Implement simulation or data exercise and accessibility tests
- [ ] Expand teaching depth, equipment recognition and assessment bank
- [ ] Independent engineering and learner acceptance