# Source parity · TASK-002 · 2026-12-14 UTC

**Archive integrity passed. Byte parity remains unresolved.** The founder supplied Mhizha_Development_Baseline_v0.17.zip as an upload with suffix (1). The file contains 450,969 bytes. SHA-256 matches the founder value.

`4cd66816bc447ea1c073ccc6de49c52e38b1147d9a741b8fc5304fee85ae0fdd`

Both `unzip -t` and Python ZIP reads passed for 242 files. [Per-entry report](ARCHIVE_PARITY.csv) compares raw Git blob hashes to PR #2. Independently recomputed all pairs locally with git hash-object --stdin and git rev-parse. No extraction, source replacement or archive publication.

| Classification | Entries | Basis |
|---|---:|---|
| Unchanged | 27 | Exact blob match |
| Documented amendment | 16 | 15 post-import document edits and Task 001 register recovery |
| Unexplained change | 199 | 198 final LF losses and one CSV export transformation without documented authorisation |
| Missing file | 0 | Every original path exists |
| Total | 242 | 215 byte differences |

Classifications are exclusive. The unexplained category describes missing change authority even where the byte transformation is known. Across all entries the pre-charter import lost one terminal LF in 213 files, including 15 later edited documents. The latter are listed as documented amendments with the LF loss retained in the detail column. Intervening commit IDs are in the Git ledger. Obtain a founder decision to retain or restore import formatting. No whitespace normalisation counted as an exact match.

- CURRICULUM_REGISTER.csv contains a two-line export wrapper, an added zero-based index and changed row endings. Removing the wrapper and index for comparison only yielded identical header and 191 data rows, cell for cell.
- FEATURE_REGISTER.json in the archive is complete. The imported fragment ends at 25,243 bytes versus 53,657 original bytes. PR #2 reproduces all 295 unique objects and all fields by ID. Fourteen positions differ because the six standards and expansion criteria precede the eight monitoring rows in PR #2. Keep IDs as keys. No requirement was lost.
- PR #2 has 35 additional paths outside the archive. Six were already present at the historical snapshot (README and five older export/development/tracker files). Do not delete these as missing source entries.

## Independent Git evidence

| Reference | Purpose |
|---|---|
| 7ac02b39453e17a8589357843005147d5a1c16f1 | Last curriculum completion commit before the practical charter |
| c1e96e4c21805daaa5b9940b5f95a96917e2909d | Proposed PR #2 comparison target, includes register recovery |
| fc393bcd89a9d78161583032fc6293067034e83e | Main at inspection, left unchanged |

[Git ledger](GIT_HISTORY.csv) retains both blob IDs for each historical path. Of 248 historical paths, 231 match and 17 changed with documented history. No missing historical paths or unexplained changes within that Git comparison. Another 29 paths exist only in PR #2. The 17 comprise seven numbered drafts (001, 002, 006, 008, 014, 032, 035), nine governance/navigation records and FEATURE_REGISTER.json. The last was already incomplete at import. The by-ID comparison above resolves its content question.

The ledger lists the intervening commits per changed path. Use `git show <commit> -- <path>` to inspect the patch and `git cat-file blob <blob-id>` to reproduce either version. Charter through contextual links span 9bce91f to a6a42c7. Sprint, housekeeping, reporting, risk and external screening span 080d260 to fc393bc. c1e96e4 records integrity work. This classifies documented history without authorising its substance.

## Reproduction

Use a full clone containing both commits. Run `python3 -B scripts/source_parity.py` for the Git comparison only. Retain the original ZIP read-only outside this public repository and run `python3 -B scripts/source_parity.py /private/path/Mhizha_Development_Baseline_v0.17.zip`. Compare CSV stdout with ARCHIVE_PARITY.csv. The expected exit is 1 for 199 unresolved changes. If a wrapper directory is confirmed, pass its exact name with trailing slash via `--prefix`. Never guess basename matches.

The checker reads without extraction, reports the archive SHA-256, requires 242 regular file entries and reads through CRC checks. Directory entries, encrypted files, links, ambiguous paths or more than 256 MiB expanded require separate inspection. It compares raw bytes with the Git SHA-1 blob header and exact PR #2 paths. Documented edits require ledger history plus an exact import match after the one-byte comparison or by-ID equality for the recovered register. Other differences require explanation even if they look like line endings. Missing files and unexplained changes return nonzero. Review any discrepancies with the founder before revising the ledger. A matching digest alone cannot establish provenance.

## Operational skill

The requested read-only find for SKILL.md paths containing mhizha under $HOME, /workspace and /mnt returned zero matches. No installed mhizha-start version was exposed by the skill catalog or local skill roots. Neither source recovery nor installed-version comparison was possible. Obtain the founder configuration and version manifest, inspect without executing, compare file digests and declared versions against the actual installation, and record drift privately. START_PLAN.md is a historical project plan. Operational startup instructions govern session procedure only. Repository authority remains with the applicable governance records, numbered drafts and amendments. Do not commit private configuration or credentials.
