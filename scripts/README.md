# Verification scripts

TASK-001 · v1 · review pending · maintainer unassigned. Run from the repository root with Python 3.10+ and its standard library.

- `python3 -B scripts/verify_integrity.py` reads local JSON, EVL-014, inventories, governance and Markdown. Expect six PASS lines. On FAIL, inspect the named record and source history before correcting it. No files written.
- `python3 -B -m unittest discover -s scripts -v` runs all test modules including disposable copies. Expect OK. Failures identify the regression or fixture needing review.

The baseline permits no acceptance transitions. Changes to evidence, reviewer, status, audit hashes or approved scope need corresponding reviewed checks and records. Inline relative file links are checked, including encoded paths. Fragment targets, reference-style links, external sites, semantic truth and reviewer identity are outside this check. Git blob hashes compare checkout bytes, so use LF except for the original CRLF curriculum register. Keep new Markdown evidence indexed in ENGINEERING_EVIDENCE.md.

The separate v0.32 evaluation script evaluate_dc_linear_algebra.py requires NumPy and SciPy in an evaluation environment. Run `python3 scripts/evaluate_dc_linear_algebra.py` there and compare four cases with the [screen](../evidence/external/DC_LINEAR_ALGEBRA_SCREEN.md). Investigate assertions or missing imports before reuse. Maintainer unassigned. Excluded from governance CI.

## TASK-002 · review pending · owner unassigned

- [authority.py](authority.py) runs inside verify_integrity.py. It checks [matrix](../AMENDMENTS.csv) source hashes, EVL-014 package membership, pending attribution, [conflict rows](../CONFLICTS.csv), selected historical references and the frozen Git and archive report checksums. Semantic relevance requires human review. Inspect failed rows against source before revising checks.
- [source_parity.py](source_parity.py) needs Git history and optionally a private ZIP. See [inputs, output and failure handling](../SOURCE_PARITY.md). No writes. Archive comparison stays outside CI.
- [test_authority.py](test_authority.py) runs via the unittest command above. It mutates temporary copies and generates synthetic ZIPs in memory. No founder file required. All three additions use only the Python standard library.

## TASK-003 · v1 · owner unassigned · review pending

[closure.py](closure.py) runs inside verify_integrity.py. It checks 198 exact LF transformations and original catalogue bytes against the pinned ledger, then validates the proposed REQUIREMENTS.json, control sources and specification decisions. [test_closure.py](test_closure.py) runs in unittest discovery. Standard library only. No working-tree writes. [Reproduce historical evidence separately](../SOURCE_CLOSURE.md). The frozen Task 002 AMENDMENTS.csv and CONFLICTS.csv are inputs. Changes to frozen sources, proposals or the skill must be reviewed and versioned with tests and an explicit replacement digest. Never refresh digests to suppress failures.
