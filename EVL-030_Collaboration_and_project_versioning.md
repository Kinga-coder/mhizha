# EVL-030 — Collaboration and project versioning

Revision 0.1 | Baseline v0.10 | 12 December 2026 | Draft for review

Owner/reviewer roles: Core/backend lead / security reviewer; individuals unassigned. Parent EVL-001; tracker EVL-014. Related specifications: EVL-004, EVL-021, EVL-026.

## Scope and technical requirements

Project revisions immutable with parent(s), author, timestamp, graph hash, model versions and layout. Optimistic concurrency via base revision/ETag; conflicting edits branch and require explicit merge. Comments and sharing scoped to project; roles viewer/editor/reviewer. Runs and submissions pin revisions. Export portable manifest and data; import validates schema and permissions. Real-time coediting later.

## Acceptance and evidence

Test concurrent save, branch/merge, revoked collaborator, historical replay, export/import and cross-tenant sharing denial.

- [ ] Detailed interface or workflow reviewed against parent and dependencies.
- [ ] Applicable security, tenancy, accessibility and performance requirements traced.
- [ ] Acceptance evidence and independent review recorded in EVL-014 before release.

## Delivery and limitations

This is a first specialist draft, not an executable implementation or approved contract. Resolve interface details, applicable standards editions, test fixtures and measurable limits in the linked work package before coding. Use shared engineering core, tenant isolation, accessible alternatives, versioned evidence and learning acceptance where applicable. Changes require ADR/impact review. No acceptance claimed.