# v0.28 — Live development control

TASK-003 · CTRL-01 proposed single entry point is [REQUIREMENTS.json](REQUIREMENTS.json). The original register remains its referenced evidence store. [Decision rules](AUTHORITY.md) apply. Existing manual snapshots remain dated evidence. No automation grants acceptance.
CTRL-01: EVL-014 and FEATURE_REGISTER are existing master tracker sources; reconcile them before choosing a single machine-readable authority. NEXT_ACTIONS is active to-do; PROJECT_STATUS is current summary; ENGINEERING_EVIDENCE is verification register; HANDOVER is session handover. ROADMAP.md provides stage gates. Do not duplicate authoritative status.
CTRL-02: Each task has stable ID, requirement IDs, owner, priority, dependencies, status, acceptance criteria, PR/commit, evidence, blockers, next action and last update. States: planned, ready, in progress, blocked, implemented, verification pending, failed verification, accepted. Implementation is not acceptance.
CTRL-03: Every work session starts by reading key, status, next actions, roadmap and handover; ends by updating affected tracker, evidence, defects, next actions and handover in same reviewed change. Record unsuccessful attempts and unresolved issues.
CTRL-04: Stage progression requires explicit evidence against each mandatory gate, independent review where required, and recorded approval. Failed gates block dependent work; parallel independent work may proceed with documented rationale. Reopen affected acceptance after changes.
CTRL-05: Report progress by accepted criteria and stage gates, separately from authored/implemented counts. Unknown or unverified remains unknown. Include last checked commit, date, test commands/results, limitations and next three priorities.
CTRL-06: CI should validate task IDs, links, status transitions and evidence references. Regular monitoring should report stale tasks, failed checks and blockers; do not claim monitoring or CI exists until configured. GitHub issues/PRs link to canonical IDs. No secrets.
Current state: documentation only; source parity, formal mapping, audits, privacy, CI and independent review pending. No software acceptance.

## v0.29 — Risk oversight (cadence updated 2026-12-14)
See [RISK_REGISTER.md](RISK_REGISTER.md) for R01–R14, controls and weekly independent review protocol. Escalate critical issues immediately. Execution unverified. Residual risks unverified; assign owners and map mitigations into tracker. No release approval or implementation claimed.


## v0.30 — External resource workstream
Apply [LICENSING_POLICY.md](LICENSING_POLICY.md), [RESOURCE_EVALUATION.md](RESOURCE_EVALUATION.md) EXT-G01–06 and [EXTERNAL_RESOURCES_REGISTER.md](EXTERNAL_RESOURCES_REGISTER.md). Maintain [DEPENDENCY_REGISTER.md](DEPENDENCY_REGISTER.md) and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). First evaluate DC assets/benchmark and PV models; no adoption before rights, engineering and architecture gates. Weekly independent review includes external dependency risks. Existing roadmap unchanged; no imported code or approved dependencies.
