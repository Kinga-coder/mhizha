# EVL-002 — Master System Architecture

Version 0.5 \| 12 December 2026 \| Draft for technical review \| Parent:
EVL-001 v0.8; tracker EVL-014 v0.8

Owner: technical lead (unassigned). Approvers: founder, architecture
reviewer, security reviewer, physics reviewer. This is a proposed
logical and interface design, not executable schemas or approved
implementation. Normative parent requirements remain in force. MUST
denotes a proposed mandatory rule; changes require an ADR.

## 1. Architecture objectives and boundaries

Support learning, experimentation, engineering, assessment and research
through one canonical engineering model. Start with electrical DC and
AC; later add machines, PLCs, power quality, power systems, protection,
thermal and multidisciplinary models. No separate physics for learning
or examinations. No live plant control. Start with a modular monolith,
browser workers and isolated server compute; do not create microservices
merely to match modules.

``` mermaid
flowchart TD
  UI[React workspace] --> APP[Application services]
  UI --> LOCAL[Local store and browser worker]
  APP --> AUTH[Identity and policy]
  APP --> DB[(PostgreSQL)]
  APP --> QUEUE[Job queue]
  QUEUE --> WORK[Isolated simulation worker]
  LOCAL --> COMP[Canonical compiler]
  WORK --> COMP
  COMP --> ADAPTER[Solver adapter]
  ADAPTER --> RESULT[Versioned results]
  RESULT --> UI
  WORK --> OBJ[(Private artifact storage)]
  APP --> OBJ
```

The diagram is logical: browser and server compiler implementations must
conform to the same contract and fixtures, not share an in-process
runtime across languages. Server is authoritative for institutional
submissions and grades.

## 2. Technology baseline and decision gates

| Area              | Candidate                                                                                   | Decision evidence                             |
|-------------------|---------------------------------------------------------------------------------------------|-----------------------------------------------|
| Web               | React, TypeScript, Vite, SVG initially; Canvas if profiling warrants                        | Keyboard editor and 50-component benchmark    |
| State             | Zustand candidate; command-based document edits                                             | Undo/redo and immutable snapshot spike        |
| Browser compute   | TypeScript Web Worker                                                                       | DC/AC reference parity and cancellation       |
| API               | Python, FastAPI, Pydantic, OpenAPI                                                          | Generated TS client and schema compatibility  |
| Scientific        | NumPy, SciPy, SymPy, Pint                                                                   | Numerical fixtures and units interoperability |
| Data              | PostgreSQL, Alembic, SQL; object storage                                                    | RLS and restore spike                         |
| Offline           | IndexedDB, service worker                                                                   | Tenant cache and conflict tests               |
| Reference solvers | ngspice; later pandapower, OpenDSS, Modelica/FMI                                            | Licence, distribution, numerical suitability  |
| PLC               | LD/FBD/ST/SFC shared IR; legacy IL later                                                    | Deterministic scan and timing tests           |
| Toolchain         | Ruff, mypy or Pyright, ESLint, Prettier, Pytest, Vitest, Playwright, GitHub Actions, Docker | Reproducible CI                               |

Rust/WASM, Three.js/glTF, GLSL/WGSL and C/C++ integration only after
justified need. Pin supported versions in lockfiles after spikes; no
versions selected here. No dependency approved by inclusion in this
table.

## 3. Module map and dependency rules

| Module                    | Owns                                           | Must not own                |
|---------------------------|------------------------------------------------|-----------------------------|
| contracts/units           | Versioned schemas, dimensions, errors          | UI or database              |
| engineering-core/registry | Model definitions, graph, ports, compatibility | User accounts, layout       |
| editor                    | Commands, selection, geometry, rendering       | Authoritative physics       |
| simulation-runtime        | Compilation, run lifecycle, adapters           | Grading, UI                 |
| engines/electrical etc.   | Numerical kernels and domain models            | Tenant auth or persistence  |
| notebook/instruments      | Expressions, probes, display and bindings      | Duplicate physics constants |
| projects                  | Ownership, revisions, sharing                  | Solver implementation       |
| identity/policy           | Memberships, grants, access decisions          | Billing decisions           |
| education                 | Objectives, lessons, experiments               | Hidden exam answers         |
| assessment                | Attempts, rubrics, grading and moderation      | Independent physics engine  |
| infrastructure            | DB, queue, storage, telemetry adapters         | Domain rules                |

