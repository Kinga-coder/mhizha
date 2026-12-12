# ELC-01 — Diodes

Baseline v0.11 | Starter teaching draft | Not reviewed or approved

## Learning outcome
Explain Diodes; predict, test and justify the result in the stated fixture.

## Core explanation
Diode conducts asymmetrically; ideal and exponential models differ.

## Worked investigation / embedded explainer specification
Sweep forward/reverse voltage with current limiting; compare model curves.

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
A diode conducts asymmetrically; the junction current rises exponentially with forward bias, while reverse leakage and breakdown require separate models. Explain the physical mechanism, predict the result and distinguish model assumptions from equipment behaviour.

### Engineering mathematics
I=Is(exp(Vd/(n VT))-1); for a constant-drop approximation I=(Vs-Vd)/R.

### Worked example and reference result
5 V source, 1 kΩ resistor, assumed 0.7 V forward drop: 4.3 mA, diode power 3.01 mW.

### Interactive fixture contract
Sweep source from -5 to 5 V with series resistor; compare constant-drop and exponential models; plot current and power. Do not extrapolate beyond rated reverse voltage.

Use the worked case as reset and reference fixture. Show input units, output units, assumptions, prediction prompt and accessible table alternative. Reject nonphysical inputs; distinguish unsupported behaviour from zero. Virtual only.

### Independent assessment (answer key restricted in assessment mode)
Task: At 3 V with the same resistor and drop, find current.

Answer: 2.3 mA; constant drop is an approximation, not a universal threshold.

Rubric /10: method 3, substitution or reasoning 2, result and units 3, interpretation and assumptions 2. Accept equivalent valid methods.

### Equipment and standards application
Recognise cathode band and datasheet reverse voltage/current ratings; IEC 60747 candidate device family. Record authorised edition, clause, jurisdiction, applicability and evidence before asserting compliance. Candidate references are unverified.

### Release gates
- [ ] Independent mathematical and engineering review
- [ ] Verify source and applicable standards edition
- [ ] Implement fixture and benchmark against reference
- [ ] Add equipment visuals or accessible equivalent
- [ ] Review learner experience and assessment validity