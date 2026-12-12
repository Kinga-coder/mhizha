# EVL — Master product and technical development specification

**EVL-001 / v0.3 | 12 December 2026 | Proposed baseline for approval**

Engineering Virtual Laboratory (working name). Owner: founder. Scope: electrical engineering first, multidisciplinary expansion later. This baseline consolidates the v0.1 Product Blueprint, v0.2 Revised Development Plan and subsequent agreed design discussions. New technical targets are proposals, not measured results. No implementation or accreditation is claimed.

## 1. Product charter

Build an engineering simulation platform with an academy attached. Four equal pillars: education, unrestricted experimentation, professional engineering and research. The first release is a narrow, complete electrical laboratory, not a miniature version of every future feature. The founder learns on each increment and records defects and competency evidence. The platform must connect theory, mathematics, physical equipment and observable consequences.

Users include beginners, apprentices, students, lecturers, practising engineers, researchers and institutional teams. Start with Zimbabwe and Zambia; design for global units, language, frequency, voltage and jurisdiction profiles. Free pilot access is proposed; legal non-profit status, grants, commercial services and pricing remain separate founder decisions. Keep EVL independent of KINGA and Noohra; obtain written permission for field data.

Success measures: time to first successful circuit, independent task completion, recognition and prediction improvement, calculation competency, return usage, validated model coverage, failure rates and cost per run. Pilot with 30–80 learners and 2–3 lecturers if partners agree; baseline and end tests, published anonymised findings. Do not infer competence from time spent.

## 2. Learning and experience requirements

Primary navigation: Learn, Laboratory, Projects, Academy, Reference. Search by equipment, concept, equation or problem. No compulsory linear course or onboarding. Each topic offers beginner introduction, quick refresher, equipment exploration, calculations, free experiment, investigation and certification. Basic, engineering and advanced depth is selectable per topic; preferences never block access. Just-in-time refreshers use a reviewed knowledge graph linking concepts, prerequisites, equipment, equations and experiments.

Guided mode: see equipment, predict, build, simulate, measure, calculate, explain, recognise in a new context. Predictions can be compulsory only in designated guided or assessed activities. Refresher, free laboratory, professional and research modes permit immediate results. Mistakes produce model-based consequences where supported, with explanations and safety warnings. No forced gamification. Optional missions, hints, competitions, project portfolio and competency passport reward demonstrated reasoning.

Provide standalone notebook plus contextual calculations and linked variables. Each result exposes units, source inputs, method, assumptions, model fidelity, uncertainty and related experiment. Notebook supports equations, symbolic manipulation, plots, numerical work, annotations, exports and explicit bindings to model parameters; never fabricate derivations. AI tutor uses reviewed content and solver results, acknowledges uncertainty and cannot modify project or assessment state without explicit permission.

## 3. Curriculum and engineering capabilities

The complete curriculum map is discoverable from launch, but unbuilt areas are clearly labelled planned. Publish reviewed content progressively rather than requiring 80–100 pages before a pilot. Each area has real photographs or authorised illustrations, nameplates, terminals, concept explanations, calculations, experiments and competency checks as models mature.

