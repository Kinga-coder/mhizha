# EVL-014 — Master implementation tracker

Version 0.11 | Proposed baseline | 12 December 2026

Baseline: 74 packages; 295 mandatory acceptance criteria; 0 accepted.

All packages start **Not started**; drafting a specification does not constitute acceptance. Each checkbox is a mandatory acceptance criterion; tick only after evidence and reviewer approval. Progress = accepted criteria / mandatory criteria. Use statuses Not started / Specified / In development / Partial / Implemented / Verified / Accepted / Released / Blocked / Deferred. Record owner, reviewer, issue, PR, exact SHA, test artifact, date, limitations and blocker per package. No evidence yet. Update in repository alongside work; reopen on regression.

| ID | Package | Dependencies | Status | Accepted / total |
|---|---|---|---|---|
| P0-001 | Product and governance | None | Not started | 0/3 |
| P0-002 | Architecture and contracts | P0-001 | Not started | 0/4 |
| P0-003 | UX prototype | P0-001 | Not started | 0/4 |
| P0-004 | Repository and CI | P0-002 | Not started | 0/4 |
| P0-005 | Assurance and security | P0-002 | Not started | 0/4 |
| CORE-001 | Canonical graph and units | P0-002,P0-006 | Not started | 0/4 |
| EDT-001 | Circuit editor | CORE-001,P0-003 | Not started | 0/5 |
| SIM-001 | DC solver | CORE-001,P0-005 | Not started | 0/4 |
| SIM-002 | AC solver | SIM-001 | Not started | 0/4 |
| UI-001 | Physical equipment views | EDT-001 | Not started | 0/3 |
| MAT-001 | Notebook | CORE-001 | Not started | 0/4 |
| INS-001 | Instruments | SIM-001,UI-001 | Not started | 0/4 |
| SIM-003 | Harmonics introduction | SIM-002,INS-001 | Not started | 0/4 |
| LRN-001 | Learning framework | P0-003 | Not started | 0/4 |
| EXP-001 | Free sandbox | EDT-001,SIM-001,MAT-001 | Not started | 0/4 |
| OPS-001 | Persistence and pilot readiness | CORE-001,P0-005,TEN-001,IAM-001,ACC-001,OFF-001 | Not started | 0/5 |
| ELE-001 | Three-phase and domestic | SIM-002,EXP-001 | Not started | 0/4 |
| MCH-001 | Transformers and machines | SIM-002 | Not started | 0/4 |
| PLC-001 | PLC runtime and editor | CORE-001,EDT-001 | Not started | 0/4 |
| PLC-002 | Advanced automation | PLC-001,MCH-001 | Not started | 0/4 |
| REN-001 | Renewables and drives | MCH-001 | Not started | 0/4 |
| PWR-001 | Power systems | SIM-002,MCH-001 | Not started | 0/4 |
| PRO-001 | Protection and PQ | PWR-001,SIM-003 | Not started | 0/4 |
| ACA-001 | Academy and certificates | LRN-001,EXP-001,ASM-017 | Not started | 0/4 |
| TWN-001 | Digital twins and forensics | PWR-001,PLC-002,PRO-001,DATA-001,EXT-001 | Not started | 0/4 |
| RES-001 | Research and multidisciplinary | TWN-001 | Not started | 0/4 |

| P0-006 | Tenant and identity design | P0-002 | Not started | 0/4 |
| P0-007 | Inclusive and offline design | P0-003 | Not started | 0/4 |
| TEN-001 | Tenant enforcement | P0-006,P0-004 | Not started | 0/5 |
| IAM-001 | Identity and access | TEN-001 | Not started | 0/5 |
| DATA-001 | Data governance | TEN-001,IAM-001 | Not started | 0/4 |
| ACC-001 | Accessible core workflows | P0-007,EDT-001 | Not started | 0/5 |
| LOC-001 | Localisation | P0-007,CORE-001 | Not started | 0/3 |
| OFF-001 | Offline and synchronisation | P0-007,IAM-001,CORE-001 | Not started | 0/4 |
| EXT-001 | Extensibility and resource isolation | P0-002,TEN-001 | Not started | 0/4 |
| ASM-001 | Assessment contracts | P0-002,P0-006 | Not started | 0/3 |
| ASM-002 | Competency framework | P0-001 | Not started | 0/3 |
| ASM-003 | Assessment security design | ASM-001,P0-006 | Not started | 0/4 |
| ASM-004 | Assessment UX | P0-007,ASM-001 | Not started | 0/3 |
| ASM-005 | Question bank | ASM-001,ASM-002,IAM-001 | Not started | 0/3 |
| ASM-006 | Self-assessment | ASM-005,LRN-001 | Not started | 0/3 |
| ASM-007 | Mathematical evaluator | ASM-005,MAT-001 | Not started | 0/3 |
| ASM-008 | Practical evaluator | ASM-005,EXP-001,TEN-001 | Not started | 0/4 |
| ASM-009 | Rubric and grading | ASM-007,ASM-008 | Not started | 0/4 |
| ASM-010 | Institutional assessment builder | ASM-009,ASM-004,ASM-013 | Not started | 0/3 |
| ASM-011 | Formal examination runtime | ASM-010,ASM-003,ACC-001,OFF-001 | Not started | 0/5 |
| ASM-012 | Scenario generation | ASM-008 | Not started | 0/3 |
| ASM-013 | Academic administration | IAM-001,ASM-001 | Not started | 0/3 |
| ASM-014 | Moderation and appeals | ASM-011 | Not started | 0/3 |
| ASM-015 | Competency analytics | ASM-006,ASM-009 | Not started | 0/3 |
| ASM-016 | PLC practical assessment | PLC-001,ASM-008 | Not started | 0/3 |
| ASM-017 | Credentials | ASM-014,ASM-015 | Not started | 0/3 |
| ASM-018 | LMS integration | ASM-014,ASM-013 | Not started | 0/3 |

