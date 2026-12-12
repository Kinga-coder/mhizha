# EVL-033 — Scientific research and computational engineering

Revision 0.1 | Baseline v0.10 | 12 December 2026 | Draft for review

Owner/reviewer roles: Research lead / independent numerical, academic and security reviewers; individuals unassigned. Parent EVL-001; tracker EVL-014. Related specifications: EVL-004, EVL-005, EVL-007, EVL-011, EVL-025, EVL-027, EVL-028, EVL-029, EVL-030.

## Scope and technical requirements

Research project records question, hypothesis, governing equations, assumptions, boundary/initial conditions, data provenance, methods and uncertainty. Custom model API supports residual/Jacobian or explicit derivative, typed parameters and outputs; isolated Python execution with pinned environment, seed, resource limits and no default network. Workflows: data import with units and missing-value policy, calibration with train/validation split, parameter sweeps, sensitivity, Monte Carlo, optimisation, convergence and uncertainty propagation. Store immutable run manifest (graph/model/code/data hashes, solver version, tolerances, seed, environment, hardware where relevant), raw outputs and diagnostics. Export CSV/JSON, code, equations, SVG/PDF figures and reproducibility bundle; citations user-verified. Support original investigations without predefined solutions. CFD/FEA later: mesh, boundary conditions, discretisation, mesh/time refinement, benchmark and coupled conservation; not launch claims. Research $40/month hypothesis only after capability gate; compute quotas/overage opt-in, no unlimited promise. Fundamental knowledge remains free-access-first.

## Acceptance and evidence

Benchmark custom ODE/DAE against analytical/reference results; convergence and conservation tests; seeded replay with tolerance; synthetic calibration recovery and held-out validation; uncertainty coverage checks; sandbox and quota tests; independent researcher completes original study and reproduces export. No Research paid launch until these gates and cost review pass.

- [ ] Detailed interface or workflow reviewed against parent and dependencies.
- [ ] Applicable security, tenancy, accessibility and performance requirements traced.
- [ ] Acceptance evidence and independent review recorded in EVL-014 before release.

## Delivery and limitations

This is a first specialist draft, not an executable implementation or approved contract. Resolve interface details, applicable standards editions, test fixtures and measurable limits in the linked work package before coding. Use shared engineering core, tenant isolation, accessible alternatives, versioned evidence and learning acceptance where applicable. Changes require ADR/impact review. No acceptance claimed.

## v0.9 coordinated amendment

Research model verification and professional approval follow EVL-034; custom models not automatically validated.