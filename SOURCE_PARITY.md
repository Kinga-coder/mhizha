# Source parity · TASK-002 · 2026-12-14 UTC

**Blocked.** No founder ZIP bytes were available to inspect. The expected name is `Mhizha_Development_Baseline_v0.17.zip`. The expected 242 entries come from the task description. SHA-256, actual entry count, CRC integrity and all four archive classification counts remain unknown. Zero archive entries were compared. Do not infer a six-file discrepancy by subtracting an unverified archive count from a Git tree.

The attached workspace, shared downloads, accessible skill locations, repository history, branches, release assets and PR records yielded no founder archive or mhizha-start source. No matching result in the connected mail search or accessible Mhizha Pages search. This is a source availability limitation.

## Independent Git evidence

| Reference | Purpose |
|---|---|
| 7ac02b39453e17a8589357843005147d5a1c16f1 | Last curriculum completion commit before the practical charter |
| c1e96e4c21805daaa5b9940b5f95a96917e2909d | Proposed PR #2 comparison target, includes register recovery |
| fc393bcd89a9d78161583032fc6293067034e83e | Main at inspection, left unchanged |

[Git ledger](GIT_HISTORY.csv) retains both blob IDs for each historical path. Of 248 historical paths, 231 match and 17 changed with documented history. No missing historical paths or unexplained changes within that Git comparison. Another 29 paths exist only in PR #2. The 17 comprise seven numbered drafts (001, 002, 006, 008, 014, 032, 035), nine governance/navigation records and FEATURE_REGISTER.json. The last was already incomplete at import. Its restored bytes require comparison against the founder copy.

The ledger lists the intervening commits per changed path. Use `git show <commit> -- <path>` to inspect the patch and `git cat-file blob <blob-id>` to reproduce either version. Charter through contextual links span 9bce91f to a6a42c7. Sprint, housekeeping, reporting, risk and external screening span 080d260 to fc393bc. c1e96e4 records integrity work. This classifies documented history without authorising its substance.

## Reproduction

Use a full clone containing both commits. Run `python3 -B scripts/source_parity.py` for the Git comparison only. Once supplied, retain the original ZIP read-only outside this public repository and run `python3 -B scripts/source_parity.py /private/path/Mhizha_Development_Baseline_v0.17.zip`. Keep CSV stdout and diagnostic stderr privately until reviewed. If a wrapper directory is confirmed, pass its exact name with trailing slash via `--prefix`. Never guess basename matches.

The checker reads without extraction, reports the archive SHA-256, requires 242 regular file entries and reads through CRC checks. Directory entries, encrypted files, links, ambiguous paths or more than 256 MiB expanded require separate inspection. It compares raw bytes with the Git SHA-1 blob header and exact PR #2 paths. Only exact ledger pairs with commit references qualify as documented amendments. Other differences require explanation even if they look like line endings. Missing files and unexplained changes return nonzero. Review any discrepancies with the founder before revising the ledger. A matching digest alone cannot establish provenance.

## Operational skill

No installed mhizha-start version was exposed by the skill catalog or local skill roots. Neither source recovery nor installed-version comparison was possible. Obtain the founder configuration and version manifest, inspect without executing, compare file digests and declared versions against the actual installation, and record drift privately. START_PLAN.md is a historical project plan. Operational startup instructions govern session procedure only. Repository authority remains with the applicable governance records, numbered drafts and amendments. Do not commit private configuration or credentials.
