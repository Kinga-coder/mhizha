"""Read-only checks for the proposed EVL-014 v0.11 baseline."""
import csv
import hashlib
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit
from authority import authority
from closure import imports, matrix

ROOT = Path(__file__).resolve().parents[1]
TRACKER = "EVL-014_Implementation_Tracker.md"
REQUIRED = """AGENTS README BASELINE_CONTROL DOCUMENT_REGISTER DEVELOPMENT_CONTROL
DEVELOPMENT_LOG HANDOVER KNOWN_ISSUES NEXT_ACTIONS PROJECT_STATUS ENGINEERING_EVIDENCE
REPOSITORY_KEY ROADMAP SPRINT_001 RISK_REGISTER PRACTICAL_ENGINEERING_CHARTER
PRACTICAL_CURRICULUM ENGINEERING_LITERACY_MOBILE TOOLS_WORKMANSHIP_SAFETY
REAL_WORLD_FIDELITY CURRICULUM_BALANCE LICENSING_POLICY RESOURCE_EVALUATION
EXTERNAL_RESOURCES_REGISTER DEPENDENCY_REGISTER THIRD_PARTY_NOTICES GATE_A AUTHORITY
SOURCE_CLOSURE SECURITY_READINESS ASSIGNMENTS skills/README skills/mhizha-start/SKILL""".split()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique_pairs(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"duplicate JSON key {key}")
        result[key] = value
    return result


def invalid_constant(token):
    raise ValueError(f"invalid JSON constant {token}")


def read_json(path):
    try:
        return json.loads(path.read_text(), object_pairs_hook=unique_pairs,
                          parse_constant=invalid_constant)
    except ValueError as error:
        raise ValueError(f"{path.name}: {error}") from error


def tracker(root):
    source = (root / TRACKER).read_text()
    require("Baseline: 74 packages; 295 mandatory acceptance criteria; 0 accepted."
            in source, "EVL-014 baseline declaration changed")
    packages = {}
    for line in source.split("## P0-001 —")[0].splitlines():
        if not line.startswith("| ") or line.startswith("| ID "):
            continue
        _, code, title, deps, status, count, _ = map(str.strip, line.split("|"))
        require(code not in packages and title, f"invalid package {code}")
        require(status == "Not started" and re.fullmatch(r"0/\d+", count),
                f"{code} unsupported package status or count")
        packages[code] = (title, deps, int(count[2:]))
    require(len(packages) == 74, "expected 74 packages")
    expected = {}
    for code, (title, deps, count) in packages.items():
        require(set(deps.split(",")) <= packages.keys() | {"None"},
                f"{code} unknown dependency")
        sections = re.findall(rf"^#{{2,3}} {re.escape(code)} — (.*?)(?=^#|\Z)",
                              source, re.M | re.S)
        require(len(sections) == 1, f"{code} missing or duplicate section")
        body = sections[0]
        require(body.startswith(f"{title}\n\nDependencies: {deps}."),
                f"{code} title or dependency mismatch")
        require(re.findall(r"^Status: (.*?)\.", body, re.M) == ["Not started"],
                f"{code} unsupported status")
        rows = re.findall(r"^- \[ \] (\S+) — (.*)$", body, re.M)
        require(len(rows) == count, f"{code} criterion count or checkbox mismatch")
        for number, (key, text) in enumerate(rows, 1):
            expected_id = f"{code}.{number:02}"
            if code == "CUR-002" and number > 4:
                suffixes = ["STD-001-A", "STD-001-B", "STD-001-C", "STD-001-D",
                            "CUR-EXP-A", "CUR-EXP-B"]
                require(count == 10, "CUR-002 standards and expansion gates missing")
                expected_id = suffixes[number - 5]
            require(key == expected_id and text.strip(),
                    f"{code} invalid criterion {key}")
            expected[key] = text
    require(len(expected) == len(re.findall(r"^- \[", source, re.M)) == 295,
            "expected exactly 295 unchecked criteria")
    return expected


def register(root):
    data = read_json(root / "FEATURE_REGISTER.json")
    require(isinstance(data, dict) and set(data) == {"baseline", "criteria"}
            and data["baseline"] == "0.11" and isinstance(data["criteria"], list),
            "invalid register schema")
    remaining = tracker(root)
    seen = set()
    for row in data["criteria"]:
        require(isinstance(row, dict) and isinstance(row.get("id"), str),
                "invalid criterion record")
        key = row["id"]
        require(key not in seen, f"duplicate ID {key}")
        seen.add(key)
        require(key in remaining and row.get("requirement") == remaining.pop(key),
                f"{key} unknown ID or description mismatch")
        # No approved transitions or evidence records in this baseline.
        require(row == dict(id=key, requirement=row["requirement"],
                            status="Not started", evidence=[], reviewer=None),
                f"{key} unsupported status, evidence or metadata")
    require(not remaining, f"missing criteria {list(remaining)}")
    return "74 packages, 295 matching criteria, 0 accepted"


