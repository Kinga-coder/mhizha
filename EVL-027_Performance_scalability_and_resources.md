# EVL-027 — Performance, scalability and resources

Revision 0.1 | Baseline v0.10 | 12 December 2026 | Draft for review

Owner/reviewer roles: Platform lead / numerical and security reviewers; individuals unassigned. Parent EVL-001; tracker EVL-014. Related specifications: EVL-005, EVL-015, EVL-029.

## Scope and technical requirements

Proposed pilot budgets: first usable learning screen within 3s on defined test device/network; small DC solve under 200ms p95 after load; measure before approval. Lazy load assets, 2D default, cancel/debounce runs. Queue jobs with tenant/user quotas, CPU/memory/time limits, priority and fair scheduling; reserve/reconcile usage atomically. Large outputs streamed/paginated; monitor p95 latency, queue age, failures and cost.

## Acceptance and evidence

Benchmark documented low-spec device/network and representative graphs; stress queue, cancellation, noisy neighbour, quota race and memory limits; publish measured results.

- [ ] Detailed interface or workflow reviewed against parent and dependencies.
- [ ] Applicable security, tenancy, accessibility and performance requirements traced.
- [ ] Acceptance evidence and independent review recorded in EVL-014 before release.

## Delivery and limitations

This is a first specialist draft, not an executable implementation or approved contract. Resolve interface details, applicable standards editions, test fixtures and measurable limits in the linked work package before coding. Use shared engineering core, tenant isolation, accessible alternatives, versioned evidence and learning acceptance where applicable. Changes require ADR/impact review. No acceptance claimed.