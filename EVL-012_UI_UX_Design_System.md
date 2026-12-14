# EVL-012 — UI/UX Design System

Version 0.5 \| 12 December 2026 \| Concept specification for review \|
Parent EVL-001 v0.8; EVL-014 v0.8

Owner: product/design lead (unassigned). Approvers: founder,
accessibility reviewer, novice and practising-engineer usability
evidence. This is a design contract and wireframe brief, not a final
visual identity or tested prototype.

## 1. Experience principles

Professional engineering workspace, approachable learning. Five pillars
Learn, Experiment, Engineer, Assess, Research; navigation Learn,
Laboratory, Projects, Assess, Academy, Reference. Research and
professional modes within Laboratory/Projects, not duplicate tools.
Search equipment, concepts, equations and problems. No mandatory linear
journey. Beginner/engineering/advanced depth per topic, quick refresher
and just-in-time prerequisites. Predict before reveal only
guided/assessed when policy requires. Free experiment and professional
modes direct. No calculation without contextual consequence where
linked; standalone notebook also available. No compulsory gamification.
Planned features clearly labelled.

## 2. Information architecture

| Surface     | Primary task                    | Secondary actions                             |
|-------------|---------------------------------|-----------------------------------------------|
| Home        | Resume or search                | Topic cards, practice, recent projects        |
| Learn       | Understand a topic              | Refresher, equipment, calculation, experiment |
| Laboratory  | Draw, wire, simulate            | Instruments, notebook, diagnostics, tutor     |
| Projects    | Manage engineering work         | Revisions, import/export, sharing             |
| Assess      | Practice or assigned exam       | History, feedback, accommodations             |
| Academy     | Competency pathways             | Portfolio, credentials                        |
| Reference   | Find equations/models/standards | Assumptions, provenance, related labs         |
| Institution | Manage cohorts and assessments  | Authoring, grading, moderation, analytics     |

Tenant switcher always visible in authenticated shell; active workspace
text, not colour alone. Switching requires handling unsaved changes and
cancels stale requests. Personal work distinct from institutional. No
hidden cross-tenant search. Roles determine available actions, not
merely menu visibility; server enforces.

## 3. Proposed visual tokens

| Semantic token | Light | Dark |
|---|---|---|
| Canvas | #F8FAFC | #0F172A |
| Surface | #FFFFFF | #1E293B |
| Text | #0F172A | #F8FAFC |
| Muted text | #475569 | #94A3B8 |
| Primary action | #0F766E | #2DD4BF |
| Action foreground | #FFFFFF | #0F172A |
| Signal | #0E7490 | #22D3EE |
| Success | #15803D | #86EFAC |
| Warning text | #92400E | #FCD34D |
| Fault | #DC2626 | #FCA5A5 |
| Information/focus | #2563EB | #93C5FD |
| Border | #CBD5E1 | #334155 |

Engineering Teal candidate identity: brand #0D9488, navy #0F172A, cyan #22D3EE, graphite #1E293B. Brand and decorative colours are not automatically suitable for text. Amber #D97706 is decorative unless contrast verified. Test actual pairs, including focus, disabled, hover and selected states; target WCAG 2.2 AA. Inter candidate UI font, Source Sans 3 optional reading, JetBrains Mono code, accessible KaTeX/MathML, system fallbacks; verify licences. Base 16px, compact 14px, headings 20–28px, scalable rem; spacing 4/8/12/16/24/32, radius 4/8/12. Visible focus and 44px comfortable targets where feasible; WCAG minimum target rules apply. Charts use patterns/labels and tables; regional phase colours labelled. Theme, reduced motion, text size and locale persist. No final logo. Central semantic tokens, no arbitrary local colours.

## 4. Desktop laboratory wireframe

