"""Cross-check pending authority records without granting approval."""
import csv
import hashlib
import re

HISTORY_SHA256 = "cd60b4c66b09c598a6787ec0540b6d8d95b31e7c65aeda52c6bfe33af2650353"
ARCHIVE_REPORT_SHA256 = "2b32392dd3891a2b54b27ca29d4b49e3f94b01f0a40cd956876f93e12c398176"


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


def records(root, name):
    with (root / name).open(newline="") as stream:
        for row in csv.DictReader(stream, strict=True):
            check(None not in row and None not in row.values(), f"{name} malformed row")
            yield row


def authority(root):
    check(hashlib.sha256((root / "ARCHIVE_PARITY.csv").read_bytes()).hexdigest()
          == ARCHIVE_REPORT_SHA256, "archive report changed")
    check(hashlib.sha256((root / "GIT_HISTORY.csv").read_bytes()).hexdigest()
          == HISTORY_SHA256, "historical blob ledger changed")
    files = ["PRACTICAL_ENGINEERING_CHARTER.md", "ENGINEERING_LITERACY_MOBILE.md",
             "TOOLS_WORKMANSHIP_SAFETY.md", "EVL-032_Learning_Experience.md",
             "REAL_WORLD_FIDELITY.md", "CURRICULUM_BALANCE.md"]
    sources = {}
    for name in files:
        for line in (root / name).read_text().splitlines():
            match = re.match(r"(?:- )?([A-Z]+-P?\d{2}):", line)
            if match:
                key = match[1]
                check(key not in sources, f"duplicate source {key}")
                sources[key] = name, hashlib.sha256(line.strip().encode()).hexdigest()
    tracker = (root / "EVL-014_Implementation_Tracker.md").read_text()
    package = None
    criteria = {}
    for line in tracker.splitlines():
        title = re.match(r"^#{2,3} ([A-Z0-9]+-\d{3}) — ", line)
        if title:
            package = title[1]
        if line.startswith("- [ ] "):
            criteria[line.split()[3]] = package
    seen = set()
    for row in records(root, "AMENDMENTS.csv"):
        key = row["id"]
        check(key not in seen and sources.get(key) == (row["source"], row["line_sha256"]),
              f"{key} duplicate or stale source")
        seen.add(key)
        ids = row["criteria"].split()
        check(len(set(ids)) == len(ids) and all(i in criteria for i in ids),
              f"{key} unknown or repeated criterion")
        check(sorted({criteria[i] for i in ids}) == row["packages"].split(),
              f"{key} package mismatch")
        check(row["mapping"] == ("PARTIAL_CANDIDATE" if ids else "DECISION_REQUIRED")
              and row["proposed_verification"].strip(), f"{key} missing decision or method")
        check((row["owner"], row["evidence"], row["review"]) ==
              ("UNASSIGNED", "NONE", "PENDING"), f"{key} unsupported attribution or review")
    check(len(seen) == 55 and seen == sources.keys(), "incomplete amendment coverage")

    specs = {p.name[:7]: p for p in root.glob("EVL-*.md")}
    audited = set()
    for row in records(root, "CONFLICTS.csv"):
        key = row["spec"]
        check(key in specs and key not in audited and row["overlap"] in specs
              and row["overlap"] != key, f"{key} invalid audit reference")
        audited.add(key)
        lines = specs[key].read_text().splitlines()
        number = int(row["line"])
        check(0 < number <= len(lines) and lines[number-1].strip(), f"{key} invalid line")
        legacy = [str(i) for i, line in enumerate(lines, 1)
                  if any(term in line for term in ("All 33 controlled", "six current specifications",
                                                    "EVL-001 v0.8", "247 platform"))]
        check(legacy == row["historical_references"].split(), f"{key} stale authority markers")
        check(row["review"] == "PENDING" and row["finding"].strip()
              and row["missing_evidence"].strip() and row["kind"].strip()
              and row["amendments"].split() and set(row["amendments"].split()) <= seen,
              f"{key} invalid finding, amendment or review")
    check(len(audited) == 36, "incomplete specification audit")
    return "36 conflict records, 55 pending amendment records and pinned Git and archive reports"
