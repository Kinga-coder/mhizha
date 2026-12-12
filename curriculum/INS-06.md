# INS-06 — Calibration and uncertainty

Baseline v0.11 | Starter teaching draft | Not reviewed or approved

## Learning outcome
Explain Calibration and uncertainty; predict, test and justify the result in the stated fixture.

## Core explanation
Calibration compares indication to reference; uncertainty remains after correction.

## Worked investigation / embedded explainer specification
Reference 10 V, reading 10.2 V; determine +0.2 V indication error.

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
Calibration compares indication with a reference; correction and uncertainty are distinct from error. Explain the physical mechanism, predict the result and distinguish model assumptions from equipment behaviour.

### Engineering mathematics
Error=indication−reference; correction=−error; independent standard uncertainties combine by root sum of squares.

### Worked example and reference result
10 V reference, 10.2 V indication: +0.2 V error, −0.2 V correction; uncertainties 0.03 and 0.04 V combine to 0.05 V.

### Interactive fixture contract
Generate synthetic repeated readings; compute mean, error and uncertainty; show traceability record.

Use the worked case as reset and reference fixture. Show input units, output units, assumptions, prediction prompt and accessible table alternative. Reject nonphysical inputs; distinguish unsupported behaviour from zero. Virtual only.

### Independent assessment (answer key restricted in assessment mode)
Task: For 5.1 V indication against 5 V, find correction.

Answer: −0.1 V; correction does not eliminate uncertainty.

Rubric /10: method 3, substitution or reasoning 2, result and units 3, interpretation and assumptions 2. Accept equivalent valid methods.

### Equipment and standards application
JCGM 100 and ISO/IEC 17025 candidate uncertainty and calibration context; no accreditation claim. Record authorised edition, clause, jurisdiction, applicability and evidence before asserting compliance. Candidate references are unverified.

### Release gates
- [ ] Independent mathematical and engineering review
- [ ] Verify source and applicable standards edition
- [ ] Implement fixture and benchmark against reference
- [ ] Add equipment visuals or accessible equivalent
- [ ] Review learner experience and assessment validity