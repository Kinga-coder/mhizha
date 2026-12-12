# PLC-09 — Interlocks and fail safe states

Mhizha v0.16 | Expanded teaching draft | Unreviewed

## Learning outcome
Explain the governing principle, reproduce the reference case, investigate a changed condition and justify limitations.

## Concept and engineering principle
Fail-safe behaviour depends on hazard analysis and independent safety architecture; loss of signal must not silently preserve an unsafe command.

## Worked reference case
Virtual permissive Run=Demand AND SensorValid AND Healthy; loss of validity makes Run false.

## Interactive laboratory specification
Inject sensor loss and power loss; show command and restart inhibit until explicit reset and new demand. Begin with a prediction; expose inputs with units, show output and intermediate states, provide reset and accessible tabular equivalent. Record model revision and input values. All scenarios are virtual.

## Independent assessment and answer key
Use the following changed case as a hidden-answer exercise; require calculation or state trace, interpretation and limitations.

Instructor reference answer: Restoring sensor alone must not restart the virtual machine.

Rubric: concept 20, method 25, result 25, interpretation 20, evidence and limitations 10. Safety-critical errors block acceptance.

## Model boundaries and misconception feedback
No safety integrity or performance level claim from ordinary PLC logic.

## Standards application
Candidate references: IEC 61131-3; IEC 61131-2; IEC 61508/62061; IEC 62443 (as applicable).

Identify language semantics and hardware requirements; distinguish ordinary control from safety-rated functions. These are discovery references, not confirmed clause citations. Record the applicable edition, jurisdiction, clause, authorised source, requirement, evidence and conclusion before publishing a compliance exercise. If no normative requirement applies to the underlying theory, explain that distinction.

## Release gates
- [ ] Independent numerical or logical benchmark and source review
- [ ] Standards edition and applicability verification
- [ ] Implement simulation or data exercise and accessibility tests
- [ ] Expand teaching depth, equipment recognition and assessment bank
- [ ] Independent engineering and learner acceptance