| Area | Coverage and real-world anchor |
|---|---|
| Foundations and mathematics | Ohm/Kirchhoff, network theorems, complex numbers, matrices, calculus, differential equations; batteries and heaters |
| Electromagnetism and materials | Faraday/Lenz, magnetic circuits, saturation, hysteresis, insulation and dielectric degradation; coils and cores |
| AC and three-phase | RMS, phasors, impedance, resonance, power factor, star/delta, unbalance, phase sequence; supply and motor terminals |
| Measurement | Multimeter, clamp, scope, insulation/earth/loop testers, phase rotation, power analyser; calibration and uncertainty |
| Domestic installations | DB, MCB/RCD, earthing, cables, voltage drop, lighting, sockets, geysers, pumps, appliances, inspection |
| Commercial and industrial | MCC, busbars, trays, lighting, standby generators, transfer systems, compensation |
| Transformers | Equivalent circuits, regulation, losses, vector groups, taps, CT/VT, inrush, thermal behaviour |
| Rotating machines | Induction, synchronous, DC and single-phase machines; torque, slip, starting, duty, generators |
| Motor control and drives | DOL, star-delta, interlocks, soft starters, VFD, braking, motion control |
| Electronics and power electronics | Analogue/digital circuits, filters, rectifiers, switches, PWM, converters, inverters |
| Renewables and storage | PV, MPPT, batteries/BMS, hybrid systems, wind, micro-hydro, backup sizing |
| Power systems | Generation, transmission, distribution, per-unit, load flow, faults, stability, contingencies |
| Protection | Fuses, breakers, RCD, ANSI relay functions, coordination, differential, distance, arc flash |
| Power quality and transients | FFT, THD/TDD, resonance, harmonics, flicker, sags/swells, switching, earthing and lightning |
| PLC and automation | Hardware wiring, scan cycles, ladder, FBD, ST, SFC, legacy IL, diagnostics, safety concepts |
| Instrumentation and process | Sensors, 4–20 mA, scaling, calibration, PID, valves, pumps, process dynamics |
| HMI, SCADA and networks | Alarms, trends, Modbus, OPC UA, PROFINET, PROFIBUS, EtherNet/IP, CANopen, IEC 61850, DNP3, MQTT |
| Professional practice | Drawing, design, maintenance, condition monitoring, reliability, economics, safety, standards and reports |
| Research and forensics | Digital twins, competing failure hypotheses, uncertainty, optimisation, custom models, future CFD/FEA |

## 4. UI/UX design contract (EVL-012)

Approve clickable prototypes before implementing full screens. Design tokens for typography, spacing, colour, focus, state, units, symbols and charts; light/dark themes, colour-independent status indicators, keyboard navigation, accessible alternatives to drag actions. Target WCAG 2.2 AA where applicable; test with keyboard and assistive technology. Desktop-first editor, tablet learning, responsive mobile reference. Do not force a full CAD editor onto a phone. Low-bandwidth 2D illustrations first; optional 3D later.

```text
┌ EVL / Project / Analysis ─────────────── Save  Run  Stop ┐
│ Select  Wire  Rotate  Undo  Measure  View              │
├ Library ─────┬ Canvas: schematic / physical / SLD ┬ Props┤
│ Search       │                                    │ Units│
│ Sources      │      Editable circuit and probes   │ Model│
│ R / L / C    │                                    │ Help │
│ Instruments  │                                    │      │
├──────────────┴────────────────────────────────────┴──────┤
│ Results | Waveforms | Notebook | Diagnostics | Tutor    │
└──────────────────────────────────────────────────────────┘
```

Panels collapse and resize; persistent canvas, zoom, pan, fit, keyboard shortcuts, command palette. Keep results and diagnostic locations visible without crowding. Onboarding optional. Topic page shows three depth levels and actions, not the entire curriculum. Required prototype flows: first circuit, invalid wiring recovery, physical view, transformer refresher, notebook binding, PLC editor and monitoring, project save/reopen, offline conflict, guided lab, assessment and lecturer review. Test with novice and practising engineer; record observed errors, time and changes. Proposed acceptance: at least 4 of 5 representative users complete first circuit unaided in 10 minutes; revise after pilot. Wireframe above is conceptual, not approved visual design.

## 5. Circuit and project editor (EVL-004)

Free blank canvas, searchable equipment library, placement/rotation/mirror/copy/delete, multi-select, snap/grid, undo/redo, named nets, junctions versus crossings, explicit terminal wiring, wire IDs, phase and earth, editable parameters, hierarchy/subcircuits and multi-sheet support. Separate layout coordinates from connectivity. Schematic, realistic physical wiring, nameplate/terminal view and SLD share the same graph; no silent repair. Highlight dangling pins, incompatible ports, missing reference, conflicting sources, unsupported analysis and floating nodes. Allow unsafe simulated wiring with diagnostics where the model supports it; never imply live work is safe.

Project save/reopen, autosave, revision history, export structured JSON/netlist/SVG/PDF/BOM/connection schedule; import supported netlists with validation. Later assisted SLD/floor plan extraction, DXF/IFC, collaboration and panel layouts. Imported drawings require confirmation. Initial acceptance: build 12 V source with two 100 ohm resistors, series current 0.06 A, parallel total 0.24 A; rewire, measure, undo, save/reopen, verify identical graph and results; crossing without junction does not connect. These ideal benchmark values assume zero source and wire resistance.