Dependencies point inward: UI/API → application → domain/contracts;
infrastructure implements ports defined by application/domain. Engines
depend on contracts and numerical libraries only. Cross-module writes
through service interfaces; no direct foreign-module table mutation. CI
import-boundary checks and circular-dependency checks. Use apps/web,
apps/api, packages/{contracts,units,engineering-core,editor,…},
engines/, education/, equipment/, validation/, docs/, infrastructure/;
create only when needed. Python and TS build boundaries explicit; shared
JSON Schema fixtures generated into types, never manually drift.

## 4. Canonical engineering contracts

| Record            | Required fields and invariants                                                                                                                                         |
|-------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| ModelDefinition   | stable type ID, immutable version, domain, typed ports, parameter specs, model adapter reference, analysis capabilities, source/licence, fidelity, validation passport |
| ComponentInstance | UUID, model type/version, parameter overrides, initial state; layout separate                                                                                          |
| Port              | stable definition key, domain, role, phase, sign convention, compatibility constraints                                                                                 |
| Net               | UUID, member terminal references; no implicit crossing connection                                                                                                      |
| Wire              | UUID, endpoints, conductor properties; distinguish ideal net from impedance-bearing branch                                                                             |
| ProjectRevision   | tenant/project ID, revision ID, parent, graph schema version, graph, layout, hash, author                                                                              |
| AnalysisRequest   | revision, mode, settings, probes, seed, tolerances, model versions                                                                                                     |
| RunManifest       | immutable request hash, engine/build, environment, model versions, result checksum, warnings, convergence and provenance                                               |
| Result            | quantity ID, SI unit, axis/time base, value or series, quality flags, uncertainty                                                                                      |

Unknown is explicit null with reason, not zero. Non-finite numbers
rejected at JSON boundary; undefined results carry status. Electrical
current positive into component; voltage referenced to declared node; AC
phasor convention proposed RMS and exp(+jωt), explicit reference phase.
Other domains define effort/flow pairs (torque/speed, force/velocity,
pressure/flow, temperature/heat flow, MMF/flux) and signal semantics
separately. Do not treat digital signals as conserved power ports.
Distinguish RMS/peak, line/phase, absolute/gauge and per-unit bases.
Unit conversion at boundaries; SI internal. Graph, model, layout and
solver versions independent.

Illustrative DC fixture (not production JSON Schema):

``` json
{"schemaVersion":1,"components":[{"id":"V1","model":"dc.source@1","parameters":{"voltage_V":12}},{"id":"R1","model":"resistor@1","parameters":{"resistance_ohm":100}}],"nets":[{"id":"n1","ports":["V1.p","R1.p"]},{"id":"n0","ports":["V1.n","R1.n"]}],"referenceNet":"n0"}
```

Expected ideal current 0.12 A, resistor dissipation 1.44 W. Model names
and IDs illustrative. Production IDs, schemas, hash canonicalisation and
migrations require EVL-004 review. Explicit component registration
includes ports, units, supported modes, operating envelope, equations,
fixtures, UI assets and approval. No arbitrary executable code in
registry.

## 5. Persistence and tenancy

Global users; tenants personal or institutional; memberships (user,
tenant, status); scoped role assignments and resource grants.
Institution faculty/department/course/cohort/enrolment are resources
within tenant. Private tables carry non-null tenant_id; composite unique
keys and foreign keys (tenant_id,id) prevent cross-tenant joins. Public
registry separate namespace, explicit publication. Suggested tables:
tenants, memberships, roles, grants, projects, revisions, runs,
artifacts, audit_events, objectives, question_versions,
assessment_versions, assignments, attempts, submissions,
evaluation_runs, grade_revisions, credentials. Normalise ownership and
queryable metadata; versioned graph JSON for snapshots. Exact DDL
deferred to EVL-004/021.

Request: verify session → resolve active membership → check permission
and object scope → transaction-local tenant context → RLS → audit where
needed. Runtime DB role neither owner nor BYPASSRLS; force RLS where
applicable; migrations use separate role. Pool reuse tests; absent
context deny. Workers reauthorise at execution and delivery;
tenant-aware queue and artifact keys; signed URLs short-lived and
scoped; revocation prevents new URLs but existing URL expiry is a
residual risk. Tenant switch cancels stale requests and clears scoped
client state. Cross-tenant share explicit named grant or authorised copy
with provenance. Support access time-limited, approved, audited.
Entitlements never substitute for permissions.

