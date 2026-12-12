# DRV-06 — Braking and regeneration

Baseline v0.11 | Starter teaching draft | Not reviewed or approved

## Learning outcome
Explain Braking and regeneration; predict, test and justify the result in the stated fixture.

## Core explanation
Regeneration returns energy when mechanical power reverses; braking resistor dissipates it.

## Worked investigation / embedded explainer specification
Calculate kinetic energy of inertia 2 kg m2 at 100 rad/s: 10 kJ.

Begin with a prediction, expose the relevant input as a control where meaningful, display the measured or calculated output with units, and compare with the prediction. For non-simulation topics use a data or decision exercise instead. Provide a text/table equivalent and a reset. The stated fixture is virtual; it is not an instruction to work on live equipment.

## Standards application
Candidate references: IEC 61800 series; IEC 62477-1.

Identify drive ratings, EMC and safety requirements; distinguish model results from conformity tests. These are discovery references, not confirmed clause citations. Record the applicable edition, jurisdiction, clause, authorised source, requirement, evidence and conclusion before publishing a compliance exercise. If no normative requirement applies to the underlying theory, explain that distinction.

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


## v0.15 expanded teaching draft

### Concept and engineering model
Deceleration releases rotational kinetic energy; regeneration requires a suitable energy path.

### Worked reference case
J=2 kg m², speed falls from 100 to 50 rad/s: released energy 0.5J(100²−50²)=7500 J.

### Interactive fixture contract
Sweep final speed and show energy balance; distinguish resistor dissipation from returned energy. Provide reset, keyboard controls, units and accessible text/table output. Compare with reference case before release.

### Equipment and misconceptions
Identify braking resistor and regenerative front end; not every drive regenerates.

### Standards exercise
Identify drive ratings, EMC and safety requirements; distinguish model results from conformity tests. Candidate references: IEC 61800 series; IEC 62477-1. Identify edition, jurisdiction, authorised requirement and evidence; otherwise record indeterminate.

### Independent assessment and answer key
Stopping from 100 rad/s releases 10 kJ before losses. Require reasoning, units and limitations; hide answer until submission.

### Release status
Draft only; independent verification, simulation, illustrations, detailed derivations and standards review pending.