## 6. System architecture (EVL-002)

Start modular monolith plus isolated workers. Client workspace -> project API/local store -> canonical graph and registry -> compiler/topology validation -> analysis orchestrator -> solver adapter -> immutable result store -> instruments/notebook/learning. Education and UI consume physics; they never own authoritative calculations. Domain packages must not import UI or database implementation. Infrastructure implements domain interfaces; dependency direction enforced in CI. Avoid microservices until scaling/isolation evidence warrants them. Use ADRs and short architecture spikes for uncertain choices.

| Layer | Proposed implementation |
|---|---|
| Web and editor | React, TypeScript, Vite; SVG/Canvas; Zustand candidate; Web Workers |
| Browser numerical core | TypeScript initially; Rust/WASM only after profiling; deterministic fixtures |
| Server | Python, FastAPI, Pydantic, NumPy/SciPy, SymPy, Pint; isolated jobs |
| Persistence | PostgreSQL, SQL, Alembic; object storage for artifacts; IndexedDB offline |
| Solvers | ngspice reference/circuit integration; pandapower, OpenDSS, OpenModelica/FMI later |
| Visualisation | KaTeX, Plotly candidate, Three.js/glTF/Blender later; GLSL/WGSL only as needed |
| PLC user languages | LD, FBD, ST, SFC; IL legacy read/learning; shared intermediate representation |
| Research languages | Python and Modelica in restricted environments; C/C++ only for justified library integration |
| Quality and delivery | GitHub, Actions, Docker, Ruff, mypy or Pyright, ESLint, Prettier, Pytest, Vitest, Playwright |

All selections provisional until licence, performance, security and integration spikes. Pin toolchain versions, lockfiles and reproducible builds. No new dependency without owner, purpose, alternatives, licence and maintenance review.

Repository logical layout: apps/web, apps/api; packages/engineering-core, contracts, units, connectivity, component-registry, editor, notebook, instruments, design-system, simulation-runtime; engines/electrical, machines, harmonics, plc, control, power, protection, thermal; equipment/models, symbols, illustrations, reference-data; education/curriculum, experiments, assessment; validation/analytical, numerical, experimental, regression; docs/architecture, governance, decisions, development; infrastructure. Create folders only when used. Keep Python and TypeScript build boundaries explicit; generate shared types from versioned contracts rather than duplicate them manually.

## 7. Canonical data and interface contracts

Stable IDs for projects, component types/instances, ports, connections, nets, analysis requests, runs, results and assets. Component passport: version, domain, typed ports, parameters with SI units/source/range/uncertainty, geometry, symbols, terminal mapping, initial state, events, executable model reference, supported analyses, operating envelope, failure modes, fidelity, validation status, reviewer and licence. Unknown is distinct from zero. Distinguish RMS/peak, line/phase, primary/secondary, gauge/absolute and per-unit bases. Explicit conversion and dimensional checks.

Port domains: electrical voltage/current; rotational torque/angular velocity; translational force/velocity; hydraulic pressure/flow; thermal temperature/heat flow; magnetic MMF/flux; digital and analogue signals; communication packets. Define direction/sign conventions, conservation and compatibility per domain. Implement electrical first; extension points are not claims of implemented physics. Graph schema and model version independent of UI layout and solver version.

API baseline (proposed): versioned /api/v1/projects, /revisions, /models, /analyses, /runs, /results, /experiments. OpenAPI and JSON Schema; generated client; consistent structured errors with code, message, object IDs, retryability and correlation ID. Authorise each object access; idempotency keys for run creation, optimistic concurrency via revision/ETag, pagination, size limits. Job states queued/running/succeeded/failed/cancelled; progress and cancellation. Never overwrite original results. Contract tests and compatibility checks before changes; breaking changes require ADR and migration plan.

