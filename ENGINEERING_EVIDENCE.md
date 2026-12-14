# Engineering Evidence · TASK-003 · 2026-12-14 UTC

TASK-003 against b8d9277 · Linux Python 3.12.14 · documentary and structural work only. [Source closure](SOURCE_CLOSURE.md), [mapping decisions](AUTHORITY.md), [security limits](SECURITY_READINESS.md).

- `python3 -B scripts/source_parity.py "$PRIVATE_ZIP"` read 242 CRC-checked entries with matching SHA-256. Exit 1 reproduced the expected historical 199 changes. CSV output matched the preserved report via cmp. Direct ZIP comparisons verified each of 198 files plus a single final LF and all 191 catalogue records before restoring bytes.
- `python3 -B scripts/verify_integrity.py` passed six groups, including both N1/C1 dispositions and all 55 proposals, 32 controls and 36 specification decisions. `python3 -B -m unittest discover -s scripts -v` ran 30 tests, OK. Negative cases include extra LF, changed text, altered CSV, false reviewer, broken control and modified skill.
- [Skill installation instructions](skills/README.md) tested with temporary CODEX_HOME. cmp passed and version 1.0 was printed. A second attempt refused the existing destination. Source SHA-256 b8b0e38ec46faba939d97abf0bdcf4bf064d55c9c6677e10886f8e101a41382c. No runtime discovery test.
- No independent human verification, revised gate status or implementation evidence. Check hosted CI against the actual PR head separately.

## Historical material through TASK-002

Earlier decision states are retained for provenance. The TASK-003 section above describes the current proposal.

# Engineering Evidence · TASK-002 · 2026-12-14 UTC

TASK-002 · Linux Python 3.12.14, proposed base c1e96e4. Local `python3 -B scripts/verify_integrity.py` passed four groups. `python3 -B -m unittest discover -s scripts -v` ran 23 tests, OK. `python3 -B scripts/source_parity.py` compared 248 Git paths, 231 identical and 17 documented changes. Founder ZIP passed SHA-256 and CRC. [Archive check](SOURCE_PARITY.md) exited 1 with 199 undocumented changes. All 242 Git hash pairs reproduced. Hosted checks validate the report digest and synthetic cases only. [Documentary review](GATE_A.md) provides no independent engineering evidence.

## Historical TASK-001 snapshot

[Task record](BASELINE_CONTROL.md) · P0-004.03, MON-001.03 · local structural checks only. Approval and independent review pending. [Existing DC screen](evidence/external/DC_LINEAR_ALGEBRA_SCREEN.md) is preliminary evaluation evidence only and was not rerun here.

Local Linux, Python 3.12.14, 2026-12-14 UTC. Initial verification rejected STD-001-A under a numeric-only assumption and exposed an unindexed DC screen. Corrected the parser and evidence index.

- `python3 -B scripts/verify_integrity.py` passed all three checks. 74 packages, 295 matching unique criteria, 0 accepted. 36 specification and 191 module blobs match inventories. 55 amendment IDs, governance files, JSON, inline file links and evidence index passed.
- `python3 -B -m unittest discover -s scripts -v` ran 14 tests, OK. Includes malformed JSON, duplicate IDs, altered text, broken links, evidence omission, stale inventory, missing governance content and unsupported status changes.

Manual snapshot at fc393bc plus Task 001 changes. Live sync unavailable. Earlier entries below are historical and may be stale.

---

# Engineering evidence

No executed tests or independent reviews. Candidate DC-03 analytical fixture: 12 V / 10 Ω = 1.2 A; P=14.4 W. Record exact model, SHA, reference, tolerance, actual, reviewer and decision when executed.


## v0.14 update
New synthetic reference cases are proposed, not executed solver benchmarks. Independent review pending.


## v0.15 update
34 proposed synthetic reference cases; no executed solver benchmarks or independent approval.


## v0.16 update
39 additional expanded drafts: PQ 10, PLC 12, CTL 8, SAF 9. Total 164/191 expanded, 27 starter-only. Reference cases are author-generated, not independently verified; no implementation or acceptance. Next: TWN 8, RES 10, MEC 9; then benchmark harness, standards verification and repository automation.

## v0.17 — 12 December 2026
All 191 modules now have expanded initial teaching drafts (27 added: TWN 8, RES 10, MEC 9). 36 specification drafts, 74 packages, 295 criteria; no acceptance claimed. Next: repository setup, Phase 0 contracts and UI prototype, first DC vertical slice, independent benchmark harness, standards and learning review. No live monitoring or software implementation yet.