| LXP-001 | Instructional design and prototypes | P0-003,ASM-002 | Not started | 0/4 |
| LXP-002 | Learner progress and revision | LXP-001,LRN-001,IAM-001,OFF-001 | Not started | 0/4 |
| LXP-003 | Interactive learning and feedback | LXP-001,EXP-001,INS-001 | Not started | 0/4 |
| LXP-004 | Learning module acceptance and pilot | LXP-002,LXP-003,ASM-006,ASM-009,ACC-001 | Not started | 0/5 |
| LXP-005 | Content lifecycle and learning analytics | LXP-004,ASM-015 | Not started | 0/4 |
| IEE-001 | Explainer runtime | CORE-001,SIM-001,LXP-001 | Not started | 0/4 |
| IEE-002 | Explainer authoring and acceptance | IEE-001,LXP-003 | Not started | 0/4 |
| DES-001 | Visual identity and tokens | P0-003 | Not started | 0/4 |
| DES-002 | Accessible component library | DES-001,ACC-001 | Not started | 0/4 |
| COM-001 | Commercial and entitlement design | P0-002 | Not started | 0/4 |
| COM-002 | Billing and licensing | COM-001,IAM-001 | Not started | 0/5 |

| DOC-001 | Specification readiness | P0-001 | Not started | 0/4 |
| RES-002 | Research contracts and custom model runtime | CORE-001,EXT-001 | Not started | 0/5 |
| RES-003 | Scientific workflows and reproducibility | RES-002,MAT-001 | Not started | 0/5 |
| RES-004 | Research product acceptance | RES-003,COM-001 | Not started | 0/4 |
| P0-008 | Commencement and first vertical slice plan | P0-001 | Not started | 0/4 |
| ASSUR-001 | Founder-led assurance | P0-005 | Not started | 0/4 |
| CUR-001 | Complete curriculum inventory | P0-001 | Not started | 0/4 |
| CUR-002 | Content production and acceptance | CUR-001,LRN-001 | Not started | 0/10 |
| MON-001 | Live project control | P0-004 | Not started | 0/4 |
| MON-002 | Developer continuity | MON-001 | Not started | 0/4 |

## P0-001 — Product and governance

Dependencies: None. Owner/reviewer: unassigned. Evidence: none.

- [ ] P0-001.01 — Approve current baseline scope and legal/funding decisions.
- [ ] P0-001.02 — Approve constitution and document ownership.
- [ ] P0-001.03 — Confirm budget, team and independent reviewers.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## P0-002 — Architecture and contracts

Dependencies: P0-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] P0-002.01 — Approve dependency diagram and ADRs.
- [ ] P0-002.02 — Define graph/port/unit schemas and versioning.
- [ ] P0-002.03 — Approve API and solver adapter contracts.
- [ ] P0-002.04 — Complete solver and licence spikes.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## P0-003 — UX prototype

Dependencies: P0-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] P0-003.01 — Approve tokens and navigation.
- [ ] P0-003.02 — Prototype first circuit and error recovery.
- [ ] P0-003.03 — Prototype refresher, notebook and PLC.
- [ ] P0-003.04 — Observe novice and engineer usability tests.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## P0-004 — Repository and CI

Dependencies: P0-002. Owner/reviewer: unassigned. Evidence: none.

- [ ] P0-004.01 — Bootstrap documented local environment.
- [ ] P0-004.02 — Protect main and assign CODEOWNERS.
- [ ] P0-004.03 — Run lint/type/unit/integration/security checks.
- [ ] P0-004.04 — Record dependency licences and SBOM.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## P0-005 — Assurance and security

Dependencies: P0-002. Owner/reviewer: unassigned. Evidence: none.

- [ ] P0-005.01 — Approve benchmark tolerances and model passport.
- [ ] P0-005.02 — Complete threat model and tenant tests plan.
- [ ] P0-005.03 — Approve performance and recovery budgets.
- [ ] P0-005.04 — Approve release and rollback procedure.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## CORE-001 — Canonical graph and units

Dependencies: P0-002,P0-006. Owner/reviewer: unassigned. Evidence: none.

- [ ] CORE-001.01 — Typed component and port registry.
- [ ] CORE-001.02 — Dimensional checks and unknown handling.
- [ ] CORE-001.03 — Versioned graph and migration fixtures.
- [ ] CORE-001.04 — Immutable snapshot and hash.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## EDT-001 — Circuit editor

Dependencies: CORE-001,P0-003. Owner/reviewer: unassigned. Evidence: none.

- [ ] EDT-001.01 — Place rotate copy delete components.
- [ ] EDT-001.02 — Connect explicit terminals and distinguish crossings.
- [ ] EDT-001.03 — Edit parameters and undo redo.
- [ ] EDT-001.04 — Show topology diagnostics without repair.
- [ ] EDT-001.05 — Save reopen and keyboard operate.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## SIM-001 — DC solver

Dependencies: CORE-001,P0-005. Owner/reviewer: unassigned. Evidence: none.

- [ ] SIM-001.01 — MNA benchmark series and parallel.
- [ ] SIM-001.02 — Detect floating/conflicting circuits.
- [ ] SIM-001.03 — Record residuals and run manifest.
- [ ] SIM-001.04 — Independent physics review.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## SIM-002 — AC solver

