# EVL-032 — Learning experience and instructional design

Revision 0.3 | Baseline v0.10 | 12 December 2026 | Draft for review
Owner: learning/product lead (unassigned). Reviewers: subject specialist, instructional designer, accessibility reviewer and representative learners. Parent: EVL-001; interfaces: EVL-002/008/010/012/014/023/031. No implementation or learning effectiveness claimed.

## 1. Experience contract

Learners may enter any topic directly, choose beginner, engineering or advanced depth, or open a quick refresher, free experiment or self-test. Prerequisites are contextual recommendations except for formal assessed credentials. Provide a short orientation, resume, search, optional goals and an accessible alternative to graphical interaction. Never require streaks or public rankings. Celebrate demonstrated skills and improvement, not time spent. Offer optional reminders and spaced retrieval with opt-out. Avoid punitive language and disclose limitations of simulations.

## 2. Instructional sequence

For each concept: state a measurable objective; introduce a real-world problem; show equipment and terminals; explain intuitively; offer a prediction; construct or manipulate a model; measure and calculate; explain the outcome; diagnose a misconception; practise independently on a different scenario; reflect and recommend revision. Guided prediction may be mandatory only in designated activities; other modes allow immediate exploration. Fade scaffolding as competence improves. Hints progress from conceptual cue to method to worked solution; formal assessments follow their own resource policies. Use reviewed photographs, diagrams and physical consequences backed by the common validated engine. Include worked examples, accessible equations, data tables, units, assumptions and fidelity labels. No live-work authorization is implied.

## 3. Content and data contract

Each module has stable ID, revision, title, audience, depth, estimated duration, objective IDs, prerequisites, activity IDs, equipment/model versions, source/licence, misconceptions, feedback, accessible alternatives, assessment/rubric version, author, reviewer and publication state. Activity types: explanation, worked example, guided experiment, free experiment, calculation, recognition, diagnosis, retrieval, transfer and reflection. Store completion rules per activity. Learning progress is separate from formal grades and developer acceptance. Completion events are tenant-scoped and idempotent; preserve history across content revisions, flag material changes for revision. Competency evidence records objective, attempt, rubric, model version, result, assessor and date. No automatic certification from attendance. Offline personal practice reconciles events; formal examinations retain server authority. Recommendations must be explainable, optional and privacy-preserving.

## 4. Student progress

Show activity completion as completed required activities / required activities for the selected version and path. Optional work is separate. Show competency as not assessed, developing, demonstrated or revision recommended, with evidence and date. Do not convert activity percentages into mastery percentages. Certificates require approved credential rules. Support resume, reset practice without deleting formal records, personal portfolio and revision suggestions. Institutional visibility follows membership and role policies; personal activity outside the institution is private by default.

## 5. Module acceptance record (instantiate per module)

Module ID / revision / linked package / objective IDs / owner / reviewer / model and rubric revisions / learner cohort / evidence links / SHA / date / limitations / next action.

### Technical gate (link existing tracker criteria; do not double count)
- [ ] Validated model and stated fidelity, units and assumptions.
- [ ] Functional workflow, security and accessibility tests passed.
- [ ] Reproducible experiment and correct calculations.

### Learning gate (each requires evidence)
- [ ] Measurable objectives and audience/depth reviewed.
- [ ] Beginner explanation and contextual prerequisites reviewed.
- [ ] Equipment recognition and real-world relevance reviewed.
- [ ] Mathematics connected to observable behaviour.
- [ ] Interactive experiment and independent transfer exercise available.
- [ ] Misconceptions and graduated hints tested.
- [ ] Constructive feedback and recovery from mistakes tested.
- [ ] Competency assessment and rubric reviewed.
- [ ] Equivalent accessible interaction and content tested.
- [ ] Representative learner usability and outcome evidence reviewed.
- [ ] Founder learning record and independent instructional review completed.
- [ ] Blocking defects resolved and release decision recorded.

Status per gate: not started / partial / verified / accepted / reopened. Tick only with reviewer evidence. Inapplicable criteria require written justification and reviewer approval, excluded transparently from denominator. Technical acceptance does not imply learning acceptance. Controlled formative pilots may precede acceptance; general release requires both gates. Report per-module counts separately from platform tracker counts.

## 6. Pilot and measurement

Proposed formative sample: 5–8 representative learners per iteration including novices and accessibility needs; larger pilot 30–80 where feasible. These are planning assumptions, not statistical guarantees. Measure unassisted first experiment completion/time, task success, errors, baseline and post-test objective scores, independent transfer, delayed retention (e.g. 1–2 weeks), confidence and voluntary return. Use equivalent assessment forms and report sample size, missing data, prior experience and limitations. Proposed initial targets for review: 80% unassisted core task success, median first experiment within 10 minutes, no unresolved critical accessibility or safety defects; agree learning gain and transfer thresholds before pilot based on objectives and baseline. Do not claim causality from uncontrolled pre/post results. Obtain appropriate consent, minimise personal data, aggregate institutional analytics and restrict access. Founder feedback is additional evidence, not a substitute for representative learners.

## 7. First vertical slice

DC series circuit: identify source and resistor; predict current; draw and wire; measure with virtual ammeter; calculate Ohm's law; vary resistance; explain discrepancy or ideal assumptions; diagnose open circuit; independently solve a new series/parallel problem. Provide beginner, refresher and free modes, accessible connectivity table and separate competency evidence. Apply the module checklist before release. Next slices AC impedance, resonance/harmonics, transformer fundamentals and PLC basics as validated models become available.

## 8. Governance

