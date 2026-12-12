# MEC-08 — Vibration

Baseline v0.11 | Starter teaching draft | Not reviewed or approved

## Learning outcome
Explain Vibration; predict, test and justify the result in the stated fixture.

## Core explanation
Vibration depends on mass, stiffness and damping.

## Worked investigation / embedded explainer specification
For k=100 N/m,m=1 kg find natural frequency 1.59 Hz.

Begin with a prediction, expose the relevant input as a control where meaningful, display the measured or calculated output with units, and compare with the prediction. For non-simulation topics use a data or decision exercise instead. Provide a text/table equivalent and a reset. The stated fixture is virtual; it is not an instruction to work on live equipment.

## Standards application
Candidate references: ASME V&V 10/20 (domain-specific); ISO 12100; ISO 20816 (vibration where applicable).

Select domain-specific verification or equipment safety guidance; compare benchmark evidence and model envelope. These are discovery references, not confirmed clause citations. Record the applicable edition, jurisdiction, clause, authorised source, requirement, evidence and conclusion before publishing a compliance exercise. If no normative requirement applies to the underlying theory, explain that distinction.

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

## Expanded teaching draft — v0.17

### Principle and engineering interpretation
An undamped single-degree oscillator has natural angular frequency sqrt(k/m).

### Worked reference case
k=100 N/m,m=1 kg gives 10 rad/s or 1.592 Hz.

### Interactive experiment specification
Vary mass and stiffness; plot free response; distinguish damping and forced resonance. Include prediction, reset, accessible numerical table and exportable inputs/results.

### Independent assessment and answer key (author draft)
m=4 kg gives 0.796 Hz; actual machinery requires more detailed modal data. Require the learner to show reasoning and identify assumptions before revealing the answer.

### Assurance and standards
Candidate references: ASME V&V 10/20 (domain-specific); ISO 12100; ISO 20816 (vibration where applicable). Verify applicability and edition before normative claims. Synthetic teaching cases only; no independent verification or implementation.