Persist immutable run manifest: graph snapshot/hash, model and solver versions, parameters, units, analysis settings, initial conditions, random seed, environment/build, tolerances, time step, result checksum and diagnostics. Old projects open via tested migrations; original snapshot retained; if old solver cannot be executed, show historical results and explain limitations. Explicit rerun with newer model and comparison, not silent replacement. Offline edits use revision-aware sync; preserve conflicting copies and let user resolve, no silent last-write-wins for engineering topology.

## 8. Numerical engine specification (EVL-005)

Adapter contract: capabilities(), validate(snapshot, analysis), compile(), run(request, cancellation), diagnostics(), results(). Declare supported models, ranges, fidelity and units. Typed results include residuals, convergence, warnings and provenance. Distinguish invalid topology, unsupported model, non-convergence, resource exhaustion and internal failure. Never substitute zero or fabricated results. Partial results explicitly marked unusable for unsupported conclusions.

| Engine | Methods and scope |
|---|---|
| DC/AC | Modified nodal analysis, complex phasors, source impedance, RLC |
| Transient/EMT | DAE integration, adaptive steps, Newton iteration, switching events |
| Harmonics | FFT, windowing, sampling/aliasing, harmonic phase, THD and TDD, nonlinear loads and network resonance |
| Machines | Equivalent circuits, torque-speed, dq dynamics, inertia, losses, start and stall |
| Transformers | Equivalent circuit, vector group, nonlinear magnetisation, inrush, thermal |
| Power | Newton-Raphson load flow, per-unit, phase-domain/symmetrical components, IEC 60909 faults |
| Protection | Time-current curves, CT/VT, relay logic, breaker delay, coordination and differential |
| PLC/control | Deterministic discrete events, scan/input/output images, timers/counters, PID and process dynamics |
| Thermal/multiphysics | Lumped heat networks first; coupled models, FEA/CFD later |
| Research | Parameter sweeps, sensitivity, Monte Carlo, optimisation, custom model adapters |

Use shared simulation clock, explicit event ordering, time-step and exchange interval; define coupling stability and reject unsupported combinations. Browser worker handles small offline simulations; server jobs for expensive analysis. Resource budgets, cancellation, timeout, queue fairness, backpressure and per-user quotas. No universal solver from scratch. Independent reference comparisons do not replace physical validation.

## 9. Equipment, instruments and experimentation

One model, multiple synchronised representations. Start 2D symbols and realistic illustrations; manufacturer-specific data only with provenance and permission. Model fidelity F1 ideal, F2 nonideal equivalent, F3 dynamic, F4 coupled multiphysics, F5 calibrated equipment-specific. Separate model definition from instance settings and display. Equipment library: sources, RLC, switches, lamps, heaters, cables, fuses, MCB/RCD, earth, relays/contactors, motors, transformers, CT/VT, PV, inverters, batteries, sensors, drives and PLC modules progressively.

Virtual instruments include multimeter, clamp, oscilloscope, signal generator, spectrum analyser, insulation/earth/loop tester, power analyser, load bank and data logger. Model range, impedance/loading, resolution, sampling, noise and calibration where applicable. Wrong connections alter the model where supported; distinguish ideal and realistic modes. Experiment controls: frequency, source impedance, temperature, load, fault injection, sweeps, comparison, CSV export, notebook and reproducible presets. Harmonic lab starts with waveform synthesis and FFT; later rectifier/network resonance and filters. THD uses harmonic RMS root-sum-square divided by fundamental RMS; do not confuse with TDD.

## 10. PLC and industrial automation

Dedicated workspace and certification pathway. PLC CPU scan, input/output image, memory/retention, timers/counters, analogue scaling, I/O thresholds and delays, interrupts, watchdog, communication failure, diagnostics and deterministic execution. LD/FBD/ST/SFC compile to shared typed intermediate representation; legacy IL support only where justified. Version language semantics and runtime; test against known programs and timing traces. HMI/SCADA alarms, trends, tags, historian and operator controls. Network latency, addressing, packet loss and timeouts simulated. Safety-rated PLC and emergency stop are separate from ordinary control; educational models do not confer safety certification.