Dependencies: SIM-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] SIM-002.01 — Complex phasor RLC benchmarks.
- [ ] SIM-002.02 — RMS and phase conventions.
- [ ] SIM-002.03 — Reference solver comparison.
- [ ] SIM-002.04 — Independent physics review.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## UI-001 — Physical equipment views

Dependencies: EDT-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] UI-001.01 — Synchronise schematic and physical terminal views.
- [ ] UI-001.02 — Show nameplate and ratings.
- [ ] UI-001.03 — Realism review and asset permission.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## MAT-001 — Notebook

Dependencies: CORE-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] MAT-001.01 — Standalone equations and units.
- [ ] MAT-001.02 — Link variables to project.
- [ ] MAT-001.03 — Trace result assumptions and method.
- [ ] MAT-001.04 — Save export and compare.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## INS-001 — Instruments

Dependencies: SIM-001,UI-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] INS-001.01 — Multimeter loading and range.
- [ ] INS-001.02 — Clamp and scope supported analyses.
- [ ] INS-001.03 — Wrong connection behaviour and diagnostics.
- [ ] INS-001.04 — Benchmark and realism review.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## SIM-003 — Harmonics introduction

Dependencies: SIM-002,INS-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] SIM-003.01 — Waveform synthesis with phase.
- [ ] SIM-003.02 — FFT and sampling tests.
- [ ] SIM-003.03 — THD benchmark.
- [ ] SIM-003.04 — Clearly label limits.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## LRN-001 — Learning framework

Dependencies: P0-003. Owner/reviewer: unassigned. Evidence: none.

- [ ] LRN-001.01 — Direct topic access and three depths.
- [ ] LRN-001.02 — Optional refreshers and guided prediction.
- [ ] LRN-001.03 — Reviewed content and recognition checks.
- [ ] LRN-001.04 — Founder learning journal.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## EXP-001 — Free sandbox

Dependencies: EDT-001,SIM-001,MAT-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] EXP-001.01 — Blank circuit build and run.
- [ ] EXP-001.02 — Parameter changes and saved experiments.
- [ ] EXP-001.03 — Compare reproducible runs.
- [ ] EXP-001.04 — End-to-end vertical slice accepted.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## OPS-001 — Persistence and pilot readiness

Dependencies: CORE-001,P0-005,TEN-001,IAM-001,ACC-001,OFF-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] OPS-001.01 — Autosave and offline conflict recovery.
- [ ] OPS-001.02 — Authorisation and tenant isolation.
- [ ] OPS-001.03 — Backup restore and rollback drill.
- [ ] OPS-001.04 — Performance and accessibility tests.
- [ ] OPS-001.05 — Pilot consent and reviewer signoff.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## ELE-001 — Three-phase and domestic

Dependencies: SIM-002,EXP-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] ELE-001.01 — Star delta and unbalance benchmarks.
- [ ] ELE-001.02 — DB wiring and cable models.
- [ ] ELE-001.03 — MCB RCD earthing models.
- [ ] ELE-001.04 — House fault missions validated.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## MCH-001 — Transformers and machines

Dependencies: SIM-002. Owner/reviewer: unassigned. Evidence: none.

- [ ] MCH-001.01 — Equivalent circuit and nameplate models.
- [ ] MCH-001.02 — Motor start torque slip validation.
- [ ] MCH-001.03 — Transformer losses and regulation validation.
- [ ] MCH-001.04 — Physical recognition labs.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## PLC-001 — PLC runtime and editor

Dependencies: CORE-001,EDT-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] PLC-001.01 — Deterministic scan and I/O semantics.
- [ ] PLC-001.02 — Ladder compile and monitor.
- [ ] PLC-001.03 — Timers counters and fault tests.
- [ ] PLC-001.04 — Motor control closed-loop experiment.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## PLC-002 — Advanced automation

Dependencies: PLC-001,MCH-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] PLC-002.01 — ST FBD SFC shared runtime.
- [ ] PLC-002.02 — Analogue scaling PID and sensors.
- [ ] PLC-002.03 — HMI alarms trends and network faults.
- [ ] PLC-002.04 — Closed-loop process validation.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## REN-001 — Renewables and drives

Dependencies: MCH-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] REN-001.01 — PV irradiance and temperature.
- [ ] REN-001.02 — Battery SOC and inverter model.
- [ ] REN-001.03 — VFD and backup sizing experiments.
- [ ] REN-001.04 — Validation evidence.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## PWR-001 — Power systems

Dependencies: SIM-002,MCH-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] PWR-001.01 — Per-unit and load flow benchmarks.
- [ ] PWR-001.02 — SLD network editor.
- [ ] PWR-001.03 — Fault analysis and phase conventions.
- [ ] PWR-001.04 — Reference solver and independent review.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## PRO-001 — Protection and PQ

Dependencies: PWR-001,SIM-003. Owner/reviewer: unassigned. Evidence: none.

- [ ] PRO-001.01 — Relay curves CT VT and coordination.
- [ ] PRO-001.02 — Differential and breaker timing.
- [ ] PRO-001.03 — Nonlinear harmonic network and resonance.
- [ ] PRO-001.04 — Standards edition and validation review.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## ACA-001 — Academy and certificates

Dependencies: LRN-001,EXP-001,ASM-017. Owner/reviewer: unassigned. Evidence: none.

- [ ] ACA-001.01 — Versioned competency rubrics.
- [ ] ACA-001.02 — Assessment integrity and appeals.
- [ ] ACA-001.03 — Certificate verification and scope.
- [ ] ACA-001.04 — Pilot outcome evidence.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## TWN-001 — Digital twins and forensics

