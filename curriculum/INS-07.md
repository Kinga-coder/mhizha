# INS-07 — Insulation testing

Baseline v0.11 | Starter teaching draft | Not reviewed or approved

## Learning outcome
Explain Insulation testing; predict, test and justify the result in the stated fixture.

## Core explanation
Insulation resistance testing applies specified DC test conditions to isolated equipment.

## Worked investigation / embedded explainer specification
Virtual leakage 1 uA at 500 V implies 500 Mohm; discuss limits and discharge.

Begin with a prediction, expose the relevant input as a control where meaningful, display the measured or calculated output with units, and compare with the prediction. For non-simulation topics use a data or decision exercise instead. Provide a text/table equivalent and a reset. The stated fixture is virtual; it is not an instruction to work on live equipment.

## Standards application
Candidate references: IEC 61010; IEC 61869; IEC 61557; IEC 61000-4-30 (select by instrument).

Select instrument category, range, uncertainty and applicable measurement method; no live test instruction. These are discovery references, not confirmed clause citations. Record the applicable edition, jurisdiction, clause, authorised source, requirement, evidence and conclusion before publishing a compliance exercise. If no normative requirement applies to the underlying theory, explain that distinction.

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
Insulation resistance estimates leakage under specified test conditions; capacitance, temperature and absorption affect readings. Explain the physical mechanism, predict the result and distinguish model assumptions from equipment behaviour.

### Engineering mathematics
R=V/I for steady resistive leakage; stored energy=½CV².

### Worked example and reference result
Virtual 500 V and 1 µA steady leakage: 500 MΩ; 1 µF at 500 V stores 0.125 J.

### Interactive fixture contract
Simulate leakage plus capacitance; display time-dependent current and residual charge; no physical test procedure.

Use the worked case as reset and reference fixture. Show input units, output units, assumptions, prediction prompt and accessible table alternative. Reject nonphysical inputs; distinguish unsupported behaviour from zero. Virtual only.

### Independent assessment (answer key restricted in assessment mode)
Task: At same voltage and 2 µA steady leakage, calculate R.

Answer: 250 MΩ; no pass/fail without equipment-specific criteria.

Rubric /10: method 3, substitution or reasoning 2, result and units 3, interpretation and assumptions 2. Accept equivalent valid methods.

### Equipment and standards application
IEC 61557 and IEC 60364 candidate testing context; actual test voltage and discharge procedure require authorised guidance. Record authorised edition, clause, jurisdiction, applicability and evidence before asserting compliance. Candidate references are unverified.

### Release gates
- [ ] Independent mathematical and engineering review
- [ ] Verify source and applicable standards edition
- [ ] Implement fixture and benchmark against reference
- [ ] Add equipment visuals or accessible equivalent
- [ ] Review learner experience and assessment validity