Closed-loop example: tank sensor -> PLC -> contactor/VFD -> motor -> pump -> flow -> level. Mechanical blockage changes torque/current, protection trip, PLC feedback and SCADA alarm from coupled models, not scripted outcomes. Introduce relay logic and simple ladder early; expand instrumentation, PID, drives and networks incrementally. Manufacturer-specific environments subject to licence and compatibility; do not claim real hardware equivalence without tests.

## 11. Digital twins and professional investigations

Homes: floor plan, DB, circuits, appliances, geysers, pumps, nonlinear loads, PV/battery/inverter, demand, energy, earthing and trips. Plants: mines, factories, substations, hydro/thermal stations, hospitals and solar farms. Four levels: network/SLD, functional control/protection, physical geometry/routes, operational calibrated data. Geometry optional for network studies. Import nameplates, settings, SCADA, COMTRADE, PQ and maintenance records; preserve originals and provenance. Compare competing hypotheses against measured evidence, uncertainty and alternatives; simulation does not establish causation alone. Export reviewable report. Read-only operational integrations by default; no live plant control. Confidential data never enters public training without permission.

## 12. Engineering assurance (EVL-011)

Separate software verification, mathematical verification, physical validation and usability acceptance. Physics reviewer checks equations, parameters, limits and benchmarks; realism reviewer checks terminal markings, illustrations, local practices and instrument behaviour. Founder is learner and product acceptor, not substitute for independent reviewer. Release labels experimental, reviewed, validated for stated use, deprecated. Experimental models isolated and clearly labelled; no professional use claims.

Tests: analytical solutions, dimensional consistency, conservation residuals, convergence/time-step refinement, boundary cases, independent solvers, manufacturer curves and measured data; separate calibration and validation sets. Proposed initial tolerances: ideal DC/AC relative 0.01% away from zero; balanced load flow 0.1%; standard fault 1%; ideal relay curve 0.5%; calibrated motor steady 3%; transient 5%; thermal 5–10%. These are candidate targets only; set absolute near-zero tolerances and uncertainty-aware acceptance per model. Record reference, conditions, residuals and reviewer. No unsupported precision.

Standards register: IEC 60364, 60617, 60909, 60255, 60076, 60034, 60287, 60853, 60947, 62271, 61131-3, 61000; IEEE 519, 1584; NFPA 70E. Confirm edition, applicability, copyright and local rules before use. No standards-compliance claim merely from using equations. Safety wording throughout: virtual learning does not replace isolation, permits, supervised practical competency or licensing.

## 13. Academy and certification

Modular subject certificates: foundations, installations, machines, PLC/automation, power, protection and advanced simulation. Open learning unrestricted; certification requires demonstrated prerequisites and assessed skills. Proposed rubric theory 15%, calculations 20%, wiring 25%, diagnosis 25%, project 15%; 75% overall with mandatory safety and practical thresholds defined per course. Version rubric, randomise scenarios, retain evidence, separate tutor assistance, provide retakes and appeals. Unique certificate ID, QR verification, competency transcript and authorised portfolio. Platform-issued achievements initially; pursue CPD/university recognition and ISO/IEC 17024 route if appropriate, no accreditation claim. Lecturer cohort tools and assignments after core learning works.

## 14. Non-functional requirements and operations

Targets below are proposed pilot budgets; benchmark reference ordinary laptop (4 cores, 8 GB RAM, current supported browser) and throttled connection before approval. Small circuit (up to 50 components) edit feedback p95 <200 ms, DC solve p95 <1 s, first usable cached workspace <3 s; no main-thread solver blocking. Initial server availability objective 99.5% monthly excluding agreed maintenance; recovery point 24 h, recovery time 8 h; tighten before institutional commitments. Autosave local changes within 5 s, visible sync status, restore test before pilot. Load test concurrent users and queue saturation; set budgets from measured demand. Support current major desktop browsers, document matrix; keyboard and accessibility testing; offline core labs with explicit unsupported server functions.

Observability: structured logs, metrics and traces with correlation IDs; solver failure codes, residuals, latency, memory, queue, cost and sync errors. Redact secrets and private model contents. Alerts, owner and runbooks for failed jobs, outage, database restore, security incident and rollback. Separate dev/test/staging/prod, synthetic fixtures outside production, environment config and secrets manager. CI builds immutable artifacts; staging smoke tests, feature flags, gradual rollout, rollback to known build and compatible DB migration. Expand-contract schema changes; backup and restore drills. Retention and deletion policies approved before collecting real user data.

