# PLC-01 — PLC hardware and I/O

Mhizha v0.16 | Expanded teaching draft | Unreviewed

## Learning outcome
Explain the governing principle, reproduce the reference case, investigate a changed condition and justify limitations.

## Concept and engineering principle
PLC inputs observe field states and outputs command actuators through appropriate interfaces; logical address is not physical voltage.

## Worked reference case
Virtual I0=start, I1=stop healthy, Q0=contactor command; for combinational Q0=I0 AND I1, inputs 1,0 yield 0.

## Interactive laboratory specification
Toggle inputs; show terminal map, input image and output image; flag unmapped addresses. Begin with a prediction; expose inputs with units, show output and intermediate states, provide reset and accessible tabular equivalent. Record model revision and input values. All scenarios are virtual.

## Independent assessment and answer key
Use the following changed case as a hidden-answer exercise; require calculation or state trace, interpretation and limitations.

Instructor reference answer: Inputs 1,1 yield 1; 0,1 yield 0.

Rubric: concept 20, method 25, result 25, interpretation 20, evidence and limitations 10. Safety-critical errors block acceptance.

## Model boundaries and misconception feedback
Ordinary PLC output is not a safety-rated isolation device.

## Standards application
Candidate references: IEC 61131-3; IEC 61131-2; IEC 61508/62061; IEC 62443 (as applicable).

Identify language semantics and hardware requirements; distinguish ordinary control from safety-rated functions. These are discovery references, not confirmed clause citations. Record the applicable edition, jurisdiction, clause, authorised source, requirement, evidence and conclusion before publishing a compliance exercise. If no normative requirement applies to the underlying theory, explain that distinction.

## Release gates
- [ ] Independent numerical or logical benchmark and source review
- [ ] Standards edition and applicability verification
- [ ] Implement simulation or data exercise and accessibility tests
- [ ] Expand teaching depth, equipment recognition and assessment bank
- [ ] Independent engineering and learner acceptance