Dependencies: PWR-001,PLC-002,PRO-001,DATA-001,EXT-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] TWN-001.01 — Network and functional twin import.
- [ ] TWN-001.02 — Evidence provenance and private data.
- [ ] TWN-001.03 — Competing hypotheses and uncertainty.
- [ ] TWN-001.04 — Reviewable report and read-only integration.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## RES-001 — Research and multidisciplinary

Dependencies: TWN-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] RES-001.01 — Sandboxed custom models and sweeps.
- [ ] RES-001.02 — Typed mechanical thermal hydraulic ports.
- [ ] RES-001.03 — Co-simulation stability tests.
- [ ] RES-001.04 — FEA CFD adapters validated for stated use.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## P0-006 — Tenant and identity design

Dependencies: P0-002. Owner/reviewer: unassigned. Evidence: none.

- [ ] P0-006.01 — Approve ownership and membership model.
- [ ] P0-006.02 — Approve role/resource policy matrix and threat model.
- [ ] P0-006.03 — Approve RLS, worker, cache, file and AI isolation design.
- [ ] P0-006.04 — Approve data lifecycle and support access policy.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## P0-007 — Inclusive and offline design

Dependencies: P0-003. Owner/reviewer: unassigned. Evidence: none.

- [ ] P0-007.01 — Approve accessible editor and assessment prototypes.
- [ ] P0-007.02 — Approve WCAG 2.2 AA test matrix and accommodations.
- [ ] P0-007.03 — Approve offline confidentiality and conflict policy.
- [ ] P0-007.04 — Approve localisation and device/network budgets.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## TEN-001 — Tenant enforcement

Dependencies: P0-006,P0-004. Owner/reviewer: unassigned. Evidence: none.

- [ ] TEN-001.01 — Non-null tenant ownership and scoped foreign keys.
- [ ] TEN-001.02 — Server membership verification and default deny.
- [ ] TEN-001.03 — RLS and pooled connection isolation tests.
- [ ] TEN-001.04 — Cross-tenant API, file, search, cache and job tests.
- [ ] TEN-001.05 — AI retrieval and result delivery isolation.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## IAM-001 — Identity and access

Dependencies: TEN-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] IAM-001.01 — Scoped roles and resource grants.
- [ ] IAM-001.02 — Multi-membership switching and revocation tests.
- [ ] IAM-001.03 — Privileged MFA and audited support access.
- [ ] IAM-001.04 — Invitation/session/recovery controls.
- [ ] IAM-001.05 — Entitlements separate from authorisation.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## DATA-001 — Data governance

Dependencies: TEN-001,IAM-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] DATA-001.01 — Export and deletion with retention rules.
- [ ] DATA-001.02 — Explicit sharing and revocation.
- [ ] DATA-001.03 — Audit events and protected logs.
- [ ] DATA-001.04 — Confidential data and AI consent policy.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## ACC-001 — Accessible core workflows

Dependencies: P0-007,EDT-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] ACC-001.01 — Keyboard placement and terminal wiring.
- [ ] ACC-001.02 — Screen reader component/net tree and diagnostics.
- [ ] ACC-001.03 — Accessible equations and chart tables.
- [ ] ACC-001.04 — Contrast focus zoom and reduced motion tests.
- [ ] ACC-001.05 — Manual assistive technology review.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## LOC-001 — Localisation

Dependencies: P0-007,CORE-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] LOC-001.01 — Externalised strings and locale formats.
- [ ] LOC-001.02 — Versioned regional engineering profiles.
- [ ] LOC-001.03 — Unit conversion and saved assumptions tests.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## OFF-001 — Offline and synchronisation

Dependencies: P0-007,IAM-001,CORE-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] OFF-001.01 — Scoped caches and explicit offline eligibility.
- [ ] OFF-001.02 — Autosave and idempotent sync.
- [ ] OFF-001.03 — Conflict preservation and recovery.
- [ ] OFF-001.04 — Revocation reconnect and confidential cache tests.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## EXT-001 — Extensibility and resource isolation

Dependencies: P0-002,TEN-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] EXT-001.01 — Versioned plugin capability contract.
- [ ] EXT-001.02 — Sandbox and resource limits.
- [ ] EXT-001.03 — Fair queues and noisy-neighbour tests.
- [ ] EXT-001.04 — Revision conflict and compatibility tests.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## ASM-001 — Assessment contracts

Dependencies: P0-002,P0-006. Owner/reviewer: unassigned. Evidence: none.

- [ ] ASM-001.01 — Versioned question rubric attempt and submission schemas.
- [ ] ASM-001.02 — Immutable model and solver references.
- [ ] ASM-001.03 — Practice versus formal policy contract.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## ASM-002 — Competency framework

Dependencies: P0-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] ASM-002.01 — Objective taxonomy and prerequisite mapping.
- [ ] ASM-002.02 — Evidence-based competency rules.
- [ ] ASM-002.03 — Reviewer approval of safety thresholds.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## ASM-003 — Assessment security design

Dependencies: ASM-001,P0-006. Owner/reviewer: unassigned. Evidence: none.

- [ ] ASM-003.01 — Private bank and answer-key threat model.
- [ ] ASM-003.02 — Server timing and submission recovery policy.
- [ ] ASM-003.03 — AI/tool permission and accommodation policy.
- [ ] ASM-003.04 — Moderation and appeals policy.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## ASM-004 — Assessment UX

Dependencies: P0-007,ASM-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] ASM-004.01 — Personal practice prototype.
- [ ] ASM-004.02 — Lecturer authoring and cohort prototype.
- [ ] ASM-004.03 — Accessible exam and grading prototype.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## ASM-005 — Question bank

