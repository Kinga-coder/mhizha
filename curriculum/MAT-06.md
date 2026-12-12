# MAT-06 — Fourier and Laplace transforms

Baseline v0.12 | Starter teaching draft | Not reviewed or approved

## Learning outcome
Explain Fourier and Laplace transforms; predict, test and justify the result in the stated fixture.

## Core explanation
Fourier separates frequency components; Laplace transforms linear dynamics under stated initial conditions.

## Worked investigation / embedded explainer specification
Compare a sine and square wave spectrum; identify odd harmonics of ideal symmetric square wave.

Begin with a prediction, expose the relevant input as a control where meaningful, display the measured or calculated output with units, and compare with the prediction. For non-simulation topics use a data or decision exercise instead. Provide a text/table equivalent and a reset. The stated fixture is virtual; it is not an instruction to work on live equipment.

## Standards application
Candidate references: ISO 80000; JCGM 100 (uncertainty).

Identify quantity, unit and uncertainty conventions; document dimensional checks. These are discovery references, not confirmed clause citations. Record the applicable edition, jurisdiction, clause, authorised source, requirement, evidence and conclusion before publishing a compliance exercise. If no normative requirement applies to the underlying theory, explain that distinction.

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

## Expanded teaching lesson — v0.12 (unreviewed)

### Concept and learning outcome
Fourier analysis separates periodic signals into frequencies; Laplace transforms convert linear differential equations into algebraic expressions with initial conditions. The learner should be able to explain the relationship, calculate a result and identify when the model is unsuitable.

### Engineering mathematics
x(t)=Σ An cos(nωt+φn); L{exp(−at)}=1/(s+a), Re(s)>−a.

### Worked example and reference result
A 50 Hz sine plus 0.2 amplitude third harmonic has lines at 50 and 150 Hz; THD=20%.

### Interactive fixture contract
Vary harmonic amplitude and phase; plot waveform and coherent FFT; compare exponential decay transform.

Use the worked example as reset state and reference check. Show units, assumptions, accessible table output and prediction before revealing results in guided mode. Reject invalid inputs explicitly. This is a virtual experiment specification, not implemented software.

### Independent assessment (answer key restricted in assessment mode)
Task: Fundamental RMS 10 V and fifth harmonic RMS 1 V; find THD and harmonic frequency at 50 Hz.

Answer: 10%; 250 Hz.

Rubric /10: method 3, substitution 2, result and units 3, interpretation and assumptions 2. Accept equivalent valid methods.

### Standards application
IEC 61000 candidate measurement methods; distinguish ideal FFT from compliant measurement. Record authorised edition, clause, jurisdiction, applicability and evidence before making compliance claims. Candidate references remain unverified.

### Release gates
- [ ] Independent mathematical and engineering review
- [ ] Verify source and applicable standards edition
- [ ] Implement fixture and benchmark against reference
- [ ] Add equipment visuals or accessible equivalent where applicable
- [ ] Review learner experience and assessment validity