# EVL-006 — Equipment modelling and libraries

Revision 0.1 | Baseline v0.10 | 12 December 2026 | Draft for review

Owner/reviewer roles: Electrical specialist / electrician and physics reviewer; individuals unassigned. Parent EVL-001; tracker EVL-014. Related specifications: EVL-004, EVL-005, EVL-011.

## Scope and technical requirements

Model passport: manufacturer or generic identity, ratings, terminals, symbol, physical illustration, equations, assumptions, source/license, fidelity, valid range, failure modes, validation evidence. F1 ideal, F2 nonideal equivalent, F3 dynamic, F4 coupled, F5 calibrated. Start sources, resistors, capacitors, inductors, switches, meters and protective devices only at supported fidelity. Separate visual appearance from physics. Nameplate values distinguish nominal and measured; no fabricated manufacturer data. Registry versions immutable; deprecate rather than delete.

## Acceptance and evidence

Check terminal mapping, rating boundaries, reference cases, photo permissions and realistic recognition with electrician. Unsupported thermal or protection behaviour explicitly labelled.

- [ ] Detailed interface or workflow reviewed against parent and dependencies.
- [ ] Applicable security, tenancy, accessibility and performance requirements traced.
- [ ] Acceptance evidence and independent review recorded in EVL-014 before release.

## Delivery and limitations

This is a first specialist draft, not an executable implementation or approved contract. Resolve interface details, applicable standards editions, test fixtures and measurable limits in the linked work package before coding. Use shared engineering core, tenant isolation, accessible alternatives, versioned evidence and learning acceptance where applicable. Changes require ADR/impact review. No acceptance claimed.

## v0.23 — Universal real-world fidelity
Apply RWF-01–08 in REAL_WORLD_FIDELITY.md to every module and lesson. Require recognisable equipment and authentic engineering context, linked representations, realistic actions and evidence of transfer; abstractions require justification. Mobile and independent review gates apply. Audit and tracker mapping pending; no implementation claimed.