| Actor              | Default scope                                                                   |
|--------------------|---------------------------------------------------------------------------------|
| Learner            | Own project/attempt, assigned resources, released grades                        |
| Lecturer           | Assigned courses/cohorts, authorised banks and grading                          |
| Moderator          | Assigned assessment review and grade moderation                                 |
| Organisation admin | Memberships and authorised administration, not automatic access to private work |
| Reviewer           | Assigned model evidence only                                                    |
| Platform operator  | Operational metadata; exceptional support access separately approved            |

Policy tests cover guessed IDs, bulk/list/export, stale membership,
cache, signed URLs, AI retrieval, jobs, websocket, cross-cohort grades
and missing context. No real tenant data until TEN-001/IAM-001 accepted.

## 6. API contract draft

All routes under /api/v1; authenticated tenant context verified
server-side; JSON Schema/OpenAPI generated client. List pagination and
bounded payloads. Examples are interface proposals.

| Method/path                   | Contract                                                     |
|-------------------------------|--------------------------------------------------------------|
| GET /models                   | Published or authorised model versions, capabilities         |
| POST /projects                | Create owned project                                         |
| GET /projects/{id}            | Authorised metadata and head revision                        |
| POST /projects/{id}/revisions | Base revision + graph/layout; If-Match; 409 conflict         |
| POST /runs                    | Immutable revision + analysis settings; idempotency key; 202 |
| GET /runs/{id}                | State, progress, diagnostics                                 |
| POST /runs/{id}/cancel        | Authorised cancellation request                              |
| GET /runs/{id}/results        | Scoped manifest and result reference                         |
| POST /attempts                | Authorised assignment or practice start                      |
| POST /attempts/{id}/submit    | Idempotent immutable submission                              |
| GET /attempts/{id}/feedback   | Policy-filtered released feedback                            |

Errors: code, safe message, correlationId, retryable, field/object
references where authorised. 401 unauthenticated; 403 forbidden or
consistent 404 concealment; 409 revision conflict; 422 invalid input;
429 quota; 503 unavailable. Never leak another tenant’s existence via
diagnostics. Idempotency scoped to tenant, actor, operation and request
hash; mismatched reuse rejected. Contract tests for success and negative
paths. Version breaking changes via ADR, migration and deprecation
window.

## 7. Simulation orchestration and numerical assurance

Compile graph → validate domains/units/reference/connectivity → select
supported adapter → assemble system → solve → check residuals/limits →
persist manifest → expose results. Adapter interface:
describeCapabilities(), validate(snapshot,settings),
run(snapshot,settings,cancellation), result schema. Logical signatures
only. Modes DC MNA, AC complex nodal, transient DAE, nonlinear Newton
iteration, FFT/PQ, power flow, fault, protection, machine dynamics, PLC
discrete events and thermal later. Unsupported mode rejects explicitly.
Singular/floating/conflicting sources return diagnostic, not invented
output. No silent topology repair.

Job states queued → running → succeeded/failed/cancelled; cancellation
request distinct from terminal state. Worker lease/heartbeat, bounded
retries for transient infrastructure failures only; deterministic run
IDs and atomic result publication. CPU/memory/time/output limits; fair
tenant queue and backpressure; no secrets or default network for
untrusted models. Browser worker supports cancel/terminate, no
main-thread solve. Formal exams re-evaluate server-side. Browser/server
parity fixtures, not bitwise equivalence across hardware; tolerance and
provenance explicit. Co-simulation later uses shared clock, event
ordering, step negotiation and explicit coupling errors; no promise of
universal solver.

Validation: analytical fixtures, dimensional checks, KCL/KVL residuals,
convergence/refinement, independent reference, measured data where
relevant. Parent candidate tolerances retained; near-zero absolute
bounds required. Model statuses
experimental/reviewed/validated/deprecated; scope of validation visible.
Old runs immutable; migrate copies, preserve original snapshots,
disclose unavailable historical runtime. New model versions never
silently change saved projects.

