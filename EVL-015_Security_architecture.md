# EVL-015 — Security architecture

Revision 0.1 | Baseline v0.10 | 12 December 2026 | Draft for review

Owner/reviewer roles: Security lead / independent security reviewer; individuals unassigned. Parent EVL-001; tracker EVL-014. Related specifications: EVL-021, EVL-022, EVL-025, EVL-027.

## Scope and technical requirements

Threat model assets: identities, private projects, exam answers, billing, research code, files and jobs. Trust boundaries browser/API/DB/object store/worker/AI. TLS, secrets manager, secure cookies, CSRF protection where applicable, input validation, rate limits, least privilege, dependency scanning, audit and incident response. Signed scoped file URLs; scan uploads; sandbox untrusted code with no default network or secrets. Separate platform admin from tenant admin.

## Acceptance and evidence

Negative cross-tenant tests for all resources, privilege escalation, IDOR, injection, upload abuse, job escape, exam leakage and recovery drill; critical findings block release.

- [ ] Detailed interface or workflow reviewed against parent and dependencies.
- [ ] Applicable security, tenancy, accessibility and performance requirements traced.
- [ ] Acceptance evidence and independent review recorded in EVL-014 before release.

## Delivery and limitations

This is a first specialist draft, not an executable implementation or approved contract. Resolve interface details, applicable standards editions, test fixtures and measurable limits in the linked work package before coding. Use shared engineering core, tenant isolation, accessible alternatives, versioned evidence and learning acceptance where applicable. Changes require ADR/impact review. No acceptance claimed.