# Source discrepancy closure · TASK-003

Comparison base b8d9277d1d000a0099fcc0d4ab5f9fb278bc4c5f. [Task 002 report](SOURCE_PARITY.md), [242-row ledger](ARCHIVE_PARITY.csv) and [import history](GIT_HISTORY.csv) are preserved. The private v0.17 ZIP SHA-256 is `4cd66816bc447ea1c073ccc6de49c52e38b1147d9a741b8fc5304fee85ae0fdd`.

## Disposition of each historical row

Select rows by exact classification in ARCHIVE_PARITY.csv. Every “unexplained change” except CURRICULUM_REGISTER.csv receives disposition **N1**. The sole exception receives **C1**. The ledger path and two Git blob IDs are the stable row keys. These proposed decisions apply only to this evidence set.

| ID | Paths | Verified condition | Treatment |
|---|---:|---|---|
| N1 | 198 | Raw repository bytes equal the PR #2 blob and adding exactly one LF yields the original archive blob | Retain imported bytes as documented normalisation subject to founder confirmation |
| C1 | 1 | All original 191 IDs and every cell matched the previous indexed export after stripping its two wrapper lines and index | Restored exact archive bytes including CRLF and final terminator |
| Prior evidence | 43 | 27 unchanged and 16 documented amendments at PR #2 | Preserve original comparison and subsequent histories |

All 199 discrepancies have technical dispositions. No missing archive paths. No general whitespace waiver. The 15 documented amendments with earlier LF loss remain documented amendments. This does not assert byte parity of the entire current tree.

The restored [catalogue](CURRICULUM_REGISTER.csv) has 191 unique modules in original order, 21 columns and no synthetic index. Git blob `d03c838457b51cbd4d196b296008ff78541f88ec`. SHA-256 `4e80b21f97733e78fc6313b5ddc8b7cb82caaaf10682cc5b712f8e91e3d64ba1`. A path-specific Git attribute preserves the original line endings. No curriculum content was added.

## Reproduce

In a full clone with both historical commits, run `python3 -B scripts/source_parity.py "$PRIVATE_ZIP" > /tmp/mhizha-historical.csv`. The original comparison must exit 1 for the historical findings. Run `cmp /tmp/mhizha-historical.csv ARCHIVE_PARITY.csv` and require exit 0. Both were observed with the founder ZIP. The historical command must never silently change to green. Keep the ZIP private.

Run `python3 -B scripts/verify_integrity.py` for current dispositions. The closure check recomputes both blob hashes per N1 record and original bytes for C1 against the pinned ledger without needing the private ZIP. The inventory check compares IDs and paths with the audit. Unit tests inject content, line-ending, wrapper and index changes. Changes to previously normalised files require a separately reviewed trace from the frozen blob to the new revision. This includes the EVL-012 change on sibling PR #4. Reconcile that patch explicitly before combining branches.
