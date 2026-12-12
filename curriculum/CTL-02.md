# CTL-02 — Transfer functions

Mhizha v0.16 | Expanded teaching draft | Unreviewed

## Learning outcome
Explain the governing principle, reproduce the reference case, investigate a changed condition and justify limitations.

## Concept and engineering principle
Transfer functions relate input and output in Laplace domain under zero initial conditions.

## Worked reference case
G(s)=2/(5s+1); DC gain 2, pole -0.2 s⁻¹; unit step at 5 s gives 1.264.

## Interactive laboratory specification
Sweep τ and compare step and frequency response. Begin with a prediction; expose inputs with units, show output and intermediate states, provide reset and accessible tabular equivalent. Record model revision and input values. All scenarios are virtual.

## Independent assessment and answer key
Use the following changed case as a hidden-answer exercise; require calculation or state trace, interpretation and limitations.

Instructor reference answer: τ=10 s gives pole -0.1 s⁻¹ and y(5)=0.787.

Rubric: concept 20, method 25, result 25, interpretation 20, evidence and limitations 10. Safety-critical errors block acceptance.

## Model boundaries and misconception feedback
Nonlinear and time-varying systems need other representations.

## Standards application
Candidate references: IEC 60751; IEC 60584; IEC 61511 (process safety where applicable).

Select sensor or control safety requirements as applicable; record range, uncertainty and failure behaviour. These are discovery references, not confirmed clause citations. Record the applicable edition, jurisdiction, clause, authorised source, requirement, evidence and conclusion before publishing a compliance exercise. If no normative requirement applies to the underlying theory, explain that distinction.

## Release gates
- [ ] Independent numerical or logical benchmark and source review
- [ ] Standards edition and applicability verification
- [ ] Implement simulation or data exercise and accessibility tests
- [ ] Expand teaching depth, equipment recognition and assessment bank
- [ ] Independent engineering and learner acceptance