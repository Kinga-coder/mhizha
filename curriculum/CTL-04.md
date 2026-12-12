# CTL-04 — PID tuning

Mhizha v0.16 | Expanded teaching draft | Unreviewed

## Learning outcome
Explain the governing principle, reproduce the reference case, investigate a changed condition and justify limitations.

## Concept and engineering principle
PID combines proportional, integral and derivative action; saturation can cause integral windup.

## Worked reference case
u=Kp e+Ki integral(e dt)+Kd de/dt; Kp=2, Ki=0.5, Kd=0, e=3 and integral=4 gives u=8.

## Interactive laboratory specification
Use first-order temperature plant with bounded heater; compare P and PI, with and without anti-windup; report overshoot and settling. Begin with a prediction; expose inputs with units, show output and intermediate states, provide reset and accessible tabular equivalent. Record model revision and input values. All scenarios are virtual.

## Independent assessment and answer key
Use the following changed case as a hidden-answer exercise; require calculation or state trace, interpretation and limitations.

Instructor reference answer: If integral grows to 10, unsaturated command becomes 11.

Rubric: concept 20, method 25, result 25, interpretation 20, evidence and limitations 10. Safety-critical errors block acceptance.

## Model boundaries and misconception feedback
Tuning depends on plant, sample time and actuator limits.

## Standards application
Candidate references: IEC 60751; IEC 60584; IEC 61511 (process safety where applicable).

Select sensor or control safety requirements as applicable; record range, uncertainty and failure behaviour. These are discovery references, not confirmed clause citations. Record the applicable edition, jurisdiction, clause, authorised source, requirement, evidence and conclusion before publishing a compliance exercise. If no normative requirement applies to the underlying theory, explain that distinction.

## Release gates
- [ ] Independent numerical or logical benchmark and source review
- [ ] Standards edition and applicability verification
- [ ] Implement simulation or data exercise and accessibility tests
- [ ] Expand teaching depth, equipment recognition and assessment bank
- [ ] Independent engineering and learner acceptance