``` text
┌ Mhizha  Workspace: Personal ▾  Project / AC lab     Saved   Run  Stop ┐
│ Select | Place | Wire | Rotate | Undo | Measure | View | Commands │
├ Library 240px ─┬ Schematic / Physical / SLD ──────┬ Inspector 280px ┤
│ Search         │                                 │ Selected R1    │
│ Sources        │    Zoomable drawing canvas      │ Resistance     │
│ R / L / C      │    Explicit terminals and nets  │ Unit / source  │
│ Instruments    │                                 │ Model fidelity │
│ Component tree │                                 │ Context help   │
├────────────────┴─────────────────────────────────┴────────────────┤
│ Results | Waveforms | Notebook | Diagnostics | Tutor               │
│ Run status, values, assumptions, warnings, accessible data table   │
└───────────────────────────────────────────────────────────────────┘
```

Panels resizable/collapsible; canvas remains primary. Desktop 1280+
candidate full layout, tablet 768–1279 drawers and tabbed inspector,
mobile below 768 learning/reference/small experiments; exact breakpoints
validated by content and usability, not device names. Do not claim full
CAD on phone. Browser zoom/reflow and keyboard alternatives remain
available. Canvas grid optional; pan/zoom/fit, selection outline, snap
preview, wire routing, junction vs crossing distinction. Physical and
schematic views same graph; layout independent. Undo/redo commands and
autosave visible. Unsaved, saving, saved locally, synced, conflict and
offline states explicit. No silent repair.

## 5. Core interaction contract

| Action            | Pointer               | Keyboard/accessible alternative                                   |
|-------------------|-----------------------|-------------------------------------------------------------------|
| Place component   | Drag or click library | Search/select, Place command, coordinate or grid position         |
| Connect terminals | Click/drag endpoints  | Select source terminal, select target in tree, confirm            |
| Edit parameter    | Inspector             | Labelled form with unit and validation                            |
| Navigate          | Pan/zoom              | Focusable component/net tree, zoom controls, fit                  |
| Delete            | Selection action      | Delete command, undo; confirmation for destructive project action |
| Measure           | Attach probe          | Select quantity/terminal via structured form                      |
| Run/stop          | Toolbar               | Focusable commands and announced status                           |

Proposed shortcuts Ctrl/Cmd+Z undo, Shift+Ctrl/Cmd+Z redo, Escape
cancel, R rotate only when canvas focused; avoid browser/assistive
technology conflicts; remappable later. No keyboard trap. Component tree
and canvas invoke identical command API. Screen-reader names include
component ID, type, terminal and connection; live announcements concise
and not continuous waveform spam. Invalid connection explains why and
offers recovery; unsafe simulated wiring allowed only supported with
clear warnings. Error location linked to component. Run state
queued/running/succeeded/failed/cancelled; stale results labelled when
graph changes. Results show units, model version, fidelity, assumptions,
uncertainty and diagnostics.

## 6. Topic and notebook wireframes

``` text
Transformers                         Basic | Engineering | Advanced
[5-min refresher] [Start learning] [Explore equipment] [Open lab]
What it does  →  Physical terminals  →  Equivalent circuit
Equation and meaning | Worked example | Try changing a parameter
Related prerequisites (expand on demand) | Practice | Competency
```

Notebook supports free calculations and linked variables; show equation,
units, substitution, result, assumptions and source; distinguish typed
values from live bindings. Explicit recalculate, stale indicators,
symbolic and numerical modes, accessible math and export. Never silently
overwrite learner working. Instrument panels mimic real controls where
useful but provide accessible forms; range, loading, uncertainty and
incorrect use visible. Graphs have axes/units, cursor readout, zoom and
table alternative.

## 7. Assessment and institution wireframes

``` text
Assess / Personal practice
Topic ▾   Difficulty ▾   Duration ▾   Format ▾   Start
Recent attempts | Objective gaps | Recommended refreshers

Institution / Course / Assessment builder
Draft → Review → Publish → Assign → Grade → Moderate → Release
Question bank | Scenario | Rubric | Allowed tools | Accommodations
Preview as learner (no private data leakage) | Validate | Submit review

Formal attempt
Assessment title | Time remaining | Connection / save state
Task list | Shared laboratory canvas | Permitted notebook/instruments
Submit confirmation | Recovery guidance | No hidden answer feedback
```

