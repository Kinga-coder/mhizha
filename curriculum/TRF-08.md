# TRF-08 — Cooling and insulation

Baseline v0.11 | Starter teaching draft | Not reviewed or approved

## Learning outcome
Explain Cooling and insulation; predict, test and justify the result in the stated fixture.

## Core explanation
Thermal limits depend on losses, cooling and insulation system.

## Worked investigation / embedded explainer specification
Step load in lumped thermal model; observe delayed temperature rise.

Begin with a prediction, expose the relevant input as a control where meaningful, display the measured or calculated output with units, and compare with the prediction. For non-simulation topics use a data or decision exercise instead. Provide a text/table equivalent and a reset. The stated fixture is virtual; it is not an instruction to work on live equipment.

## Standards application
Candidate references: IEC 60076 series.

Identify applicable transformer rating/test/cooling requirements; compare nameplate and test evidence. These are discovery references, not confirmed clause citations. Record the applicable edition, jurisdiction, clause, authorised source, requirement, evidence and conclusion before publishing a compliance exercise. If no normative requirement applies to the underlying theory, explain that distinction.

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
Transformer temperature responds gradually to losses and cooling; insulation ageing depends on temperature history. Explain the physical mechanism, predict the result and distinguish model assumptions from equipment behaviour.

### Engineering mathematics
Lumped Cth dθ/dt=P−θ/Rth; θ(t)=PRth(1−exp(−t/(Rth Cth))) for zero initial rise.

### Worked example and reference result
500 W,Rth=0.1 K/W,Cth=10000 J/K: final rise 50 K, time constant 1000 s, rise at τ=31.61 K.

### Interactive fixture contract
Step losses; plot temperature rise; change cooling resistance; show single-node limitations and ambient separately.

Use the worked case as reset and reference fixture. Show input units, output units, assumptions, prediction prompt and accessible table alternative. Reject nonphysical inputs; distinguish unsupported behaviour from zero. Virtual only.

### Independent assessment (answer key restricted in assessment mode)
Task: Double losses at unchanged Rth; find final rise.

Answer: 100 K; real cooling and material limits may invalidate linear model.

Rubric /10: method 3, substitution or reasoning 2, result and units 3, interpretation and assumptions 2. Accept equivalent valid methods.

### Equipment and standards application
IEC 60076-7 candidate oil-immersed loading guidance; not a hot-spot or life certification. Record authorised edition, clause, jurisdiction, applicability and evidence before asserting compliance. Candidate references are unverified.

### Release gates
- [ ] Independent mathematical and engineering review
- [ ] Verify source and applicable standards edition
- [ ] Implement fixture and benchmark against reference
- [ ] Add equipment visuals or accessible equivalent
- [ ] Review learner experience and assessment validity