# ELC-06 — Digital logic

Baseline v0.11 | Starter teaching draft | Not reviewed or approved

## Learning outcome
Explain Digital logic; predict, test and justify the result in the stated fixture.

## Core explanation
Boolean logic maps discrete inputs to outputs.

## Worked investigation / embedded explainer specification
Construct AND, OR and NOT truth tables; test all input combinations.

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
Boolean gates map discrete inputs to outputs; real devices have voltage thresholds and propagation delay. Explain the physical mechanism, predict the result and distinguish model assumptions from equipment behaviour.

### Engineering mathematics
AND=A∧B; OR=A∨B; NOT=¬A; De Morgan ¬(A∧B)=¬A∨¬B.

### Worked example and reference result
For inputs 00,01,10,11: AND=0001, OR=0111, NAND=1110.

### Interactive fixture contract
Toggle all input combinations; construct NAND from AND and NOT; optional delay model shows transient glitches.

Use the worked case as reset and reference fixture. Show input units, output units, assumptions, prediction prompt and accessible table alternative. Reject nonphysical inputs; distinguish unsupported behaviour from zero. Virtual only.

### Independent assessment (answer key restricted in assessment mode)
Task: Evaluate NOT(A OR B) for A=0,B=1.

Answer: 0; NOR is high only when both inputs are low.

Rubric /10: method 3, substitution or reasoning 2, result and units 3, interpretation and assumptions 2. Accept equivalent valid methods.

### Equipment and standards application
Identify gate symbol and logic family; IEC 60617 candidate symbols; datasheet defines thresholds. Record authorised edition, clause, jurisdiction, applicability and evidence before asserting compliance. Candidate references are unverified.

### Release gates
- [ ] Independent mathematical and engineering review
- [ ] Verify source and applicable standards edition
- [ ] Implement fixture and benchmark against reference
- [ ] Add equipment visuals or accessible equivalent
- [ ] Review learner experience and assessment validity