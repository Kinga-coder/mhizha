# EVL-004 — Engineering data and component models

Revision 0.1 | Baseline v0.10 | 12 December 2026 | Draft for review

Owner/reviewer roles: Core engineer / physics and architecture reviewers; individuals unassigned. Parent EVL-001; tracker EVL-014. Related specifications: EVL-002, EVL-005, EVL-006, EVL-021.

## Scope and technical requirements

ComponentDefinition(id, version, ports, parameter schema, units, model variants, source, validation state); Instance(UUID, definition version, overrides); Net(id, domain, terminal memberships); Wire(id, endpoints, cable properties); Layout separate from topology. Ports carry domain, direction, phase and constraints. Electrical potential/current, rotational speed/torque, translational velocity/force, thermal temperature/heat flow and hydraulic pressure/flow are typed domains. SI internally; explicitly encode RMS/peak and phase/line conventions. Unknown is not zero. Immutable ProjectRevision references definitions; migrations create new revisions, never rewrite historical runs. Editor commands add/move/connect/delete with undo/redo; crossing is not junction unless explicit. Reject incompatible domains and dangling required ports at compilation; preserve incomplete drafts. JSON Schema and generated TS/Python types; schema version and canonical serialization/hash.

## Acceptance and evidence

Round-trip editor graph; verify junction/crossing, unit conversion, undo, duplicate IDs, invalid ports, migration and historical replay. Publish schema fixtures before solver implementation.

- [ ] Detailed interface or workflow reviewed against parent and dependencies.
- [ ] Applicable security, tenancy, accessibility and performance requirements traced.
- [ ] Acceptance evidence and independent review recorded in EVL-014 before release.

## Delivery and limitations

This is a first specialist draft, not an executable implementation or approved contract. Resolve interface details, applicable standards editions, test fixtures and measurable limits in the linked work package before coding. Use shared engineering core, tenant isolation, accessible alternatives, versioned evidence and learning acceptance where applicable. Changes require ADR/impact review. No acceptance claimed.