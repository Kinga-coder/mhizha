# CTL-05 — Temperature pressure flow level sensors

Mhizha v0.16 | Expanded teaching draft | Unreviewed

## Learning outcome
Explain the governing principle, reproduce the reference case, investigate a changed condition and justify limitations.

## Concept and engineering principle
Sensors translate physical quantities into electrical signals; scaling and quality must be separated.

## Worked reference case
Linearised Pt100 near 0°C: R≈100(1+0.00385T); at 50°C R≈119.25 Ω.

## Interactive laboratory specification
Compare RTD resistance, 4–20 mA pressure and hydrostatic level signals; inject open circuit and bias. Begin with a prediction; expose inputs with units, show output and intermediate states, provide reset and accessible tabular equivalent. Record model revision and input values. All scenarios are virtual.

## Independent assessment and answer key
Use the following changed case as a hidden-answer exercise; require calculation or state trace, interpretation and limitations.

Instructor reference answer: At 100°C linear approximation gives 138.5 Ω.

Rubric: concept 20, method 25, result 25, interpretation 20, evidence and limitations 10. Safety-critical errors block acceptance.

## Model boundaries and misconception feedback
Use appropriate RTD polynomial and transmitter data for precision.

## Standards application
Candidate references: IEC 60751; IEC 60584; IEC 61511 (process safety where applicable).

Select sensor or control safety requirements as applicable; record range, uncertainty and failure behaviour. These are discovery references, not confirmed clause citations. Record the applicable edition, jurisdiction, clause, authorised source, requirement, evidence and conclusion before publishing a compliance exercise. If no normative requirement applies to the underlying theory, explain that distinction.

## Release gates
- [ ] Independent numerical or logical benchmark and source review
- [ ] Standards edition and applicability verification
- [ ] Implement simulation or data exercise and accessibility tests
- [ ] Expand teaching depth, equipment recognition and assessment bank
- [ ] Independent engineering and learner acceptance