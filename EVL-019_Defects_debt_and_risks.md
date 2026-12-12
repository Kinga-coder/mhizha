# EVL-019 — Defects, debt and risks

Revision 0.1 | Baseline v0.10 | 12 December 2026 | Draft for review

Owner/reviewer roles: Delivery lead / technical and product reviewers; individuals unassigned. Parent EVL-001; tracker EVL-014. Related specifications: EVL-003, EVL-014.

## Scope and technical requirements

Register ID, type, severity, impact, affected versions, evidence, owner, mitigation, due date, status and linked tests. Initial risks: numerical error, scope creep, reviewer availability, tenant leakage, exam integrity, licensing, compute cost, offline conflict, accessibility, content quality. P0 safety/security/incorrect critical results block affected release; debt requires explicit acceptance and expiry.

## Acceptance and evidence

Reproduce defect, regression test, independent verification and closure evidence; weekly risk review; reopen on recurrence.

- [ ] Detailed interface or workflow reviewed against parent and dependencies.
- [ ] Applicable security, tenancy, accessibility and performance requirements traced.
- [ ] Acceptance evidence and independent review recorded in EVL-014 before release.

## Delivery and limitations

This is a first specialist draft, not an executable implementation or approved contract. Resolve interface details, applicable standards editions, test fixtures and measurable limits in the linked work package before coding. Use shared engineering core, tenant isolation, accessible alternatives, versioned evidence and learning acceptance where applicable. Changes require ADR/impact review. No acceptance claimed.

## v0.9 coordinated amendment

Missing engineering reviewers and unimplemented reporting automation are active risks; see KNOWN_ISSUES.md.