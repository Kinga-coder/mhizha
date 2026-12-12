# EVL-011 — Engineering testing and validation

Revision 0.1 | Baseline v0.10 | 12 December 2026 | Draft for review

Owner/reviewer roles: Assurance lead / independent specialists; individuals unassigned. Parent EVL-001; tracker EVL-014. Related specifications: EVL-004, EVL-005, EVL-006.

## Scope and technical requirements

Verification ladder: analytical solution, numerical convergence, conservation, independent reference solver, manufacturer data, measured experiment and independent review. Passport records test IDs, inputs, expected/actual, tolerances, uncertainty, version, reviewer and limits. Distinguish experimental/reviewed/validated. CI unit, integration, property, regression, E2E, security, accessibility and learning checks. Relative error uses absolute floor; benchmark tolerances justified per model. No claim of standards compliance without applicable edition and evidence.

## Acceptance and evidence

Golden fixtures reviewed independently; failing old-code regression for defects; replay exact SHA and run manifest; release blocked by unresolved critical safety or accuracy failures.

- [ ] Detailed interface or workflow reviewed against parent and dependencies.
- [ ] Applicable security, tenancy, accessibility and performance requirements traced.
- [ ] Acceptance evidence and independent review recorded in EVL-014 before release.

## Delivery and limitations

This is a first specialist draft, not an executable implementation or approved contract. Resolve interface details, applicable standards editions, test fixtures and measurable limits in the linked work package before coding. Use shared engineering core, tenant isolation, accessible alternatives, versioned evidence and learning acceptance where applicable. Changes require ADR/impact review. No acceptance claimed.

## v0.9 coordinated amendment

EVL-034 supplements verification with founder-led workflow and targeted external review; no independent approval by AI.


## v0.10 curriculum and standards integration
The 191 module IDs are retained. See CURRICULUM_REGISTER.csv, curriculum/ and STANDARDS_REGISTER.md. Each module has a topic-specific starter explanation and investigation, not a complete reviewed lesson. Standards application is a distinct acceptance gate: edition, jurisdiction, scope, authorised source, evidence and conclusion must be recorded. No unsupported compliance claim. Track authored, expanded, source reviewed, engineering verified, implemented, learner tested and accepted separately.