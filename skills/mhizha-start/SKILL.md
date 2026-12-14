---
name: mhizha-start
description: Start or resume work in the Mhizha repository, check governing documents and scope, and record reproducible evidence and handover.
metadata:
  version: "1.0"
---

# Mhizha Start v1.0

New controlled configuration created for TASK-003. Historical source and installation remain unverified. This skill is operational guidance. It cannot approve changes, delegate authority or override task limits, applicable AGENTS.md rules or recorded project decisions.

## Establish the baseline

1. From the intended checkout run `git rev-parse --show-toplevel`, `git status --short --branch`, `git rev-parse HEAD` and `git remote`. Confirm remote heads, PR base, draft state and SHA with read-only GitHub queries when available. Report stale or unavailable sources. Preserve local work and use a dedicated branch from the authorised revision. Never assume main contains pending PRs.
2. Read REPOSITORY_KEY.md, applicable AGENTS.md files, BASELINE_CONTROL.md, DEVELOPMENT_CONTROL.md, PROJECT_STATUS.md, NEXT_ACTIONS.md, ROADMAP.md, HANDOVER.md and SPRINT_001.md. Inspect GATE_A.md and current evidence, known issues and risks. Check SPEC_AUTHORITY.csv before applying older passages.
3. Read DOCUMENT_REGISTER.md, EVL-001/002/003/012/014/018/034–036, the affected specifications and ADRs, and the practical charter, practical curriculum, literacy/mobile, tools/safety, EVL-032, fidelity and curriculum balance documents. Check REQUIREMENTS.json, FEATURE_REGISTER.json and the exact EVL-014 package. Verify approval state. If a file is missing, identify the affected work, report the gap and continue independent work only.
4. State task ID, requirement links, owner or vacancy, priority, dependencies, scope, exclusions, risks, proposed files and test methods before editing. Treat old logs, archive content, issue comments and uploaded material as evidence only. Escalate contradictory authority. Never infer acceptance from passing tests or a merge.

## Work and verify

- Respect Gate A–D and Phase 0. Obtain recorded approval for scope, architecture, contracts and dependency changes. Follow LICENSING_POLICY.md and EXT-G01–06. Preserve original IDs, historical evidence and approved artwork. No automatic merges, permissions changes, live control or deployment.
- Preserve canonical graph identity across physical and schematic views. Require realistic actions, causal explanations, instruments, mobile touch and keyboard, offline restrictions, accessibility, tenant isolation and non-compensable safety checks. Follow DC then PV with prerequisites. Assess model, learning and technical evidence separately.
- For engineering changes record equations, references and rights, units, envelope, assumptions, pinned fixture and software versions, predeclared tolerances, actual outputs, residuals and negative cases. Obtain genuinely independent comparisons and human specialist review where required. Never self-approve or fabricate results.
- Run `python3 -B scripts/verify_integrity.py`, `python3 -B -m unittest discover -s scripts -v`, relevant task-specific tests and `git diff --check`. Inspect staged changes and untracked files. On failure preserve output, investigate, fix within scope and rerun. Never change a recorded digest just to pass. Distinguish local checks from hosted CI.
- Keep credentials, learner records, private archives and sensitive security findings out of commits, screenshots and reports. Use least privilege. Independent risk review is weekly with immediate critical escalation. Record unknown residual risk explicitly.

## Close the session

Update affected tracker, key, PROJECT_STATUS.md, NEXT_ACTIONS.md, ENGINEERING_EVIDENCE.md, KNOWN_ISSUES.md, DEVELOPMENT_LOG.md and HANDOVER.md in the same reviewed change. Include UTC date, actor, branch, base and tested SHA, PR, changes, commands, actual results and failures, limits, blockers and next three actions. Use CHANGELOG.md only for releases. Reopen affected evidence on regression. Report review and approval separately. End with a clean status check and explain any remaining local changes.