def inventory(root):
    with (root / "CURRICULUM_REGISTER.csv").open(newline="") as stream:
        modules = list(csv.DictReader(stream, strict=True))
    require(modules and list(modules[0])[0] == "id", "expected clean CSV starting with id")
    ids = {row["id"] for row in modules}
    require(len(ids) == len(modules) == 191, "expected 191 unique modules")
    for row in modules:
        key = row["id"]
        require(re.fullmatch(r"[A-Z]+-\d{2}", key) and None not in row
                and row["content_path"] == f"curriculum/{key}.md",
                f"{key} invalid curriculum path or row")
    files = {p.stem for p in (root / "curriculum").glob("*.md")}
    require(files == ids | {"REFERENCE_DC-03"}, "curriculum file set mismatch")
    for name in ("CURRICULUM", "SPEC"):
        with (root / f"{name}_AUDIT.csv").open(newline="") as stream:
            rows = list(csv.DictReader(stream, strict=True))
        targets = ({f"curriculum/{key}.md" for key in ids} if name == "CURRICULUM"
                   else {p.name for p in root.glob("EVL-*.md")})
        if name == "SPEC":
            require(len(targets) == 36 and {p[:7] for p in targets} ==
                    {f"EVL-{i:03}" for i in range(1, 37)}, "expected EVL-001–036")
        require(len(rows) == len(targets) and {r["path"] for r in rows} == targets,
                f"{name} audit mismatch")
        for row in rows:
            path = row["path"]
            if name == "CURRICULUM":
                require(path == f"curriculum/{row['module_id']}.md", path)
            require(row["audit_status"] == "NOT_REVIEWED", f"{path} unsupported review")
            raw = (root / path).read_bytes()
            digest = hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()
            require(digest == row["source_blob_sha"], f"{path} stale audit hash")
    return "36 specifications and 191 module blobs match audit inventories"


def amendments(root):
    groups = {
        "PRACTICAL_ENGINEERING_CHARTER": {"PRA-": 12},
        "ENGINEERING_LITERACY_MOBILE": {"LIT-": 4, "MOB-": 3, "CTX-": 5},
        "TOOLS_WORKMANSHIP_SAFETY": {"TLS-": 2, "SAF-P": 5},
        "EVL-032_Learning_Experience": {"CAU-": 4},
        "REAL_WORLD_FIDELITY": {"RWF-": 8},
        "CURRICULUM_BALANCE": {"BAL-": 7, "LINK-": 5},
    }
    for document, ranges in groups.items():
        source = (root / (document + ".md")).read_text()
        expected = {f"{prefix}{i:02}" for prefix, total in ranges.items()
                    for i in range(1, total + 1)}
        found = re.findall(r"^(?:- )?([A-Z]+-P?\d{2}):[ \t]+\S", source, re.M)
        require(len(found) == len(expected) and set(found) == expected,
                f"{document} missing, duplicate or unexpected amendment ID")


def documents(root):
    skill = root / "skills/mhizha-start/SKILL.md"
    require(hashlib.sha256(skill.read_bytes()).hexdigest() ==
            "b8b0e38ec46faba939d97abf0bdcf4bf064d55c9c6677e10886f8e101a41382c",
            "mhizha-start v1.0 changed without version review")
    amendments(root)
    for name in REQUIRED:
        require((root / (name + ".md")).read_text().strip(), f"empty {name}")
    stages = re.findall(r"^\| (S\d+) \| [^|]+ \| ([^|]+) \|",
                        (root / "ROADMAP.md").read_text(), re.M)
    for stage, state in stages:
        require(state in {"Drafted, not accepted", "In progress",
                          "In progress (draft only)", "Planned"},
                f"{stage} unsupported stage state {state}")
    require(len(stages) >= 9, "missing roadmap stages")
    for path in root.rglob("*"):
        if ".git" in path.parts:
            continue
        if path.suffix == ".json":
            read_json(path)
        if path.suffix != ".md":
            continue
        for number, line in enumerate(path.read_text().splitlines(), 1):
            for link in re.findall(r"\]\(([^()\s]*(?:\([^()]*\)[^()\s]*)*)\)", line):
                url = urlsplit(link)
                if url.scheme or url.netloc or not url.path:
                    continue
                target = (path.parent / unquote(url.path)).resolve()
                require(target.is_relative_to(root) and target.exists(),
                        f"{path.name}:{number} broken link {link}")
    evidence = (root / "ENGINEERING_EVIDENCE.md").read_text()
    require("(evidence/external/DC_LINEAR_ALGEBRA_SCREEN.md)" in evidence,
            "unindexed DC screen")
    for report in (root / "evidence").rglob("*.md"):
        require(f"({report.relative_to(root)})" in evidence,
                f"unindexed evidence {report.name}")
    return "55 amendment IDs, governance files, JSON, inline file links and evidence index"


def verify(root):
    errors = []
    for check in (register, inventory, documents, authority, imports, matrix):
        try:
            print("PASS", check(root))
        except (ValueError, OSError, KeyError, csv.Error, TypeError) as error:
            errors.append(f"FAIL {check.__name__}: {error}")
    return errors


if __name__ == "__main__":
    failures = verify(ROOT)
    for failure in failures:
        print(failure, file=sys.stderr)
    sys.exit(bool(failures))