Practice permits configurable hints, retakes and feedback; formal exam
policy controls tools, AI, timing and release. Accommodations extra
time/breaks and equivalent tasks; do not penalise assistive technology.
Timer announced at sensible intervals, not every second. Server
authoritative; local draft recovery with clear policy. Submit shows
immutable receipt, time and status; retries idempotent. Grading
interface shows rubric, evidence, alternative valid designs, unsupported
cases for review, reasoned overrides and moderation. Student sees
released grade only. Cohort analytics scoped and privacy-aware.
Credentials clearly state issuer and scope, no accreditation claim.

## 8. Accessibility and inclusive design acceptance

Target WCAG 2.2 AA, not claimed compliance. Test keyboard-only complete
first circuit and exam, screen reader component tree, focus
order/return, accessible math, chart tables, 200% text zoom and
applicable reflow, contrast, reduced motion, captions/transcripts, error
identification, no colour-only cues, alternatives to drag. Automated axe
or equivalent candidate plus manual testing with representative users.
Record exceptions, severity, remediation and reviewer. Low bandwidth:
lightweight 2D first, lazy assets, downloadable modules, local autosave
within parent target; offline eligibility and confidential restrictions
visible. Locale strings externalised, SI internal, display units
explicit; regional profile version preserved. No silent changes to
engineering assumptions.

## 9. Design deliverables and usability gates

| Prototype            | Acceptance evidence                                          |
|----------------------|--------------------------------------------------------------|
| Home/topic/refresher | User enters any topic without prerequisite lock              |
| First circuit        | Place, connect, run, measure, calculate, save/reopen         |
| Invalid wiring       | Diagnostic and recovery without silent repair                |
| Physical view        | Same terminal graph and clear equipment recognition          |
| Notebook             | Standalone and linked calculation, stale state               |
| PLC                  | Ladder/ST concept, I/O monitoring and fault state            |
| Tenant switch        | No stale private data; unsaved-work handling                 |
| Offline conflict     | Both revisions preserved, understandable resolution          |
| Personal practice    | Select topic/difficulty, feedback and revision               |
| Lecturer/exam        | Author, review, assign, accessible attempt, submit, moderate |

Proposed usability target from parent: 4 of 5 representative users
complete first circuit unaided within 10 minutes; include novice and
practising engineer, accessibility participants, record task
success/time/errors and revise. Test ordinary laptop, throttled network,
supported browsers, light/dark and responsive widths. Create clickable
Figma or equivalent prototype, token library, component states
(default/hover/focus/disabled/loading/error/empty/offline), interaction
specs and annotated screenshots before full implementation. No actual
prototype or user testing completed here. Trace P0-003.01–04, P0-007,
ASM-004, ACC-001, LOC-001, OFF-001. Founder approval and accessibility
review pending.

## 10. Cross-surface prototype acceptance

Prototype personal and institutional workspace switching, accessible circuit creation and wiring, progressive topic entry, independent notebook, harmonics/instruments, PLC editor, self-assessment, lecturer authoring, exam recovery, grading/moderation and competency feedback. Demonstrate keyboard and screen-reader alternatives, accessible equations and charts, low-bandwidth layouts, offline/conflict states and regional formatting. Show active tenant and role, permitted exam tools, remaining time and save/submission status without relying on colour. Hide prohibited assistance and answer keys; server enforcement is required independently of UI. Record each prototype against P0-003, P0-007 and ASM-004; design approval requires representative usability evidence, not screenshots alone.

## Controlled baseline and synchronisation