## 15. Security and intellectual property

Threat model trust boundaries: browser, API, database, object storage, workers, AI, uploads, institution tenant and external data. Roles learner, professional, lecturer, assessor, institution admin, author, reviewer, platform admin. Least privilege, server-side object/tenant authorisation, private projects by default, explicit sharing, audit trails, admin MFA, encrypted transport/storage, rate limits, CSRF/XSS protections, upload size/type validation and malware scanning where applicable. Test cross-tenant access, privilege escalation and assessment answer leakage. No unrestricted network/filesystem for scripts or model plugins; isolated worker, resource caps, allowlisted capabilities, no secrets. Treat imported content and AI output as untrusted data. Security incident process and dependency vulnerability triage.

Maintain SBOM, licence register, copyright permissions, contributor IP terms, manufacturer asset provenance, data consent and anonymisation. Check ngspice and all libraries/redistributed assets before integration. Decide legal structure, jurisdiction, privacy obligations and retention with qualified advisers. No proprietary plant data in AI prompts without authorisation. Avoid collecting unnecessary learner personal information.

## 16. Development constitution (EVL-003 / EVL-017)

Mandatory rules for humans and coding agents:

- One canonical registry, units system and connectivity graph; no duplicate authoritative physics or UI calculations. Independent validation solvers are permitted with documented purpose.
- No invented constants, silent repairs, unsupported approximations, fabricated test evidence or unreviewed architecture changes. Document sources, units, assumptions and limitations.
- Small scoped PRs, requirement IDs, tests and docs; no unrelated refactors. Protect main branch, required CI, independent review, CODEOWNERS for contracts/physics/security, no self-approval for critical changes.
- Prefer cohesive short modules: functions typically 10–40 lines, review above 60; files typically 100–250 lines, review above 400. Exceptions documented; do not fragment coherent algorithms to satisfy counts. Typed public interfaces, clear names, docstrings for equations and comments explaining why, units, invariants and non-obvious logic. Avoid comments restating syntax.
- Explicit dependency direction, no circular imports, no global mutable solver state, no hidden network calls. Pure numerical kernels where practical; inject dependencies, separate domain from IO. Use stable errors, no swallowed exceptions. Remove dead code and feature flags after retirement.
- Format/lint/typecheck, unit/integration/E2E, contract, visual, accessibility, performance, security and engineering tests. Proposed changed-code coverage 80% with justified exceptions; coverage is not proof of correctness. Critical physics requires explicit benchmark and failure tests.
- Reproducible local setup, pinned toolchains, sample data, one documented bootstrap/test command, pre-commit checks, environment template without secrets. New developer should run first lab locally from README. Maintain API docs, architecture diagrams, changelog and troubleshooting guide.
- AI agents must read constitution, architecture, ADRs and tracker before editing; report actual commands/results, exact commit, changed files, limitations and remaining criteria. Never mark accepted without independent evidence. No autonomous production deploy or destructive migration.

## 17. Delivery workflow and acceptance

Definition of ready: approved requirement, scope/non-scope, dependencies, design, acceptance tests, owner, reviewer, risk and model sources. Feature branch -> implementation -> CI -> engineering review -> independent code review -> founder usability -> staging -> release. Review exact commit SHA; rerun checks after changes. Definition of done: all mandatory criteria accepted, no unresolved blocking defect, docs/migrations/rollback updated, evidence linked, reviewer signed, limitations labelled. Released is distinct from accepted. Partial completion records exact criteria and blockers; never count code written as acceptance.

Tracker is authoritative for delivery status; GitHub Issues/Projects may mirror it using stable IDs. Statuses: Not started, Specified, In development, Partial, Implemented, Verified, Accepted, Released, Blocked, Deferred. Progress = accepted mandatory criteria / total mandatory criteria; no subjective percentages. Optional criteria separately recorded. Every status change in same PR as evidence or review record. Reopen on regression; preserve history. Weekly review of blockers, risks, dependencies, cost and learning. ADR template: ID, context, alternatives, decision, consequences, owner, date, status, reconsideration trigger. Defect/debt template: ID, impact, severity, reproduction, affected versions, owner, mitigation, due milestone, evidence. Risk register: probability, impact, owner, mitigation, trigger, residual risk.

