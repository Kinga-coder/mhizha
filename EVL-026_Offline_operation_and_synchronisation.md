# EVL-026 — Offline operation and synchronisation

Revision 0.1 | Baseline v0.10 | 12 December 2026 | Draft for review

Owner/reviewer roles: Frontend/backend lead / security reviewer; individuals unassigned. Parent EVL-001; tracker EVL-014. Related specifications: EVL-004, EVL-021, EVL-022.

## Scope and technical requirements

PWA caches public content and approved local projects in IndexedDB; no protected exam answers. Offline edits append operation IDs with base revision; server authenticates and authorises on reconnect, idempotent sync; conflict creates branch or explicit merge, never silent overwrite. Clear scoped caches on logout/tenant switch; bounded offline grants and disclosed revocation limits. Formal offline exams deferred pending integrity design.

## Acceptance and evidence

Test airplane mode, interrupted sync, duplicate operations, conflict, quota, revoked membership, tenant switch and recovery; no loss of acknowledged edits.

- [ ] Detailed interface or workflow reviewed against parent and dependencies.
- [ ] Applicable security, tenancy, accessibility and performance requirements traced.
- [ ] Acceptance evidence and independent review recorded in EVL-014 before release.

## Delivery and limitations

This is a first specialist draft, not an executable implementation or approved contract. Resolve interface details, applicable standards editions, test fixtures and measurable limits in the linked work package before coding. Use shared engineering core, tenant isolation, accessible alternatives, versioned evidence and learning acceptance where applicable. Changes require ADR/impact review. No acceptance claimed.