Baseline Mhizha v0.6 (12 December 2026), proposed for approval. The six current specifications and DOCUMENT_REGISTER.md form one release set. Earlier v0.1–v0.4 product drafts and earlier specialist drafts are historical inputs, not active instructions. EVL-001 owns product scope; EVL-002 owns architecture; EVL-003 owns governance; EVL-012 owns experience requirements; EVL-014 owns implementation status. Detailed future specifications refine these contracts without silently overriding them. Conflicts block affected work until resolved by an approved change/ADR. No draft implies implementation or independent acceptance.

Shared invariants: five pillars Learn, Experiment, Engineer, Assess, Research; one canonical versioned engineering graph and units contract; personal and institutional tenant isolation from first persisted user data; accessible core workflows (WCAG 2.2 AA target); low-bandwidth and offline practice with confidential data restricted; internationalisation; independent model validation; practical and self-assessment using common solvers; formal exam answers and grading server-authoritative; equivalent solutions and partial credit; founder learning every fortnight; modular, documented code and evidence-based acceptance. Free pilot and future funding/commercial structure remain separate decisions. All technology choices and numerical targets remain proposed until reviewed.

## Learning experience control (baseline v0.6)
EVL-032 is authoritative for instructional design and learner acceptance; EVL-008 owns curriculum scope, EVL-010/031 formal assessment, EVL-012 interface patterns, EVL-002 technical contracts and EVL-014 delivery evidence. Learning completion, demonstrated competency and developer acceptance are distinct. Every learner-facing module has its own evidence-based learning gate; technical completion alone cannot release a learning module. LXP-001–005 track platform capabilities; per-module records track individual lessons and experiments. No compulsory streaks or prerequisite locks for exploration; formal credential prerequisites remain enforceable.

Provide a welcoming dashboard with resume, search, learn, refresh, experiment, self-test and portfolio. Show activity completion separately from competency; never imply mastery from reading. Offer optional goals, adjustable difficulty, contextual definitions, graduated hints, undo/reset, accessible text and numeric alternatives, and non-punitive feedback. Test keyboard and screen-reader flows including progress announcements and assessment accommodations. No compulsory streaks, public rankings or distracting rewards. Prototype and test with novices and practising engineers.


## v0.8 — Embedded explainer pattern
Compact title, objective, diagram, labelled controls with keyboard/numeric alternatives, live values and accessible announcements, equation, assumptions, reset and optional Open in Laboratory. Avoid layout shifts and excessive announcements. Use shared components and both themes. Prototype pricing comparison and account/seat management without activating payments; disclose limits and renewal terms clearly.


## v0.8 coordinated baseline

All 33 controlled documents are drafted; approval and implementation remain separate. EVL-033 defines original research workflows, reproducibility, custom models, uncertainty and isolated computation. Fundamental knowledge is not a research paywall. Research pricing is conditional on demonstrated capabilities and measured compute costs. See DOCUMENT_REGISTER.md and START_PLAN.md.


## v0.10 curriculum and standards integration
The 191 module IDs are retained. See CURRICULUM_REGISTER.csv, curriculum/ and STANDARDS_REGISTER.md. Each module has a topic-specific starter explanation and investigation, not a complete reviewed lesson. Standards application is a distinct acceptance gate: edition, jurisdiction, scope, authorised source, evidence and conclusion must be recorded. No unsupported compliance claim. Track authored, expanded, source reviewed, engineering verified, implemented, learner tested and accepted separately.
## BRAND-001 · Official Mhizha identity · 2026-12-14 UTC

The founder has approved the Mhizha artwork. This supersedes the historical “No final logo” statement above. Use the [central register](branding/README.md) and [MhizhaLogo contract and placement matrix](BRAND_GUIDELINES.md) across public, authentication, workspace, mobile, loading, document and icon surfaces. Tenant artwork is additive and cannot override the core identity. Existing semantic colour and accessibility requirements remain. DES-001/002 implementation and review gates still apply.
