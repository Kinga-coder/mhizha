# EVL-017 — Developer handbook

Revision 0.1 | Baseline v0.10 | 12 December 2026 | Draft for review

Owner/reviewer roles: Technical lead / independent maintainer; individuals unassigned. Parent EVL-001; tracker EVL-014. Related specifications: EVL-002, EVL-003, EVL-018.

## Scope and technical requirements

Monorepo with apps/web, apps/api, packages/core, registry, units, editor, design-system, engines, education, validation and docs; create modules when needed. TS strict, Python typed, Ruff/ESLint/Prettier, Vitest/Pytest/Playwright. README setup, env example without secrets, seed fixtures, one command checks, contribution and PR templates. Small focused functions/files; comments explain physical assumptions and why, not obvious syntax. No unrelated edits; ADR for interface changes.

## Acceptance and evidence

Fresh developer can clone, install, run tests and local app using documented steps; CI blocks failing checks; reviewer verifies maintainability and license inventory.

- [ ] Detailed interface or workflow reviewed against parent and dependencies.
- [ ] Applicable security, tenancy, accessibility and performance requirements traced.
- [ ] Acceptance evidence and independent review recorded in EVL-014 before release.

## Delivery and limitations

This is a first specialist draft, not an executable implementation or approved contract. Resolve interface details, applicable standards editions, test fixtures and measurable limits in the linked work package before coding. Use shared engineering core, tenant isolation, accessible alternatives, versioned evidence and learning acceptance where applicable. Changes require ADR/impact review. No acceptance claimed.

## v0.9 coordinated amendment

Read AGENTS.md and HANDOVER.md before work; update log and handover each session; clean checkout takeover test.