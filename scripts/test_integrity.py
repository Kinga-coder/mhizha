"""Exercise real baseline formats in a temporary copy."""
import shutil
import tempfile
import unittest
from pathlib import Path

from verify_integrity import ROOT, TRACKER, documents, inventory, register, verify


class IntegrityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(temp.cleanup)
        cls.root = Path(temp.name) / "repo"
        shutil.copytree(ROOT, cls.root, ignore=shutil.ignore_patterns(
            ".git", "__pycache__", "node_modules", ".venv"))

    def mutate(self, check, name, before, after, error):
        path = self.root / name
        original = path.read_text()
        self.assertIn(before, original)
        try:
            path.write_text(original.replace(before, after, 1))
            with self.assertRaisesRegex(ValueError, error):
                check(self.root)
        finally:
            path.write_text(original)

    def test_complete_baseline(self):
        self.assertEqual(verify(self.root), [])

    def test_truncation(self):
        self.mutate(register, "FEATURE_REGISTER.json", "]\n}", "", "FEATURE_REGISTER")

    def test_duplicate(self):
        self.mutate(register, "FEATURE_REGISTER.json", "P0-001.02", "P0-001.01", "duplicate")

    def test_description(self):
        self.mutate(register, "FEATURE_REGISTER.json", "Approve current", "Alter", "description")

    def test_standards_trace(self):
        self.mutate(register, TRACKER, "STD-001-A", "CUR-002.05", "invalid criterion")

    def test_amendment(self):
        self.mutate(documents, "CURRICULUM_BALANCE.md", "LINK-05:", "LINK-04:", "amendment")

    def test_tick(self):
        self.mutate(register, TRACKER, "[ ] P0-001.01", "[x] P0-001.01", "checkbox")

    def test_status(self):
        for state in ("Accepted", "Released", "Unknown"):
            self.mutate(register, "FEATURE_REGISTER.json", "Not started", state, "unsupported")

    def test_stage(self):
        self.mutate(documents, "ROADMAP.md", "In progress", "Accepted", "unsupported")

    def test_module(self):
        self.mutate(inventory, "CURRICULUM_REGISTER.csv", ",MAT-01,", ",MAT-02,", "unique")

    def test_stale_spec(self):
        self.mutate(inventory, TRACKER, "Master", "Edited", "stale audit")

    def test_governance(self):
        self.mutate(documents, "HANDOVER.md", (self.root / "HANDOVER.md").read_text(),
                    "", "empty HANDOVER")

    def test_link(self):
        self.mutate(documents, "REPOSITORY_KEY.md", "(README.md)", "(missing.md)", "broken")

    def test_evidence(self):
        self.mutate(documents, "ENGINEERING_EVIDENCE.md",
                    "(evidence/external/DC_LINEAR_ALGEBRA_SCREEN.md)", "(README.md)", "unindexed")
