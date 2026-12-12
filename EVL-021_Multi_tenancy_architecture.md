# EVL-021 — Multi-tenancy architecture

Revision 0.1 | Baseline v0.10 | 12 December 2026 | Draft for review

Owner/reviewer roles: Backend lead / security reviewer; individuals unassigned. Parent EVL-001; tracker EVL-014. Related specifications: EVL-002, EVL-015, EVL-022.

## Scope and technical requirements

Personal workspace and institution tenants; user may hold multiple memberships. Every private resource carries tenant_id; composite foreign keys prevent cross-tenant references. Server derives tenant from verified membership, never client claim alone. PostgreSQL RLS default deny, non-bypass app role, transaction-local context; explicit scoped repository queries. Object keys, caches, search, queues, AI and exports inherit tenant scope. Public catalogue separate. Explicit audited sharing; no implicit admin access.

## Acceptance and evidence

Two-tenant negative matrix for CRUD, search, files, jobs, cache, AI, exports, assessment and billing; missing context fails closed; pooled connection context reset tested.

- [ ] Detailed interface or workflow reviewed against parent and dependencies.
- [ ] Applicable security, tenancy, accessibility and performance requirements traced.
- [ ] Acceptance evidence and independent review recorded in EVL-014 before release.

## Delivery and limitations

This is a first specialist draft, not an executable implementation or approved contract. Resolve interface details, applicable standards editions, test fixtures and measurable limits in the linked work package before coding. Use shared engineering core, tenant isolation, accessible alternatives, versioned evidence and learning acceptance where applicable. Changes require ADR/impact review. No acceptance claimed.