Dependencies: ASM-001,ASM-002,IAM-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] ASM-005.01 — Tenant-scoped versioned questions.
- [ ] ASM-005.02 — Review and publish workflow.
- [ ] ASM-005.03 — Hidden answer isolation tests.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## ASM-006 — Self-assessment

Dependencies: ASM-005,LRN-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] ASM-006.01 — Topic difficulty duration and format selection.
- [ ] ASM-006.02 — Practice attempts and feedback.
- [ ] ASM-006.03 — Gap recommendations and retake history.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## ASM-007 — Mathematical evaluator

Dependencies: ASM-005,MAT-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] ASM-007.01 — Units and absolute/relative tolerance tests.
- [ ] ASM-007.02 — Equivalent symbolic answers.
- [ ] ASM-007.03 — Partial credit and unsupported answer review.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## ASM-008 — Practical evaluator

Dependencies: ASM-005,EXP-001,TEN-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] ASM-008.01 — Evaluate submitted topology and solver behaviour.
- [ ] ASM-008.02 — Accept alternative valid designs.
- [ ] ASM-008.03 — Detect unsafe or incorrect solutions.
- [ ] ASM-008.04 — Pin model versions and preserve evidence.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## ASM-009 — Rubric and grading

Dependencies: ASM-007,ASM-008. Owner/reviewer: unassigned. Evidence: none.

- [ ] ASM-009.01 — Versioned rubric and partial marks.
- [ ] ASM-009.02 — Mandatory safety gates and no double counting.
- [ ] ASM-009.03 — Manual review for unsupported results.
- [ ] ASM-009.04 — Deterministic score regression tests.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## ASM-010 — Institutional assessment builder

Dependencies: ASM-009,ASM-004,ASM-013. Owner/reviewer: unassigned. Evidence: none.

- [ ] ASM-010.01 — Private authoring and moderator publish.
- [ ] ASM-010.02 — Schedule attempts tools and marks.
- [ ] ASM-010.03 — Version locking and reusable banks.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## ASM-011 — Formal examination runtime

Dependencies: ASM-010,ASM-003,ACC-001,OFF-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] ASM-011.01 — Server timing and enrolment authorisation.
- [ ] ASM-011.02 — Accommodation and interruption recovery.
- [ ] ASM-011.03 — Immutable idempotent submission.
- [ ] ASM-011.04 — Hidden tests and AI bypass negative tests.
- [ ] ASM-011.05 — Independent exam integrity review.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## ASM-012 — Scenario generation

Dependencies: ASM-008. Owner/reviewer: unassigned. Evidence: none.

- [ ] ASM-012.01 — Seeded reproducible parameter and fault variants.
- [ ] ASM-012.02 — Solvability and comparable difficulty review.
- [ ] ASM-012.03 — Reject invalid variants.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## ASM-013 — Academic administration

Dependencies: IAM-001,ASM-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] ASM-013.01 — Faculty department course and cohort scopes.
- [ ] ASM-013.02 — Enrolment and lecturer permissions.
- [ ] ASM-013.03 — Cross-cohort grade access tests.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## ASM-014 — Moderation and appeals

Dependencies: ASM-011. Owner/reviewer: unassigned. Evidence: none.

- [ ] ASM-014.01 — Grade revision audit and reasoned overrides.
- [ ] ASM-014.02 — Independent moderation and release.
- [ ] ASM-014.03 — Appeal resolution preserving original evidence.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## ASM-015 — Competency analytics

Dependencies: ASM-006,ASM-009. Owner/reviewer: unassigned. Evidence: none.

- [ ] ASM-015.01 — Objective-level individual reports.
- [ ] ASM-015.02 — Scoped cohort aggregates and privacy controls.
- [ ] ASM-015.03 — Reviewed recommendations.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## ASM-016 — PLC practical assessment

Dependencies: PLC-001,ASM-008. Owner/reviewer: unassigned. Evidence: none.

- [ ] ASM-016.01 — Deterministic I/O and timing test sequences.
- [ ] ASM-016.02 — Equivalent programme acceptance.
- [ ] ASM-016.03 — Fault and safety rubric review.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## ASM-017 — Credentials

Dependencies: ASM-014,ASM-015. Owner/reviewer: unassigned. Evidence: none.

- [ ] ASM-017.01 — Versioned competency transcript.
- [ ] ASM-017.02 — Minimal verification and revocation.
- [ ] ASM-017.03 — Issuer scope and accreditation wording review.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## ASM-018 — LMS integration

Dependencies: ASM-014,ASM-013. Owner/reviewer: unassigned. Evidence: none.

- [ ] ASM-018.01 — LTI tenant mapping and scoped launch.
- [ ] ASM-018.02 — Grade passback and replay protection.
- [ ] ASM-018.03 — QTI supported subset and interoperability tests.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## Review record template

Requirement ID; criterion; expected; actual; test command/artifact; exact SHA; reviewer; date; decision; residual limitation; follow-up issue.

## Founder learning record

Date; topic; experiment/model version; hand calculation; prediction; measured result; discrepancy; explanation; usability/physics defect; follow-up.

## Change control

New scope requires approved requirement ID, dependencies and criteria. Deferred criteria remain visible and do not count as accepted. A release gate cannot be bypassed by changing status or deleting criteria.

## Phase gates and traceability

- Phase 0: P0-001–007 and ASM-001–004 accepted; no production development before architecture approval (disposable spikes allowed).
- Phase 1: TEN-001/IAM-001 before real user data; ACC-001/OFF-001/LOC-001 before pilot; ASM-005–009 for practice and practical grading slice. Existing engineering packages retain their dependencies.
- Phase 2: ASM-010–016 for institutional examinations, analytics and PLC assessment as relevant. Formal examination release requires ASM-011 and ASM-014 acceptance, including accessibility and security review.
- Phase 3: ASM-017–018 credentials and LMS integration. DATA-001 and EXT-001 before confidential plant onboarding.

