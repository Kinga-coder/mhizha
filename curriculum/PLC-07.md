# PLC-07 — Sequential function charts

Mhizha v0.16 | Expanded teaching draft | Unreviewed

## Learning outcome
Explain the governing principle, reproduce the reference case, investigate a changed condition and justify limitations.

## Concept and engineering principle
Sequential function charts represent active steps and transition conditions; timeouts prevent indefinite waiting from being hidden.

## Worked reference case
Fill→Mix on high level; Mix→Drain after 5 s; Drain→Idle on low level. If high level never arrives, a 10 s synthetic timeout enters Fault.

## Interactive laboratory specification
Step through virtual tank; inject missing sensor and show active step and timeout. Begin with a prediction; expose inputs with units, show output and intermediate states, provide reset and accessible tabular equivalent. Record model revision and input values. All scenarios are virtual.

## Independent assessment and answer key
Use the following changed case as a hidden-answer exercise; require calculation or state trace, interpretation and limitations.

Instructor reference answer: At 10 s without high level, enter Fault, not Mix.

Rubric: concept 20, method 25, result 25, interpretation 20, evidence and limitations 10. Safety-critical errors block acceptance.

## Model boundaries and misconception feedback
Safe outputs must be defined by hazard assessment; sequence is illustrative.

## Standards application
Candidate references: IEC 61131-3; IEC 61131-2; IEC 61508/62061; IEC 62443 (as applicable).

Identify language semantics and hardware requirements; distinguish ordinary control from safety-rated functions. These are discovery references, not confirmed clause citations. Record the applicable edition, jurisdiction, clause, authorised source, requirement, evidence and conclusion before publishing a compliance exercise. If no normative requirement applies to the underlying theory, explain that distinction.

## Release gates
- [ ] Independent numerical or logical benchmark and source review
- [ ] Standards edition and applicability verification
- [ ] Implement simulation or data exercise and accessibility tests
- [ ] Expand teaching depth, equipment recognition and assessment bank
- [ ] Independent engineering and learner acceptance