## 18. Roadmap and founder learning

Phase 0 (2–3 weeks proposed): approve charter, architecture/ADRs, contracts, UX prototypes, solver spike, validation plan, threat model, repo/CI, tracker, reviewers and budget. No major production code before gate; disposable prototypes allowed. First vertical slice: draw -> wire -> solve -> measure -> calculate -> explain -> save/reopen. Days 1–90 target 15–20 validated component types, 10–15 guided experiments, DC/basic AC, notebook, multimeter/scope, introductory harmonic synthesis, sandbox and reviewed foundational lessons. Scope cut before assurance. One developer plus reviewers may require longer; no fixed date promise.

Months 3–6: three-phase, house wiring, instruments, harmonics, transformer/motor introductions. Months 5–9: relay logic, PLC ladder, motors, instrumentation. Months 6–12: renewables, drives, transformer depth, PID/HMI, power/protection foundations. Months 12–24+: advanced power, protection, EMT, industrial twins and research. Years 3–5: mechanical, hydraulic, thermal, FEA/CFD and multidisciplinary coupling. Durations depend on team, validation and pilot evidence. Introductory labs may precede full engines.

Fortnightly founder learning: independent prediction and hand calculation, build experiment, compare readings, explain discrepancy, recognise equipment, log defects and learning evidence. Progression DC/MNA -> AC/complex maths -> Fourier/FFT -> three-phase -> transformers/magnetism -> machines -> PLC/ST -> PID -> load flow/faults -> protection -> thermal/CFD/FEA. Direct topic access remains available. Founder journal records date, topic, model version, expected/actual, misconception, feedback and follow-up; independent reviewers validate physics.

## 19. Commercial and staffing decisions

Free pilot proposed; consider grants, sponsorship, institutional partnerships and later paid professional tools, certificates and digital twins. Earlier illustrative prices: students $5–15/month, professionals $25–75, research $50–150, institutional $3k–20k/year, enterprise twins $10k–100k+/year. Hypotheses, not forecasts or approved prices. Legal form and funding model open. Proposed 90-day budget $15–30k excluding founder time from v0.2; obtain quotations and confirm capacity. Team: founder/product, technical lead/full-stack, simulation engineer, electrical physics reviewer, realism reviewer, UX/learning designer/content editor; roles may overlap except independent review. Add 3D and specialist disciplines later. Pilot gate: validated core, partner/learner availability, recovery/security checks and usable learning; month-six gate: measured improvement, retention, funding and feedback. Pause spend if evidence does not justify continuation.

## 20. Controlled document plan and open decisions

EVL-001 product specification (this baseline); EVL-002 architecture; EVL-003 constitution; EVL-004 data/component/editor; EVL-005 solver; EVL-006 equipment modelling; EVL-007 notebook; EVL-008 curriculum; EVL-009 AI; EVL-010 assessment; EVL-011 validation; EVL-012 UX; EVL-013 commercial; EVL-014 implementation tracker; EVL-015 security; EVL-016 operations; EVL-017 developer handbook; EVL-018 ADR register; EVL-019 defects/debt/risks; EVL-020 founder journal. This document establishes their requirements, not separate completed detailed specifications. Split into repository files as approved; one authoritative source per requirement, cross-reference rather than duplicate. Each document records version, owner, status, approver, change history and linked requirements.

Open decisions: brand/domain, repository owner, legal/funding structure, budget/team hours, pilot partners, independent reviewers, jurisdiction and standards, hosting/data residency, solver licences, reference hardware, accessibility targets, model tolerances, offline scope, assessment recognition and visual identity. Resolve Phase 0 decisions in ADRs. Do not mark architecture approved until reviewed. No implementation evidence exists in this baseline.

Sources: EVL Product Blueprint v0.1 (12 Dec 2026); EVL Revised Development Plan v0.2 (12 Dec 2026); subsequent product and governance discussion. Senior-engineering additions in this version are proposed design recommendations, not externally audited requirements.