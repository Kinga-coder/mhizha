# EVL-022 — Identity and access management

Revision 0.1 | Baseline v0.10 | 12 December 2026 | Draft for review

Owner/reviewer roles: IAM engineer / security reviewer; individuals unassigned. Parent EVL-001; tracker EVL-014. Related specifications: EVL-021, EVL-015.

## Scope and technical requirements

Identity, Membership(user,tenant,role,status), ResourceGrant and audit event. Roles learner, engineer, researcher, lecturer, assessor, content author, reviewer, org admin, platform admin, auditor. RBAC plus resource and context checks; default deny. Session expiry/revocation, MFA for privileged roles, verified email; OIDC/SAML later. Exam policy and commercial entitlement separate from role. Tenant switch clears scoped state.

## Acceptance and evidence

Permission matrix tests for each role/action/resource, revoked membership, session expiry, privilege escalation, tenant switch and audited support access.

- [ ] Detailed interface or workflow reviewed against parent and dependencies.
- [ ] Applicable security, tenancy, accessibility and performance requirements traced.
- [ ] Acceptance evidence and independent review recorded in EVL-014 before release.

## Delivery and limitations

This is a first specialist draft, not an executable implementation or approved contract. Resolve interface details, applicable standards editions, test fixtures and measurable limits in the linked work package before coding. Use shared engineering core, tenant isolation, accessible alternatives, versioned evidence and learning acceptance where applicable. Changes require ADR/impact review. No acceptance claimed.