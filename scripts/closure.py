"""Validate Task 003 dispositions against frozen Task 002 evidence."""
import hashlib
import json
import re

from authority import ARCHIVE_REPORT_SHA256, check, records


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def blob(raw):
    return hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()


def imports(root):
    check(sha(root / "ARCHIVE_PARITY.csv") == ARCHIVE_REPORT_SHA256, "archive report changed")
    counts = [0, 0]
    for row in records(root, "ARCHIVE_PARITY.csv"):
        if row["classification"] != "unexplained change":
            continue
        name = row["path"]
        raw = (root / name).read_bytes()
        if name == "CURRICULUM_REGISTER.csv":
            check(blob(raw) == row["source_blob"], f"{name} differs from original")
            counts[1] += 1
        else:
            check(blob(raw) == row["pr2_blob"] and blob(raw + b"\n") == row["source_blob"],
                  f"{name} change exceeds single LF disposition")
            counts[0] += 1
    check(counts == [198, 1], "unexpected import counts")
    return "198 exact single-LF dispositions and one original curriculum CSV"


def control_source(root, key, record):
    path = {"HK": "REPOSITORY_KEY", "CTRL": "DEVELOPMENT_CONTROL",
            "EXT": "RESOURCE_EVALUATION"}.get(key.split("-")[0], "RISK_REGISTER") + ".md"
    matches = [line.strip() for line in (root / path).read_text().splitlines()
               if re.match(r"^(?:\| )?" + key + r"[: ]", line)]
    check(len(matches) == 1 and record == dict(
        path=path, sha256=hashlib.sha256(matches[0].encode()).hexdigest()),
        f"{key} missing, duplicate or changed control")


def matrix(root):
    index = json.loads((root / "REQUIREMENTS.json").read_text())
    feature = root / "FEATURE_REGISTER.json"
    check(index["state"] == "PROPOSED" and index["approval"].strip()
          and index["original"] == dict(path=feature.name, count=295,
                                        tracker="EVL-014_Implementation_Tracker.md",
                                        sha256=sha(feature)), "unsupported original baseline")
    criteria = {r["id"] for r in json.loads(feature.read_text())["criteria"]}
    old = {r["id"]: r for r in records(root, "AMENDMENTS.csv")}
    check(len(old) == 55 and old.keys() == index["amendments"].keys(), "amendment coverage")
    for key, row in index["amendments"].items():
        origin = old[key]
        prior = origin["criteria"].split()
        ids = row["related"]
        check(row["source"] == dict(path=origin["source"], sha256=origin["line_sha256"])
              and ids and len(ids) == len(set(ids)) and set(prior) <= set(ids) <= criteria,
              f"{key} original trace lost")
        # EVL-014 groups the six non-numeric gates in CUR-002.
        packages = {i.split(".")[0] if "." in i else "CUR-002" for i in ids}
        check(sorted(packages) == row["packages"], f"{key} wrong package")
        proposal = row["supplement"]
        check(proposal["id"] == "SUP-" + key and proposal["state"] == "PROPOSED"
              and proposal["test"].strip() and row["method"].strip() and row["gap"].strip()
              and row["review"] == ("PARTIAL" if prior else "NEW_PARTIAL")
              and row["owner"] is None and row["reviewer"] is None and row["evidence"] == [],
              f"{key} unsupported supplement or attribution")

    controls = {f"{prefix}{i:02}" for prefix in ("HK-", "CTRL-", "EXT-G", "R")
                for i in range(1, 15 if prefix == "R" else 7)}
    check(index["controls"].keys() == controls, "control coverage")
    for key, row in index["controls"].items():
        control_source(root, key, row["source"])
        check(row["related"] in criteria and row["check"].strip() and row["owner"] is None
              and row["review"] == "PENDING" and row["evidence"] == [], f"{key} invalid control")

    findings = list(records(root, "CONFLICTS.csv"))
    decisions = list(records(root, "SPEC_AUTHORITY.csv"))
    check(len(decisions) == len(findings) == 36, "specification coverage")
    for row, issue in zip(decisions, findings):
        key = issue["spec"]
        check(row["spec"] == key and row["path"].startswith(key + "_")
              and (root / row["path"]).is_file() and row["finding_line"] == issue["line"]
              and row["dependencies"] == issue["overlap"] + " " + issue["amendments"]
              and row["disposition"].strip() and row["review"] == "PENDING",
              f"{key} invalid disposition")
    check(sha(root / "REQUIREMENTS.json") ==
          "fe09339f167e979d910e629d7eedfca3293d0b25f1bf4041e208daac14d5c39f",
          "unrecorded requirement revision")
    check(sha(root / "SPEC_AUTHORITY.csv") ==
          "0a40719f4243e33a5ad5a6a7d66bb8904b9872a485414f7149f3fa5f88298aa3",
          "unrecorded specification decision")
    return "55 partial mappings, 55 proposals, 32 controls and 36 dispositions"