For each criterion record requirement source (master section/ID), expected outcome, actual outcome, status (pending/partial/verified/accepted/blocked), evidence link, exact SHA, reviewer, date and remaining work. A partial criterion remains unticked. Record negative tests and known limitations; acceptance requires independent evidence. Package progress is computed from accepted mandatory criteria only. Review counts and dependencies when scope changes; do not delete deferred work.

Change history: v0.4 adds tenancy, identity, accessibility, localisation, offline, data governance, resource isolation and assessment packages; retains all v0.3 criteria. No acceptance evidence supplied.

## Documentation evidence (not acceptance)

| Package | Draft evidence | Remaining gate |
|---|---|---|
| P0-001 | EVL-001, EVL-003, register | Approval and governance evidence |
| P0-002 | EVL-002 | Detailed contracts, ADR decisions and independent review |
| P0-003 | EVL-012 | Clickable prototypes and usability acceptance |
| P0-005 / P0-006 / P0-007 | EVL-001, EVL-002, EVL-003, EVL-012 | Specialist specifications and review |
| ASM-001–004 | EVL-001, EVL-002, EVL-012 | Detailed assessment contracts, security and prototype review |

All original 53 package statuses and 201 acceptance checkboxes remain unchanged: no independent acceptance evidence supplied. Draft evidence does not satisfy a complete package. Weekly review must reconcile register, tracker and affected specifications; record partial work and blockers without ticking incomplete criteria.

## Controlled baseline and synchronisation

Baseline Mhizha v0.6 (12 December 2026), proposed for approval. The six current specifications and DOCUMENT_REGISTER.md form one release set. Earlier v0.1–v0.4 product drafts and earlier specialist drafts are historical inputs, not active instructions. EVL-001 owns product scope; EVL-002 owns architecture; EVL-003 owns governance; EVL-012 owns experience requirements; EVL-014 owns implementation status. Detailed future specifications refine these contracts without silently overriding them. Conflicts block affected work until resolved by an approved change/ADR. No draft implies implementation or independent acceptance.

Shared invariants: five pillars Learn, Experiment, Engineer, Assess, Research; one canonical versioned engineering graph and units contract; personal and institutional tenant isolation from first persisted user data; accessible core workflows (WCAG 2.2 AA target); low-bandwidth and offline practice with confidential data restricted; internationalisation; independent model validation; practical and self-assessment using common solvers; formal exam answers and grading server-authoritative; equivalent solutions and partial credit; founder learning every fortnight; modular, documented code and evidence-based acceptance. Free pilot and future funding/commercial structure remain separate decisions. All technology choices and numerical targets remain proposed until reviewed.

## Learning experience control (baseline v0.6)
EVL-032 is authoritative for instructional design and learner acceptance; EVL-008 owns curriculum scope, EVL-010/031 formal assessment, EVL-012 interface patterns, EVL-002 technical contracts and EVL-014 delivery evidence. Learning completion, demonstrated competency and developer acceptance are distinct. Every learner-facing module has its own evidence-based learning gate; technical completion alone cannot release a learning module. LXP-001–005 track platform capabilities; per-module records track individual lessons and experiments. No compulsory streaks or prerequisite locks for exploration; formal credential prerequisites remain enforceable.

Phase 0 adds LXP-001; pilot release adds LXP-004 for pilot modules. LXP-005 follows pilot. Controlled learner testing is allowed before release acceptance.

## LXP-001 — Instructional design and prototypes

Dependencies: P0-003,ASM-002. Owner/reviewer: unassigned. Evidence: none.

- [ ] LXP-001.01 — Approve learning objectives and activity contract with instructional reviewer.
- [ ] LXP-001.02 — Prototype direct topic entry, refresher, guided and free modes.
- [ ] LXP-001.03 — Test accessible novice and professional journeys.
- [ ] LXP-001.04 — Approve learner evidence and pilot measurement protocol.

Status: Not started. PR/SHA/test artifact/date: pending.

## LXP-002 — Learner progress and revision

Dependencies: LXP-001,LRN-001,IAM-001,OFF-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] LXP-002.01 — Versioned activity completion and separate competency evidence.
- [ ] LXP-002.02 — Resume and cross-device sync without duplicate progress.
- [ ] LXP-002.03 — Optional goals and spaced revision with opt-out.
- [ ] LXP-002.04 — Tenant-scoped progress access and deletion tests.

Status: Not started. PR/SHA/test artifact/date: pending.

## LXP-003 — Interactive learning and feedback

Dependencies: LXP-001,EXP-001,INS-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] LXP-003.01 — Reviewed explanations at three depths and contextual prerequisites.
- [ ] LXP-003.02 — Prediction, experiment, calculation and explanation linked to validated results.
- [ ] LXP-003.03 — Graduated hints and misconception-specific feedback.
- [ ] LXP-003.04 — Accessible alternatives and independent practice.

Status: Not started. PR/SHA/test artifact/date: pending.

## LXP-004 — Learning module acceptance and pilot

Dependencies: LXP-002,LXP-003,ASM-006,ASM-009,ACC-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] LXP-004.01 — Per-module learning acceptance records with evidence.
- [ ] LXP-004.02 — Representative learner usability and accessibility sessions.
- [ ] LXP-004.03 — Baseline, post-test and transfer assessment with limitations.
- [ ] LXP-004.04 — Founder feedback and independent instructional review.
- [ ] LXP-004.05 — Resolve blocking learning defects before general release.

