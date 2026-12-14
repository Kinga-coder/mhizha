import hashlib
import io
import tempfile
import unittest
from pathlib import Path
from zipfile import BadZipFile, ZipFile

from authority import authority
from source_parity import ROOT, blob, compare, read_archive, analyse, match_catalogue, match_register


class AuthorityTests(unittest.TestCase):
    def test_baseline(self):
        self.assertIn("36 conflict", authority(ROOT))

    def test_corrupt_records(self):
        cases = [
            ("AMENDMENTS.csv", "PRA-02,", "PRA-01,", "duplicate"),
            ("AMENDMENTS.csv", "CORE-001.01", "BAD-001.01", "criterion"),
            ("AMENDMENTS.csv", "CORE-001 UI-001,", "UI-001,", "package"),
            ("AMENDMENTS.csv", "DECISION_REQUIRED", "MAPPED", "decision"),
            ("AMENDMENTS.csv", "NONE,PENDING", "NONE,ACCEPTED", "review"),
            ("AMENDMENTS.csv", "UNASSIGNED", "Founder", "attribution"),
            ("CONFLICTS.csv", "EVL-001,9,", "EVL-001,0,", "invalid line"),
            ("CONFLICTS.csv", "EVL-032,PRA-01", "EVL-032,PRA-99", "finding"),
            ("CONFLICTS.csv", "252 268", "268", "markers"),
            ("CONFLICTS.csv", "EVL-002,4,", "EVL-001,4,", "audit reference"),
            ("CONFLICTS.csv", "PENDING", "ACCEPTED", "review"),
            ("GIT_HISTORY.csv", "AGENTS.md", "OTHER.md", "ledger"),
            ("ARCHIVE_PARITY.csv", "unexplained change", "unchanged", "archive report"),
            ("PRACTICAL_ENGINEERING_CHARTER.md", "Five integrated", "Six integrated", "stale"),
        ]
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            for path in ROOT.iterdir():
                if path.suffix in {".md", ".csv"}:
                    (root / path.name).write_bytes(path.read_bytes())
            for name, old, new, error in cases:
                with self.subTest(name=name, original=old):
                    path = root / name
                    original = path.read_text()
                    self.assertIn(old, original)
                    path.write_text(original.replace(old, new, 1))
                    try:
                        with self.assertRaisesRegex(ValueError, error):
                            authority(root)
                    finally:
                        path.write_text(original)


class ArchiveTests(unittest.TestCase):
    def fixture(self, first="0", size=242):
        data = io.BytesIO()
        with ZipFile(data, "w") as archive:
            for i in range(size):
                archive.writestr(str(i) if i else first, b"example-content")
        return data

    def test_zip(self):
        result = read_archive(self.fixture())
        self.assertEqual(len(result), 242)
        self.assertEqual(result["0"], hashlib.sha1(b"blob 15\0example-content").hexdigest())
        self.assertEqual(blob(b""), "e69de29bb2d1d6434b8b29ae775ad8c2e48c5391")

    def test_invalid_entries(self):
        for first in ("../a", "/a", "a/./b", "folder/", "C:\\abc"):
            with self.subTest(first=first), self.assertRaises(ValueError):
                read_archive(self.fixture(first))
        with self.assertRaises(ValueError):
            read_archive(self.fixture(size=241))
        with self.assertRaises(ValueError):
            read_archive(self.fixture(), "unexpected/")

    def test_crc(self):
        raw = self.fixture().getvalue().replace(b"example-content", b"altered-content", 1)
        with self.assertRaises(BadZipFile):
            read_archive(io.BytesIO(raw))

    def test_classification(self):
        rows = compare(dict(a="1", b="2", c="3", d="4"), dict(a="1", b="9", c="8"),
                       {"b": ("2", "9"), "c": ("0", "8")})
        self.assertEqual([row[-1] for row in rows], [
            "unchanged", "documented amendment", "unexplained change", "missing file"])

    def test_wrong_founder_archive(self):
        with self.assertRaisesRegex(ValueError, "checksum"):
            list(analyse(self.fixture(), {}, {}, {}))

    def test_register_equivalence(self):
        import json
        raw = (ROOT / "FEATURE_REGISTER.json").read_bytes()
        data = json.loads(raw)
        data["criteria"].reverse()
        self.assertTrue(match_register(raw, json.dumps(data)))
        data["criteria"][0]["reviewer"] = "unsupported"
        self.assertFalse(match_register(raw, json.dumps(data)))
        data["criteria"][0] = data["criteria"][1]
        self.assertFalse(match_register(raw, json.dumps(data)))

    def test_export_equivalence(self):
        raw = (ROOT / "CURRICULUM_REGISTER.csv").read_bytes()
        source = raw
        records = [b"index," + raw.splitlines()[0]]
        records.extend(str(i).encode() + b"," + line
                       for i, line in enumerate(raw.splitlines()[1:]))
        raw = b"wrapper\nheader\n" + b"\n".join(records)
        self.assertTrue(match_catalogue(source, raw))
        self.assertFalse(match_catalogue(source, raw.replace(b"MAT-01", b"MAT-00", 1)))
