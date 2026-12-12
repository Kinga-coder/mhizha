# Mhizha commencement plan — v0.9
12 December 2026 | Proposed for founder approval

## Decisions before spending
Approve electrical-first scope, free pilot, working name, ownership/legal structure (open), cash ceiling, team availability, reviewer appointments and pilot institution outreach. Candidate stack React/TypeScript, Python/FastAPI, PostgreSQL, browser DC/AC and isolated server workers; confirm via spikes and license review. Engineering Teal palette is a candidate, not approved brand. Research paid tier deferred until EVL-033 gates. Do not commit to all 33 documents being implementation-ready today.

## Team and budget
Founder: product owner and first learner, proposed 10–15 h/week. One full-time senior full-stack/core developer; part-time numerical/electrical reviewer 4–6 h/week, electrician 3–4 h/week, learning/content designer 10–20 h/week, security/accessibility review at gates. Roles can overlap except independent review of own work. Indicative 90-day cash envelope $15–30k excluding founder time, subject to quotes and local rates; illustrative allocation development 55%, specialist review 20%, content/design 15%, hosting/tools/contingency 10%. If funding or staffing is lower, reduce scope and extend schedule, not assurance.

## Dependency-ordered 13-week plan
| Week | Deliverable | Tracker links | Exit evidence |
|---|---|---|---|
| 1 | Approve charter, owners, budget; create repo and issues; ADR and license inventory | P0-001, DOC-001, P0-008 | Signed decisions and backlog |
| 2 | Graph/units contract, tenancy/IAM threat model, design tokens and clickable learning/editor prototype | P0-002/003/006/007, DES-001, ASM-001/003/004 | Reviewed contracts and prototype tasks |
| 3–4 | CI, typed graph, persistence isolation spike, DC reference tests, first explainer prototype | P0-004/005, CORE-001, TEN-001, SIM-001, LXP-001 | Analytical cases and negative tenant tests; gate A |
| 5–6 | Circuit editor, DC solve, meter, notebook and first complete lesson | EDT-001, SIM-001, MAT-001, INS-001, LRN-001 | Draw → solve → measure → calculate → explain |
| 7–8 | Basic AC phasors, accessible controls, reusable explainers, personal progress | SIM-002, ACC-001, IEE-001/002, LXP-002/003 | Reference comparison and keyboard tasks |
| 9–10 | Sandbox, self-assessment, practice rubric, save/reopen and offline public learning | EXP-001, ASM-005/006/007/008, OFF-001 | Equivalent solutions, sync and isolation evidence |
| 11–12 | Harden 10–15 candidate labs, 15–20 candidate component types only if validated; pilot onboarding | OPS-001, LXP-004/005, DES-002 | Independent engineering and learning review |
| 13 | Pilot readiness decision, small learner trial if approved | OPS-001, LXP-004 | Gate B: evidence, defects, go/no-go |

Schedule is a target, not a claim that every listed package is accepted by its week. Follow actual tracker dependencies; spikes may precede acceptance but no dependent production release bypasses gates. Institutional high-stakes exams, advanced PLC, power systems, research runtime, 3D and payments are outside first slice. Keep their contracts extensible.

## First vertical slice: Ohm's law and resistor circuit
Student opens topic directly, changes voltage/resistance in embedded explainer, predicts current, opens same model in lab, draws source/resistor/meter, solves, compares calculation and measurement, saves, completes independent transfer question and receives constructive feedback. Ideal 12 V / 10 Ω = 1.2 A and 14.4 W; double R gives 0.6 A. Explicit ideal model limitations. Test zero voltage, open circuit, invalid resistance, disconnected meter, singular graph, units, undo, keyboard-only construction, accessible results, tenant separation, resume and progress state. Distinguish activity completion from demonstrated competency. No live wiring authorisation.

## Gates and cadence
Gate A (week 4): approved core contracts, reference DC accuracy, tenant design and prototype usability; stop/replan if failed. Gate B (week 13): no critical security/physics/accessibility blockers, reproducible builds, validated model passports, reviewed learning outcomes, restore test and pilot consent. Pilot target 30–80 learners and 2–3 lecturers only if partners and readiness permit; begin smaller if necessary. Measure time to first experiment, task success, baseline/post/retention and transfer, confidence and defects; targets set after baseline. Weekly sprint demo, issue review and budget report; fortnightly founder learning; independent PR review; monthly baseline reconciliation. Never tick criteria without evidence.

## First five working days
Day 1 approve scope/budget and assign owners. Day 2 repository, issue templates, branch protections and CI skeleton. Day 3 review graph/units and tenant contracts. Day 4 clickable learning/editor prototype and analytical benchmark fixtures. Day 5 review decisions, risks and next sprint; record evidence in EVL-014. No production implementation before applicable contracts are approved.

## v0.9 superseding staffing and commencement assumptions
No engineering team currently exists. Founder and AI-assisted drafting/spikes only until technical capacity is confirmed. Do not assume full-time developer or reviewer availability. Week 1: repository, records, issue templates, curriculum inventory and reference benchmark design; recruit targeted reviewers. Run content authoring alongside prototype development. Re-estimate 90-day schedule after capacity and review quotations; no budget commitment. Public pilot blocked until appropriate independent review and security/accessibility gates. Implement live reporting before feature expansion; manual status snapshots until automation works.


## v0.10 update
191 topic-specific starter drafts added in curriculum/; all original IDs retained. Standards candidate mapping and application register added. No full module acceptance or standards edition verification claimed. Next: expand and independently check DC-01–DC-10 and MAT prerequisites, then proceed by curriculum dependency. Update register and evidence with every change.