LXP-001–005 are platform-level packages in EVL-014. EVL-008 will define curriculum inventory and objective taxonomy; EVL-010/031 assessment policy; EVL-012 interface patterns; EVL-023 detailed accessibility. Changes to models, content, rubrics or UI require impact analysis and reopen affected acceptance records. AI-generated explanations and questions require subject and instructional review before publication. No separate physics engine for learning. Maintain improvement backlog with severity, evidence, owner and retest. Draft status is not acceptance.


## v0.8 — Interactive Engineering Explainers (IEE)
Use a short explanation, one focused manipulable model, observable output, optional prediction, equation and assumptions, reflection prompt and optional Open in Laboratory. Examples: Ohm law, induction, phase, harmonics, transformer ratio, motor slip, relay curve, PLC scan, PID, PV and cable heating. Choose interaction only when it improves learning; static alternatives remain available. Avoid autoplay, forced prediction outside guided mode, or visual effects that imply unsupported physics.
Per-explainer acceptance record (separate from platform tracker): objective and misconception reviewed; shared versioned model and reference tests; valid parameter bounds and units; outputs and assumptions clear; keyboard and screen-reader equivalent; reduced motion and low bandwidth; lab handoff reproduces results; representative learner demonstrates intended concept; founder feedback and reviewer evidence recorded. Each criterion is individually ticked only with evidence. Record ID, revision, owner, reviewer, test artifact, status and date. Retest after model/content changes.


## v0.8 coordinated baseline

All 33 controlled documents are drafted; approval and implementation remain separate. EVL-033 defines original research workflows, reproducibility, custom models, uncertainty and isolated computation. Fundamental knowledge is not a research paywall. Research pricing is conditional on demonstrated capabilities and measured compute costs. See DOCUMENT_REGISTER.md and START_PLAN.md.

## v0.9 coordinated amendment

Module production register and per-module learning acceptance governed by EVL-035.


## v0.10 curriculum and standards integration
The 191 module IDs are retained. See CURRICULUM_REGISTER.csv, curriculum/ and STANDARDS_REGISTER.md. Each module has a topic-specific starter explanation and investigation, not a complete reviewed lesson. Standards application is a distinct acceptance gate: edition, jurisdiction, scope, authorised source, evidence and conclusion must be recorded. No unsupported compliance claim. Track authored, expanded, source reviewed, engineering verified, implemented, learner tested and accepted separately.

## v0.18 — controlling practical engineering amendment

PRA-05–09 are mandatory learning and accessibility gates. Every applicable lesson must include practical transfer and independent competency assessment.


## v0.19 — engineering literacy and mobile access
Require bidirectional recognition, technical vocabulary, instrument operation and independent practical assessment; mobile core workflow parity.


## v0.20 — Contextual learning amendment
Apply CTX-01–05 in ENGINEERING_LITERACY_MOBILE.md as controlling requirements. Embed equipment, symbols, language and instruments within sequenced lessons; library access alone does not satisfy learning or acceptance. Audit and tracker mapping pending; no implementation claimed.


## v0.21 — Contextual tools, workmanship and safety
Apply TLS-01–02 and SAF-P01–05 in TOOLS_WORKMANSHIP_SAFETY.md as controlling requirements. Embed risk-proportionate safety and tool competence in lessons and practical assessments; safety-critical failures block competency acceptance. Audit and tracker mapping pending; no implementation or independent review claimed.


## v0.22 — Physical causality and explanatory completeness
CAU-01: Before introducing a controllable engineering variable, explain its physical meaning, units, real-world causes, how it is measured or inferred, what actions influence it and limitations. Do not assume prerequisite knowledge; provide contextual explanation.
CAU-02: Practical experiments must preferentially expose realistic actions and conditions (e.g. connection quality, contamination, load, geometry, material) and derive engineering variables through validated models or explicitly labelled illustrative assumptions. Direct parameter sliders remain available for theoretical sensitivity studies, clearly distinguished from physical actions.
CAU-03: Teach action → physical mechanism → parameter → equation/model → observable measurement → consequence → prevention/diagnosis. Explain confounders and uncertainty; no unsupported quantitative mapping from workmanship to resistance or torque. Use manufacturer data and independent verification where required.
CAU-04: Assess causal reasoning, prediction, measurement and corrective decisions, not only numerical substitution. Audit all applicable lessons and first DC/PV workshops for explanatory gaps. No new acceptance counts or implementation claims.
Example: contact resistance lesson introduces microscopic contact spots, pressure, oxidation, crimp compatibility and damage; uses hypothetical measured resistance cases to calculate I²R and voltage drop, not invented torque-to-resistance law. Temperature requires thermal model. Actual work requires appropriate isolation and supervision.



## v0.23 — Universal real-world fidelity
Apply RWF-01–08 in REAL_WORLD_FIDELITY.md to every module and lesson. Require recognisable equipment and authentic engineering context, linked representations, realistic actions and evidence of transfer; abstractions require justification. Mobile and independent review gates apply. Audit and tracker mapping pending; no implementation claimed.


## v0.24 — Curriculum balance
Apply BAL-01–07 in CURRICULUM_BALANCE.md. Require finite pathways, progressive depth, reusable knowledge, realistic workload and measured completion without compromising essential competence or safety. Audit and tracker mapping pending; no implementation claimed.


## v0.25 — Contextual knowledge links
Apply LINK-01–05 in CURRICULUM_BALANCE.md: canonical contextual links, progressive explanations, preserved learning state, prerequisite and assessment controls, mobile/offline access and link validation. Audit and implementation pending.
