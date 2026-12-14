"""Exercise the real closure ledger and proposed matrix in disposable copies."""
import shutil
import tempfile
import unittest
from pathlib import Path

from closure import imports, matrix
from verify_integrity import ROOT, inventory, documents


class ClosureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(temp.cleanup)
        cls.root = Path(temp.name) / "snapshot"
        shutil.copytree(ROOT, cls.root, ignore=shutil.ignore_patterns(
            ".git", "__pycache__", "node_modules", ".venv"))

    def reject(self, check, name, old, new, message):
        path = self.root / name
        raw = path.read_bytes()
        self.assertIn(old, raw)
        try:
            path.write_bytes(raw.replace(old, new, 1))
            with self.assertRaisesRegex(ValueError, message):
                check(self.root)
        finally:
            path.write_bytes(raw)

    def test_frozen_source(self):
        self.assertIn("198", imports(self.root))
        self.assertIn("55", matrix(self.root))

    def test_newline_exception_does_not_hide_edits(self):
        for edit in (b"X", b"\n", b"\r\n"):
            with self.subTest(edit=edit):
                self.reject(imports, "DOCUMENT_REGISTER.md", b"#", b"#" + edit, "single LF")

    def test_catalogue_exact_bytes(self):
        for before, after in ((b"MAT-01", b"BAD-01"), (b"\r\n", b"\n"),
                              (b"Engineering mathematics", b"Altered mathematics")):
            with self.subTest(before=before):
                self.reject(imports, "CURRICULUM_REGISTER.csv", before, after, "original")

    def test_export_wrapper_rejected(self):
        self.reject(inventory, "CURRICULUM_REGISTER.csv", b"id,area", b"index,id,area", "clean CSV")

    def test_amendment_trace(self):
        for before, after, message in [
            (b'"PRA-01":', b'"PRA-00":', "coverage"),
            (b'"EXP-001.01"', b'"BAD-001.01"', "trace"),
            (b'"EXP-001"', b'"BAD-001"', "package"),
            (b'SUP-PRA-02', b'SUP-PRA-01', "supplement"),
            (b'"reviewer": null', b'"reviewer": "fake"', "attribution"),
            (b'"test": "A learner', b'"test": "Any learner', "unrecorded"),
            (b'"R14":', b'"R15":', "control coverage"),
        ]:
            with self.subTest(before=before):
                self.reject(matrix, "REQUIREMENTS.json", before, after, message)

    def test_control_and_decision_drift(self):
        self.reject(matrix, "RISK_REGISTER.md", b"| R01 |", b"| R00 |", "control")
        self.reject(matrix, "SPEC_AUTHORITY.csv", b"PENDING", b"ACCEPTED", "disposition")
        self.reject(matrix, "FEATURE_REGISTER.json", b"Approve current", b"Alter", "baseline")

    def test_skill_revision(self):
        self.reject(documents, "skills/mhizha-start/SKILL.md",
                    b'version: "1.0"', b'version: "2.0"', "version review")
