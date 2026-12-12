# EVL-028 — Extensibility and plugin architecture

Revision 0.1 | Baseline v0.10 | 12 December 2026 | Draft for review

Owner/reviewer roles: Architecture lead / security and numerical reviewers; individuals unassigned. Parent EVL-001; tracker EVL-014. Related specifications: EVL-004, EVL-005, EVL-015.

## Scope and technical requirements

Versioned plugin manifest declares ID, API compatibility, domains, capabilities, parameter/result schemas, dependencies, license, resource limits and validation passport. Registry admits reviewed adapters; untrusted code isolated, no default network/files/secrets. Capability negotiation rejects unsupported analyses. Shared simulation clock and explicit coupling/event contracts; no hidden unit conversion. FMI/Modelica candidates subject to licensing and validation.

## Acceptance and evidence

Contract tests for incompatible versions, malformed results, timeouts, unit mismatch, sandbox escape and plugin removal; replay pinned versions.

- [ ] Detailed interface or workflow reviewed against parent and dependencies.
- [ ] Applicable security, tenancy, accessibility and performance requirements traced.
- [ ] Acceptance evidence and independent review recorded in EVL-014 before release.

## Delivery and limitations

This is a first specialist draft, not an executable implementation or approved contract. Resolve interface details, applicable standards editions, test fixtures and measurable limits in the linked work package before coding. Use shared engineering core, tenant isolation, accessible alternatives, versioned evidence and learning acceptance where applicable. Changes require ADR/impact review. No acceptance claimed.