## 8. Assessment architecture

Authoring → review → immutable publish → assignment → attempt →
submission → evaluation → grade revision → moderation → release →
appeal. Separate practice policy and formal policy.
Question/rubric/assessment versions and scenario seed pinned with model
and solver versions. Server clock, accommodations and explicit
interruption recovery; hidden answers and test vectors never in learner
bundles, caches or tutor context. Authoring and moderation permissions
separate. Evaluation reuses canonical compiler/solver and tests
functional behaviour, not diagram appearance. Equivalent solutions
accepted; partial credit and mandatory safety gates; unsupported solver
outcome routes to review. AI suggestions non-authoritative. Grades
append-only revisions with reason and actor. Credentials minimal
verification/revocation; LMS LTI/QTI later. Formal offline exam
deferred. Institution controls academic credit.

## 9. Offline, accessibility and operations

IndexedDB scoped by identity/tenant; personal eligible drafts only by
default; sync queue idempotent with base revision, conflicts preserve
both copies. Remote revocation cannot erase offline device instantly;
expiry and reconnect checks. No hidden exam keys cached. Accessibility
semantic component/net tree and keyboard wiring use same commands as
canvas; MathML/tested equivalent, table alternatives for plots, live
diagnostics. Locale strings externalised; versioned regional profiles
never silently alter projects.

Candidate budgets from parent: 50 components edit p95 \<200 ms, DC solve
p95 \<1 s, cached workspace \<3 s, local autosave within 5 s, reference
4-core/8 GB laptop; 99.5% availability, RPO 24 h/RTO 8 h. Measure before
approval; formal exams need separate service objectives. Structured
redacted logs, traces and metrics; no private circuit contents in
telemetry. Dev/test/staging/prod separation, secrets manager, immutable
builds, expand-contract migrations, restore drill, feature flags and
rollback. No production deployment without approval.

## 10. ADR backlog and Phase 0 evidence

| ADR | Proposed decision                   | Evidence required                              |
|-----|-------------------------------------|------------------------------------------------|
| 001 | Modular monolith + isolated workers | Boundary review                                |
| 002 | TS browser / Python server          | Parity and performance spike                   |
| 003 | Versioned graph and model registry  | Schema and migration review                    |
| 004 | PostgreSQL RLS + app policy         | Two-tenant negative tests                      |
| 005 | Auth provider                       | Security, cost, federation review              |
| 006 | SVG-first editor                    | Keyboard and performance prototype             |
| 007 | Solver integration                  | Licence and reference benchmarks               |
| 008 | Queue/object storage/hosting        | Isolation, residency, cost and recovery        |
| 009 | Offline eligibility                 | Threat model and conflict tests                |
| 010 | Assessment authority                | Answer isolation and equivalent-solution tests |

Traceability: P0-002.01–04, P0-005, P0-006, P0-007, CORE-001, TEN-001,
IAM-001, OFF-001, EXT-001, ASM-001–004. All pending. First vertical
slice: draw 12 V/100 Ω circuit, validate, solve, measure, calculate,
save/reopen, compare independent reference; then two-tenant and
accessible workflow tests before pilot. Reviewers and exact schemas,
provider, licences, hosting and measured budgets remain open. No
production code authorised by this draft alone.

## 11. Cross-document architecture acceptance

Architecture review must map module/API/data contracts to EVL-014 criteria. Design tenancy, identity, accessibility and assessment before production code; enforce tenant policies before real user data. Provide explicit authoring, practice, formal exam, moderation and credential boundaries; use the same solver for assessment and engineering, with hidden tests only on authorised workers. Pin model/solver/rubric versions and retain submission evidence. Include keyboard-accessible graph operations and semantic netlist views in editor contracts, not separate models. Prototype the first vertical slice with accessible drawing, notebook, instruments, save/reopen and practice evaluation. Review offline conflict/revocation, quotas, migrations, rollback, observability and internationalisation. Record open decisions in EVL-018 when created; until then retain the ADR backlog here.

## Controlled baseline and synchronisation

