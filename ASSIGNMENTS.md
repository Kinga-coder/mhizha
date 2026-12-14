# Implementation assignments · planning only

2026-12-14 UTC · All three are planned, with owner and independent reviewer unassigned. Complexity estimates describe relative integration effort. No budget, schedule or technical choice is approved here. Tests below are proposed exit evidence. None has run for these assignments. Require recorded approval at every applicable gate. The supplement IDs in REQUIREMENTS.json remain proposals.

## TASK-004 · Development infrastructure and architecture · high

**Priority 1.** Depends on formal Gate A, founder scope, team and budget decisions, a reviewed equipment contract and resolution of P0-001, P0-002, P0-004–007 and ASSUR-001 dependencies. Sprint 001 reference review and Gate B precede workshop implementation. Separate design and disposable evaluation from production. EVL-018 options remain proposals.

- Scope a minimal development environment, approved architecture decision records, typed interfaces, dependency and licence controls, reproducible CI, test fixtures, threat model, backup and rollback. Exclude production deployment, engine adoption, lesson expansion and permission changes without separate authorisation.
- Exit evidence for P0-002.01–04 includes reviewed graph, port, units, API and solver boundaries with version compatibility tests and documented alternatives. Record ADR decision makers and evidence before selecting technologies.
- P0-004.01–04 and MON-002.02–03 require a second operator to reproduce setup from a clean checkout. Run lockfile, import, lint, type, unit, integration, secret and licence checks. Demonstrate a failing fixture blocks progression and capture a redacted protection test and SBOM.
- P0-005.01–04 require predeclared tolerances, threat model, isolation tests, performance budgets and restore/rollback rehearsal. Blockers include unresolved approvals, private plan, reviewers, fixture rights and stack selection.

## TASK-005 · Canonical equipment, terminals and connectivity · high

**Priority 2.** Depends on TASK-004, recorded P0-002/006 decisions, the approved [equipment contract](EQUIPMENT_MODEL_CONTRACT.md), asset rights, specialist review and applicable Phase 0 approval. CORE-001, EDT-001, UI-001, PRA-02–04, RWF-02–03, LIT-01/03.

- Limit the initial registry to the virtual low-voltage supply, resistor, switch, fuse, meter and leads. Version typed ports, stable terminal IDs, ratings and units, model assumptions, limits, provenance and accessibility labels. Separate layout from connectivity. Exclude full solver, production UI, new disciplines and live equipment.
- CORE-001.01–04 require round-trip serialisation, migrations, deterministic snapshots and negative unit, unknown-port and duplicate-ID tests. Verify an invalid graph is reported without silent repair.
- EDT-001.02–05 and UI-001.01–03 require identical canonical nets across view edits, crossing versus junction fixtures, undo/redo and save/reopen. Compare terminal maps against authorised reference assets and independently review recognisability. Record keyboard and tap interaction contracts for the next slice.
- Blockers include approved symbol conventions and equipment sources, interface decisions, safety constraints, representation review and approved test tolerances.

## TASK-006 · Functional virtual DC workshop · very high

**Priority 3.** Depends on TASK-004/005, Phase 0 approvals and Gate B including the 191-draft audit, DC-03 review, asset permissions, safety and minimum mathematics prerequisites. Use Sprint 001 Gate C for functional evidence and Gate D for independent verification and learner evidence.

- Scope one low-voltage virtual workshop. Identify equipment, read ratings and schematic, predict, connect, operate, measure voltage and current, explain physical causes, diagnose a hidden open connection and independently submit for rubric feedback. No live control, mains instruction, unapproved dependency, PV implementation or reuse of PR #1 by assumption.
- SIM-001.01–04 and INS-001.01–04 require analytical series/parallel comparisons, independent solver reference, residuals, conservation and reviewed tolerances. Test conflicting sources, floating networks, invalid probes, wrong ranges and loading. Show limitations explicitly.
- PRA-05/06/08–10, CAU-01–04, TLS-01/02, SAF-P01–05 and ASM-008/009 require realistic tools, causal reasoning and safe decisions. Replay a maximal-score unsafe submission and require competency denial. Withhold independent solutions. Record no inference of physical certification.
- MOB-01–03, ACC-001, OFF-001, LINK-01–05 and LXP-004 require the full task on representative Android and iOS browsers, touch without drag, keyboard and assistive technology. Test low bandwidth, offline fixture, interruption, protected references, tenant switch, save/reopen and transfer to an unseen case. Collect consented learner observations and independent engineering, safety and instructional review.
- Blockers include validated models, named specialists, reference devices, learner consent, reviewed grading rules and working infrastructure. PV follows DC after the relevant decision. AC and prerequisite study remain in the curriculum.
