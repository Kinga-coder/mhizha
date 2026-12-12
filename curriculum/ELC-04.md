# ELC-04 — Operational amplifiers

Baseline v0.11 | Starter teaching draft | Not reviewed or approved

## Learning outcome
Explain Operational amplifiers; predict, test and justify the result in the stated fixture.

## Core explanation
Negative feedback sets ideal op-amp closed-loop gain within limits.

## Worked investigation / embedded explainer specification
Inverting 10 kohm/100 kohm amplifier gives -10 gain; test clipping.

Begin with a prediction, expose the relevant input as a control where meaningful, display the measured or calculated output with units, and compare with the prediction. For non-simulation topics use a data or decision exercise instead. Provide a text/table equivalent and a reset. The stated fixture is virtual; it is not an instruction to work on live equipment.

## Standards application
Candidate references: IEC 60747; IEC 61010 (test equipment).

Compare component datasheet ratings and relevant test conditions; identify operating envelope. These are discovery references, not confirmed clause citations. Record the applicable edition, jurisdiction, clause, authorised source, requirement, evidence and conclusion before publishing a compliance exercise. If no normative requirement applies to the underlying theory, explain that distinction.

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

## Expanded teaching lesson — v0.13 (unreviewed)

### Concept and learning outcome
Negative feedback makes an op amp maintain approximately equal input voltages while operating within its linear range. Explain the physical mechanism, predict the result and distinguish model assumptions from equipment behaviour.

### Engineering mathematics
Vout=−Rf/Rin Vin; ideal input current zero; real output swing and bandwidth finite.

### Worked example and reference result
Rin=10 kΩ, Rf=100 kΩ, Vin=0.2 V: −2 V. With assumed ±5 V output limit, 0.8 V input clips at −5 V.

### Interactive fixture contract
Sweep input −1 to 1 V; plot output; toggle finite gain and clipping; compare ideal and nonideal.

Use the worked case as reset and reference fixture. Show input units, output units, assumptions, prediction prompt and accessible table alternative. Reject nonphysical inputs; distinguish unsupported behaviour from zero. Virtual only.

### Independent assessment (answer key restricted in assessment mode)
Task: Find output at −0.3 V.

Answer: +3 V if within linear output range.

Rubric /10: method 3, substitution or reasoning 2, result and units 3, interpretation and assumptions 2. Accept equivalent valid methods.

### Equipment and standards application
Recognise supply pins and feedback; consult manufacturer common-mode and swing limits; IEC 60747 candidate. Record authorised edition, clause, jurisdiction, applicability and evidence before asserting compliance. Candidate references are unverified.

### Release gates
- [ ] Independent mathematical and engineering review
- [ ] Verify source and applicable standards edition
- [ ] Implement fixture and benchmark against reference
- [ ] Add equipment visuals or accessible equivalent
- [ ] Review learner experience and assessment validity