Baseline Mhizha v0.6 (12 December 2026), proposed for approval. The six current specifications and DOCUMENT_REGISTER.md form one release set. Earlier v0.1–v0.4 product drafts and earlier specialist drafts are historical inputs, not active instructions. EVL-001 owns product scope; EVL-002 owns architecture; EVL-003 owns governance; EVL-012 owns experience requirements; EVL-014 owns implementation status. Detailed future specifications refine these contracts without silently overriding them. Conflicts block affected work until resolved by an approved change/ADR. No draft implies implementation or independent acceptance.

Shared invariants: five pillars Learn, Experiment, Engineer, Assess, Research; one canonical versioned engineering graph and units contract; personal and institutional tenant isolation from first persisted user data; accessible core workflows (WCAG 2.2 AA target); low-bandwidth and offline practice with confidential data restricted; internationalisation; independent model validation; practical and self-assessment using common solvers; formal exam answers and grading server-authoritative; equivalent solutions and partial credit; founder learning every fortnight; modular, documented code and evidence-based acceptance. Free pilot and future funding/commercial structure remain separate decisions. All technology choices and numerical targets remain proposed until reviewed.

## Learning experience control (baseline v0.6)
EVL-032 is authoritative for instructional design and learner acceptance; EVL-008 owns curriculum scope, EVL-010/031 formal assessment, EVL-012 interface patterns, EVL-002 technical contracts and EVL-014 delivery evidence. Learning completion, demonstrated competency and developer acceptance are distinct. Every learner-facing module has its own evidence-based learning gate; technical completion alone cannot release a learning module. LXP-001–005 track platform capabilities; per-module records track individual lessons and experiments. No compulsory streaks or prerequisite locks for exploration; formal credential prerequisites remain enforceable.

Define versioned LearningObjective, Activity, LearningPath, Attempt, CompletionEvent, CompetencyEvidence and ReviewSchedule contracts. IDs link content, model and rubric revisions. Completion events are idempotent and tenant-scoped; offline events reconcile by stable event ID and server authorization. Formal grades remain server-authoritative; personal completion is not a grade. Recommendations consume permitted evidence, are explainable and optional. Content cannot execute arbitrary code; use approved experiment templates and solver adapters. Analytics exclude confidential answers and apply role checks, retention and aggregation safeguards.


## v0.8 — Explainer and commercial contracts
An explainer manifest references content revision, objective, model/solver version, initial parameters, allowed ranges and units, probes, expected invariants, accessible description, fidelity and validation record. Render through shared simulation runtime (worker for expensive runs); debounce controls, cancel stale runs, show loading/error/unsupported states, lazy load assets and offer equivalent text/table. No authoritative formulas in presentation components. Open in Laboratory creates a new project snapshot with identical model versions and parameters; never modifies source content. Exam policy gates explainer availability server-side. Public offline manifests may be cached; private content follows tenant and revocation rules.
Commercial services: versioned plan catalog, grants, seat allocations, usage ledger, billing account, subscription and provider event records. Authorisation = resource permission AND applicable entitlement AND quota; free pilot is a grant, not a bypass. Server evaluates policy; idempotent signed webhooks, reconciliation, audit, tenant-scoped invoices, no raw card storage. Keep payment adapters separate from engineering core. See EVL-029.


## v0.8 coordinated baseline

All 33 controlled documents are drafted; approval and implementation remain separate. EVL-033 defines original research workflows, reproducibility, custom models, uncertainty and isolated computation. Fundamental knowledge is not a research paywall. Research pricing is conditional on demonstrated capabilities and measured compute costs. See DOCUMENT_REGISTER.md and START_PLAN.md.

## v0.9 coordinated amendment

Add versioned curriculum records and acceptance evidence; reporting jobs consume GitHub events with stale markers. No new physics engine for explainers.

## v0.18 — controlling practical engineering amendment

PRA-02–04 govern physical equipment, typed terminals, canonical connectivity, schematic synchronisation and virtual instruments. Physical representation must not create a second physics model.


## v0.19 — engineering literacy and mobile access
Apply LIT and MOB contracts for versioned symbol/equipment/instrument models and mobile/offline interaction.


## v0.23 — Universal real-world fidelity
Apply RWF-01–08 in REAL_WORLD_FIDELITY.md to every module and lesson. Require recognisable equipment and authentic engineering context, linked representations, realistic actions and evidence of transfer; abstractions require justification. Mobile and independent review gates apply. Audit and tracker mapping pending; no implementation claimed.
