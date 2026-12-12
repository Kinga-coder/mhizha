# CTL-08 — Control loop faults

Mhizha v0.16 | Expanded teaching draft | Unreviewed

## Learning outcome
Explain the governing principle, reproduce the reference case, investigate a changed condition and justify limitations.

## Concept and engineering principle
Residuals compare observed and predicted behaviour; different faults can produce similar residuals.

## Worked reference case
Predicted flow 10 L/s, measured 7 L/s gives residual -3 L/s; independent reference 10 L/s suggests sensor bias rather than actual low flow.

## Interactive laboratory specification
Inject stuck valve and biased sensor separately; compare command, position and independent flow. Begin with a prediction; expose inputs with units, show output and intermediate states, provide reset and accessible tabular equivalent. Record model revision and input values. All scenarios are virtual.

## Independent assessment and answer key
Use the following changed case as a hidden-answer exercise; require calculation or state trace, interpretation and limitations.

Instructor reference answer: If independent reference also reads 7 L/s, actual low flow is supported but cause remains uncertain.

Rubric: concept 20, method 25, result 25, interpretation 20, evidence and limitations 10. Safety-critical errors block acceptance.

## Model boundaries and misconception feedback
Do not infer unique root cause from one residual.

## Standards application
Candidate references: IEC 60751; IEC 60584; IEC 61511 (process safety where applicable).

Select sensor or control safety requirements as applicable; record range, uncertainty and failure behaviour. These are discovery references, not confirmed clause citations. Record the applicable edition, jurisdiction, clause, authorised source, requirement, evidence and conclusion before publishing a compliance exercise. If no normative requirement applies to the underlying theory, explain that distinction.

## Release gates
- [ ] Independent numerical or logical benchmark and source review
- [ ] Standards edition and applicability verification
- [ ] Implement simulation or data exercise and accessibility tests
- [ ] Expand teaching depth, equipment recognition and assessment bank
- [ ] Independent engineering and learner acceptance