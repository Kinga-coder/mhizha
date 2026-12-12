# EVL-007 — Engineering calculation notebook

Revision 0.1 | Baseline v0.10 | 12 December 2026 | Draft for review

Owner/reviewer roles: Math/core engineer / educator; individuals unassigned. Parent EVL-001; tracker EVL-014. Related specifications: EVL-004, EVL-005, EVL-023.

## Scope and technical requirements

Notebook cells: text, equation, symbolic, numeric, units, plot, simulation reference and conclusion. Standalone, contextual and linked modes. Cell dependencies form DAG; invalidate stale downstream results; explicit recompute. SymPy server sandbox for supported symbolic operations; KaTeX plus accessible MathML/text. Preserve assumptions, substitutions, significant figures, sources and unit dimensions. User working distinct from solver results. Exam policy controls available cells and aids. Export equations, data and provenance.

## Acceptance and evidence

Test dimensional mismatch, circular dependency, symbolic equivalence under assumptions, stale results, malicious expressions, offline limitations and accessible export.

- [ ] Detailed interface or workflow reviewed against parent and dependencies.
- [ ] Applicable security, tenancy, accessibility and performance requirements traced.
- [ ] Acceptance evidence and independent review recorded in EVL-014 before release.

## Delivery and limitations

This is a first specialist draft, not an executable implementation or approved contract. Resolve interface details, applicable standards editions, test fixtures and measurable limits in the linked work package before coding. Use shared engineering core, tenant isolation, accessible alternatives, versioned evidence and learning acceptance where applicable. Changes require ADR/impact review. No acceptance claimed.