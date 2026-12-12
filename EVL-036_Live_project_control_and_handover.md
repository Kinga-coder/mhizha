# EVL-036 — Live project control and handover

Revision 0.1 | Baseline v0.10 | Draft; owner/reviewer unassigned

GitHub issues and PRs are authoritative for work events; versioned feature register is authoritative for acceptance evidence. Generate PROJECT_STATUS.md, KNOWN_ISSUES.md and NEXT_ACTIONS.md from issue/PR events and registry, with source timestamp, SHA, sync errors and stale indicator. No manual competing totals. Use GitHub Actions on issue/PR/push/workflow_dispatch plus periodic reconciliation; permissions least privilege, no secrets in reports, avoid recursive bot commits. Failed sync preserves last good snapshot and flags stale. Use pagination, idempotent generation and concurrency control. No automation installed yet.

Every issue has ID, type, severity, owner, dependencies, spec/criterion IDs, reproduction, expected/actual, status, evidence, next action. Every PR references issues, exact tests, docs, model/learning impact and reviewer. Merge is not acceptance. Record per-criterion evidence and approval; reopen on regression. Track software, physics, content, learning, accessibility and security independently.

Every session ends with DEVELOPMENT_LOG.md append (UTC, actor, scope, files, SHA/PR, tests actual results, blockers, decisions, next action) and HANDOVER.md update (environment, commands, branch, last known good SHA, pending changes, issues, dependencies, next steps). Never store credentials. New developer performs clean checkout, build/test and reproduces first task; document failures. CHANGELOG.md records released changes only. AGENTS.md requires reading baseline and handover, no invented tests, no self approval, update records before ending session. Founder can monitor status without coding. Repository and automation remain unconfigured.


## v0.10 curriculum and standards integration
The 191 module IDs are retained. See CURRICULUM_REGISTER.csv, curriculum/ and STANDARDS_REGISTER.md. Each module has a topic-specific starter explanation and investigation, not a complete reviewed lesson. Standards application is a distinct acceptance gate: edition, jurisdiction, scope, authorised source, evidence and conclusion must be recorded. No unsupported compliance claim. Track authored, expanded, source reviewed, engineering verified, implemented, learner tested and accepted separately.