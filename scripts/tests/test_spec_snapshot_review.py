import hashlib
import json
import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from spec_snapshot_review import inspect, REQUIRED


class SnapshotReviewTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for name in REQUIRED:
            p = self.root / name
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text("example\n", encoding="utf-8")
        self.spec = self.root / REQUIRED[0]
        self.tasks = self.root / REQUIRED[1]
        self.spec.write_text("- **FR-001**: deny unknown actions\n", encoding="utf-8")
        self.tasks.write_text("- [x] T003 workspace\n- [ ] T007 tests\n", encoding="utf-8")
        self.fixture = self.root / REQUIRED[3]
        self.fixture.write_text(json.dumps({"cases": [{"id": f"CV-{i:02}", "vectors": [{}]} for i in range(1, 15)]}), encoding="utf-8")
        self.manifest = {"files": {name: hashlib.sha256((self.root / name).read_bytes()).hexdigest() for name in REQUIRED}, "completed_tasks": {"T003": "https://github.com/example/project/actions/runs/1"}}

    def test_unchanged_snapshot(self):
        self.assertEqual(inspect(self.root, self.manifest), [])

    def test_same_id_changed_requirement(self):
        self.spec.write_text("- **FR-001**: allow unknown actions\n", encoding="utf-8")
        self.assertIn(f"DIGEST_MISMATCH {REQUIRED[0]}", inspect(self.root, self.manifest))

    def test_missing_fixture(self):
        self.fixture.unlink()
        self.assertIn(f"MISSING_OR_UNREADABLE {REQUIRED[3]}", inspect(self.root, self.manifest))

    def test_completion_without_external_record(self):
        self.tasks.write_text("- [x] T003 workspace\n- [x] T007 tests\n", encoding="utf-8")
        self.assertIn("MISSING_TASK_EVIDENCE T007", inspect(self.root, self.manifest))

    def test_missing_manifest_file(self):
        del self.manifest["files"][REQUIRED[2]]
        self.assertIn(f"MISSING_TRUSTED_DIGEST {REQUIRED[2]}", inspect(self.root, self.manifest))

    def test_blank_evidence_is_not_evidence(self):
        self.manifest["completed_tasks"]["T003"] = " "
        self.assertIn("MISSING_TASK_EVIDENCE T003", inspect(self.root, self.manifest))

    def test_missing_fixture_group_even_with_updated_digest(self):
        data = json.loads(self.fixture.read_text())
        data["cases"].pop()
        self.fixture.write_text(json.dumps(data), encoding="utf-8")
        self.manifest["files"][REQUIRED[3]] = hashlib.sha256(self.fixture.read_bytes()).hexdigest()
        self.assertIn("INVALID_FIXTURE_GROUPS", inspect(self.root, self.manifest))

    def test_duplicate_fixture_group(self):
        data = json.loads(self.fixture.read_text())
        data["cases"][-1] = data["cases"][0]
        self.fixture.write_text(json.dumps(data), encoding="utf-8")
        self.assertIn("INVALID_FIXTURE_GROUPS", inspect(self.root, self.manifest))

    def test_symlink_rejected(self):
        target = self.root / "other.md"
        target.write_bytes(self.spec.read_bytes())
        self.spec.unlink()
        self.spec.symlink_to(target)
        self.assertIn(f"MISSING_OR_UNREADABLE {REQUIRED[0]}", inspect(self.root, self.manifest))

    def test_invalid_manifest(self):
        self.assertEqual(inspect(self.root, {}), ["INVALID_MANIFEST"])


if __name__ == "__main__":
    unittest.main()