Status: Not started. PR/SHA/test artifact/date: pending.

## LXP-005 — Content lifecycle and learning analytics

Dependencies: LXP-004,ASM-015. Owner/reviewer: unassigned. Evidence: none.

- [ ] LXP-005.01 — Versioned content review and retirement workflow.
- [ ] LXP-005.02 — Privacy-preserving cohort analytics with role restrictions.
- [ ] LXP-005.03 — Retention follow-up and improvement backlog.
- [ ] LXP-005.04 — Regression reopens affected learning acceptance.

Status: Not started. PR/SHA/test artifact/date: pending.

Per-module checklist template: see EVL-032. Instantiate with unique module ID, revision and linked package; report separately from the 247 platform criteria. No template checkbox counts as accepted.


## v0.7 additional packages
Phase 0 design: DES-001 and COM-001; IEE contract design before implementation. Payment activation is not a free pilot gate. Pilot learning modules with explainers require IEE-002 and DES-002 acceptance.

### IEE-001 — Explainer runtime

Dependencies: CORE-001,SIM-001,LXP-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] IEE-001.01 — Versioned manifest and shared solver contract.
- [ ] IEE-001.02 — Accessible controls and output alternatives.
- [ ] IEE-001.03 — Lab handoff preserves model and parameters.
- [ ] IEE-001.04 — Cancellation, error and offline behaviour tested.

Status: Not started. PR/SHA/test artifact/date: pending.

### IEE-002 — Explainer authoring and acceptance

Dependencies: IEE-001,LXP-003. Owner/reviewer: unassigned. Evidence: none.

- [ ] IEE-002.01 — Authoring and per-explainer evidence template.
- [ ] IEE-002.02 — Reference model and parameter bounds verified.
- [ ] IEE-002.03 — Learner and accessibility review recorded.
- [ ] IEE-002.04 — Regression and content versioning tested.

Status: Not started. PR/SHA/test artifact/date: pending.

### DES-001 — Visual identity and tokens

Dependencies: P0-003. Owner/reviewer: unassigned. Evidence: none.

- [ ] DES-001.01 — Approve palette and typography with contrast evidence.
- [ ] DES-001.02 — Central semantic tokens for both themes.
- [ ] DES-001.03 — Prototype representative learning and lab screens.
- [ ] DES-001.04 — Document chart, phase and status conventions.

Status: Not started. PR/SHA/test artifact/date: pending.

### DES-002 — Accessible component library

Dependencies: DES-001,ACC-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] DES-002.01 — Keyboard and screen reader component tests.
- [ ] DES-002.02 — Theme and responsive visual regression.
- [ ] DES-002.03 — Focus and contrast checks.
- [ ] DES-002.04 — Reusable explainer and assessment patterns.

Status: Not started. PR/SHA/test artifact/date: pending.

### COM-001 — Commercial and entitlement design

Dependencies: P0-002. Owner/reviewer: unassigned. Evidence: none.

- [ ] COM-001.01 — Approve pricing hypotheses and free pilot policy.
- [ ] COM-001.02 — Versioned grant and capability contracts.
- [ ] COM-001.03 — Cost and regional payment feasibility review.
- [ ] COM-001.04 — Security and entitlement separation reviewed.

Status: Not started. PR/SHA/test artifact/date: pending.

### COM-002 — Billing and licensing

Dependencies: COM-001,IAM-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] COM-002.01 — Pilot grants and seat lifecycle tested.
- [ ] COM-002.02 — Quota and tenant isolation tests.
- [ ] COM-002.03 — Payment adapter idempotency and reconciliation.
- [ ] COM-002.04 — Downgrade, export and refund tests.
- [ ] COM-002.05 — Founder and legal approval before payment activation.

Status: Not started. PR/SHA/test artifact/date: pending.

### DOC-001 — Specification readiness

Dependencies: P0-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] DOC-001.01 — All 36 drafts registered with owners and reviewers assigned.
- [ ] DOC-001.02 — Cross-document requirements and conflicts reviewed.
- [ ] DOC-001.03 — Phase 0 contracts approved; later drafts have explicit maturation gates.
- [ ] DOC-001.04 — Approval evidence and baseline tag recorded.

Status: Not started. PR/SHA/test artifact/date: pending.

### RES-002 — Research contracts and custom model runtime

Dependencies: CORE-001,EXT-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] RES-002.01 — Typed custom model interface and versioned manifest.
- [ ] RES-002.02 — Isolated execution with resource and network controls.
- [ ] RES-002.03 — Analytical/reference benchmark and convergence evidence.
- [ ] RES-002.04 — Unsupported methods and errors explicitly reported.
- [ ] RES-002.05 — Research export pins code, data and environment.

Status: Not started. PR/SHA/test artifact/date: pending.

### RES-003 — Scientific workflows and reproducibility

Dependencies: RES-002,MAT-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] RES-003.01 — Data import and provenance with units.
- [ ] RES-003.02 — Calibration and held-out validation.
- [ ] RES-003.03 — Sweeps, sensitivity, Monte Carlo and optimisation verified.
- [ ] RES-003.04 — Uncertainty and convergence diagnostics.
- [ ] RES-003.05 — Independent replay of reproducibility bundle.

Status: Not started. PR/SHA/test artifact/date: pending.

### RES-004 — Research product acceptance

Dependencies: RES-003,COM-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] RES-004.01 — Independent researcher completes original investigation.
- [ ] RES-004.02 — Publication-quality figures and raw data export.
- [ ] RES-004.03 — Compute cost and quota model validated.
- [ ] RES-004.04 — Paid tier capability gate and founder approval.

Status: Not started. PR/SHA/test artifact/date: pending.

