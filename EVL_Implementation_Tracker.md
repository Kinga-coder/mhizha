# EVL-014 — Master implementation tracker

Version 0.3 | Proposed baseline | 12 December 2026

All packages start **Not started**; drafting a specification does not constitute acceptance. Each checkbox is a mandatory acceptance criterion; tick only after evidence and reviewer approval. Progress = accepted criteria / mandatory criteria. Use statuses Not started / Specified / In development / Partial / Implemented / Verified / Accepted / Released / Blocked / Deferred. Record owner, reviewer, issue, PR, exact SHA, test artifact, date, limitations and blocker per package. No evidence yet. Update in repository alongside work; reopen on regression.

| ID | Package | Dependencies | Status | Accepted / total |
|---|---|---|---|---|
| P0-001 | Product and governance | None | Not started | 0/3 |
| P0-002 | Architecture and contracts | P0-001 | Not started | 0/4 |
| P0-003 | UX prototype | P0-001 | Not started | 0/4 |
| P0-004 | Repository and CI | P0-002 | Not started | 0/4 |
| P0-005 | Assurance and security | P0-002 | Not started | 0/4 |
| CORE-001 | Canonical graph and units | P0-002 | Not started | 0/4 |
| EDT-001 | Circuit editor | CORE-001,P0-003 | Not started | 0/5 |
| SIM-001 | DC solver | CORE-001,P0-005 | Not started | 0/4 |
| SIM-002 | AC solver | SIM-001 | Not started | 0/4 |
| UI-001 | Physical equipment views | EDT-001 | Not started | 0/3 |
| MAT-001 | Notebook | CORE-001 | Not started | 0/4 |
| INS-001 | Instruments | SIM-001,UI-001 | Not started | 0/4 |
| SIM-003 | Harmonics introduction | SIM-002,INS-001 | Not started | 0/4 |
| LRN-001 | Learning framework | P0-003 | Not started | 0/4 |
| EXP-001 | Free sandbox | EDT-001,SIM-001,MAT-001 | Not started | 0/4 |
| OPS-001 | Persistence and pilot readiness | CORE-001,P0-005 | Not started | 0/5 |
| ELE-001 | Three-phase and domestic | SIM-002,EXP-001 | Not started | 0/4 |
| MCH-001 | Transformers and machines | SIM-002 | Not started | 0/4 |
| PLC-001 | PLC runtime and editor | CORE-001,EDT-001 | Not started | 0/4 |
| PLC-002 | Advanced automation | PLC-001,MCH-001 | Not started | 0/4 |
| REN-001 | Renewables and drives | MCH-001 | Not started | 0/4 |
| PWR-001 | Power systems | SIM-002,MCH-001 | Not started | 0/4 |
| PRO-001 | Protection and PQ | PWR-001,SIM-003 | Not started | 0/4 |
| ACA-001 | Academy and certificates | LRN-001,EXP-001 | Not started | 0/4 |
| TWN-001 | Digital twins and forensics | PWR-001,PLC-002,PRO-001 | Not started | 0/4 |
| RES-001 | Research and multidisciplinary | TWN-001 | Not started | 0/4 |

## P0-001 — Product and governance

Dependencies: None. Owner/reviewer: unassigned. Evidence: none.

- [ ] P0-001.01 — Approve v0.3 scope and legal/funding decisions.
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

Dependencies: P0-002. Owner/reviewer: unassigned. Evidence: none.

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

Dependencies: CORE-001,P0-005. Owner/reviewer: unassigned. Evidence: none.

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

Dependencies: LRN-001,EXP-001. Owner/reviewer: unassigned. Evidence: none.

- [ ] ACA-001.01 — Versioned competency rubrics.
- [ ] ACA-001.02 — Assessment integrity and appeals.
- [ ] ACA-001.03 — Certificate verification and scope.
- [ ] ACA-001.04 — Pilot outcome evidence.

Status: Not started. PR/SHA/test artifact/date: pending. Blockers/limitations: to be assessed.

## TWN-001 — Digital twins and forensics

Dependencies: PWR-001,PLC-002,PRO-001. Owner/reviewer: unassigned. Evidence: none.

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

## Review record template

Requirement ID; criterion; expected; actual; test command/artifact; exact SHA; reviewer; date; decision; residual limitation; follow-up issue.

## Founder learning record

Date; topic; experiment/model version; hand calculation; prediction; measured result; discrepancy; explanation; usability/physics defect; follow-up.

## Change control

New scope requires approved requirement ID, dependencies and criteria. Deferred criteria remain visible and do not count as accepted. A release gate cannot be bypassed by changing status or deleting criteria.