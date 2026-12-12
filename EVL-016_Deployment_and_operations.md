# EVL-016 — Deployment and operations

Revision 0.1 | Baseline v0.10 | 12 December 2026 | Draft for review

Owner/reviewer roles: Platform engineer / security and operations reviewers; individuals unassigned. Parent EVL-001; tracker EVL-014. Related specifications: EVL-015, EVL-027.

## Scope and technical requirements

Separate dev/staging/prod; reproducible Docker builds, locked dependencies, CI artifacts and migration review. Deploy API/web and isolated workers; managed PostgreSQL and object storage candidate. Health/readiness probes, structured logs, metrics and traces with correlation IDs, no sensitive payloads. Backup encrypted DB/files; proposed pilot RPO 24h/RTO 8h subject to restore drill. Feature flags, canary or staged rollout, rollback compatible migrations and incident runbook.

## Acceptance and evidence

Restore to isolated environment; deploy/rollback rehearsal; worker failure and queue recovery; alerts and secret rotation; record actual RPO/RTO.

- [ ] Detailed interface or workflow reviewed against parent and dependencies.
- [ ] Applicable security, tenancy, accessibility and performance requirements traced.
- [ ] Acceptance evidence and independent review recorded in EVL-014 before release.

## Delivery and limitations

This is a first specialist draft, not an executable implementation or approved contract. Resolve interface details, applicable standards editions, test fixtures and measurable limits in the linked work package before coding. Use shared engineering core, tenant isolation, accessible alternatives, versioned evidence and learning acceptance where applicable. Changes require ADR/impact review. No acceptance claimed.

## v0.9 coordinated amendment

Implement reporting automation with least privilege, failure alerts and reconciliation per EVL-036.