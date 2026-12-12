# EVL-005 — Mathematical solvers and numerical methods

Revision 0.1 | Baseline v0.10 | 12 December 2026 | Draft for review

Owner/reviewer roles: Numerical engineer / independent physics reviewer; individuals unassigned. Parent EVL-001; tracker EVL-014. Related specifications: EVL-004, EVL-011, EVL-027.

## Scope and technical requirements

Solver adapter declares supported domains, analyses, limits, version and tolerances; compile immutable graph to equations, solve, return typed results and diagnostics. DC MNA: Gv+Bi=j, Bᵀv=e; AC complex admittance at specified frequency; transient DAE with adaptive implicit integration and event handling; nonlinear Newton iteration with residual and iteration limit. Detect singular/floating networks; no invented convergence. FFT with sample rate/window/coherent gain and aliasing disclosure; load flow Newton-Raphson, IEC 60909 fault calculations, dq machine models, lumped thermal balance and discrete PLC scan as later adapters. Browser TS small DC/AC; Python reference and isolated server workers. No silent fallback. Store residual, tolerance, timestep, model/solver versions and warnings.

## Acceptance and evidence

Analytical resistor networks, RC/RL response, RLC resonance, conservation, convergence refinement, ngspice comparison and independent review. Proposed ideal DC relative error 0.01% with absolute floor; near-zero and ill-conditioned cases separately tested. Other tolerances model-specific, not universal.

- [ ] Detailed interface or workflow reviewed against parent and dependencies.
- [ ] Applicable security, tenancy, accessibility and performance requirements traced.
- [ ] Acceptance evidence and independent review recorded in EVL-014 before release.

## Delivery and limitations

This is a first specialist draft, not an executable implementation or approved contract. Resolve interface details, applicable standards editions, test fixtures and measurable limits in the linked work package before coding. Use shared engineering core, tenant isolation, accessible alternatives, versioned evidence and learning acceptance where applicable. Changes require ADR/impact review. No acceptance claimed.