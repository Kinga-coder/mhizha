# Engineering Evidence · TASK-002 · 2026-12-14 UTC

## BRAND-001 · 2026-12-14 UTC

[Desktop specimen](evidence/brand/proof-1024.png) · [Mobile specimen](evidence/brand/proof-390.png) · [Source register](branding/README.md)

Chromium 156.0.8078.79 on Linux via loopback after local file navigation was blocked. At 320, 390, 768, 1024 and 1440 CSS px the two images decoded at 879 × 996 and rendered at 192 × 218 and 96 × 109 with less than one pixel of rounding. Both exposed the image role with name Mhizha. Initial 320 px test with 200% root font overflowed. After correcting layout, scroll width equalled viewport width at 320 px with enlarged text. Light and dark placements preserved the full mark. Visible reference agrees in composition, including lettering and underline. The later founder package enabled the comparison below. No device, screen reader, print, icon or application validation claimed.

[Side-by-side screenshot](evidence/brand/comparison.png) · [Reproducible comparison](branding/comparison.html). Both SHA-256 digests matched before processing. Chromium 156 centred both originals proportionally on a transparent 1800 × 2040 canvas. Intersection divided by union of pixels with alpha ≥128 was 99.82%. Of 3,672,000 pixels, 54,736 differed in at least one RGBA channel (1.49%). The SVG canvas is about 0.02% wider proportionally. Minor edge coverage differences are consistent with scaling and antialiasing. The two solid inks match. No visible change to the potter, vessel, lettering or underline at the proof size. Measurements depend on renderer. Preserve both original files without correction.

Local Python checks passed four integrity groups and 26 unit tests. Independent review pending.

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