### P0-008 — Commencement and first vertical slice plan

Dependencies: P0-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] P0-008.01 — Assign accountable team and independent reviewers.
- [ ] P0-008.02 — Approve budget, pilot scope and weekly cadence.
- [ ] P0-008.03 — Define first circuit learning slice and evidence matrix.
- [ ] P0-008.04 — Approve dependency-ordered sprint backlog.

Status: Not started. PR/SHA/test artifact/date: pending.

### ASSUR-001 — Founder-led assurance

Dependencies: P0-005. Owner/reviewer: unassigned. Evidence: none.

- [ ] ASSUR-001.01 — Passport schema and independent reference fixtures approved.
- [ ] ASSUR-001.02 — Reviewer procurement and conflict policy recorded.
- [ ] ASSUR-001.03 — Release gates prevent unsupported validation claims.
- [ ] ASSUR-001.04 — Regression evidence links exact model and SHA.

Status: Not started. PR/SHA/test artifact/date: pending.

### CUR-001 — Complete curriculum inventory

Dependencies: P0-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] CUR-001.01 — All domain modules inventoried with stable IDs.
- [ ] CUR-001.02 — Module-specific objectives and activity plans reviewed.
- [ ] CUR-001.03 — Content dependencies and priorities linked.
- [ ] CUR-001.04 — Authoring and review status tracked independently.

Status: Not started. PR/SHA/test artifact/date: pending.

### CUR-002 — Content production and acceptance

Dependencies: CUR-001,LRN-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] CUR-002.01 — Lessons authored with sources and worked examples.
- [ ] CUR-002.02 — Model and assessment evidence linked.
- [ ] CUR-002.03 — Accessible learning and pilot review recorded.
- [ ] CUR-002.04 — Content revision invalidation tested.

- [ ] STD-001-A — Every applicable module records verified standard edition, jurisdiction, scope and authorised source.
- [ ] STD-001-B — Standards exercises include evidence, criterion, result and indeterminate handling.
- [ ] STD-001-C — Standards rules versioned separately from physical models; no unlicensed tables.
- [ ] STD-001-D — Assessment tests standards selection and application, not memorisation alone.
- [ ] CUR-EXP-A — Every module expanded beyond starter draft with specific lesson content and independently checked answer keys.
- [ ] CUR-EXP-B — Every applicable fixture implemented, accessible and learner tested.

Status: Not started. PR/SHA/test artifact/date: pending.

### MON-001 — Live project control

Dependencies: P0-004. Owner/reviewer: unassigned. Evidence: none.

- [ ] MON-001.01 — Feature and issue schema with acceptance evidence.
- [ ] MON-001.02 — Event-driven reporting and stale-state handling tested.
- [ ] MON-001.03 — Reconciliation and permissions tested.
- [ ] MON-001.04 — Progress totals independently reproduced.

Status: Not started. PR/SHA/test artifact/date: pending.

### MON-002 — Developer continuity

Dependencies: MON-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] MON-002.01 — Session log and handover required by PR workflow.
- [ ] MON-002.02 — Clean checkout and test instructions verified.
- [ ] MON-002.03 — Incoming developer reproduces task without author assistance.
- [ ] MON-002.04 — Release and known issue records reconciled.

Status: Not started. PR/SHA/test artifact/date: pending.

## v0.9 coordinated amendment

EVL-034/035/036 add assurance, curriculum and monitoring packages; per-module evidence is separate from feature acceptance.



## v0.18 — controlling practical engineering amendment

PRA-01–12 are pending mapping into existing packages and criteria; no acceptance or count change. First milestone is the complete DC workshop gate.


## v0.19 — engineering literacy and mobile access
Map LIT-01–04 and MOB-01–03 into existing acceptance criteria or controlled additions before implementation; no acceptance claimed.


## v0.20 — Contextual learning amendment
Apply CTX-01–05 in ENGINEERING_LITERACY_MOBILE.md as controlling requirements. Embed equipment, symbols, language and instruments within sequenced lessons; library access alone does not satisfy learning or acceptance. Audit and tracker mapping pending; no implementation claimed.


## v0.21 — Contextual tools, workmanship and safety
Apply TLS-01–02 and SAF-P01–05 in TOOLS_WORKMANSHIP_SAFETY.md as controlling requirements. Embed risk-proportionate safety and tool competence in lessons and practical assessments; safety-critical failures block competency acceptance. Audit and tracker mapping pending; no implementation or independent review claimed.


## v0.22 — Physical causality
Apply CAU-01–04 in EVL-032: explain physical causes and measurement before parameter manipulation; distinguish illustrative scenarios from validated models. Audit and tracker mapping pending.


## v0.23 — Universal real-world fidelity
Apply RWF-01–08 in REAL_WORLD_FIDELITY.md to every module and lesson. Require recognisable equipment and authentic engineering context, linked representations, realistic actions and evidence of transfer; abstractions require justification. Mobile and independent review gates apply. Audit and tracker mapping pending; no implementation claimed.


## v0.24 — Curriculum balance
Apply BAL-01–07 in CURRICULUM_BALANCE.md. Require finite pathways, progressive depth, reusable knowledge, realistic workload and measured completion without compromising essential competence or safety. Audit and tracker mapping pending; no implementation claimed.


## v0.28 — Live development control
Apply [DEVELOPMENT_CONTROL.md](DEVELOPMENT_CONTROL.md) CTRL-01–06 and [ROADMAP.md](ROADMAP.md). Update affected tracker, to-do, evidence and handover every work session; gate transitions require recorded verification and approval. Next: source integrity, specification reconciliation, curriculum audit/reference review. No stage accepted; CI and monitoring pending.
