import json
from pathlib import Path
import subprocess
import tempfile
import unittest

from validate_ci_request import validate


class CIRequestTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.git("init", "-q")
        self.git("config", "user.name", "CI test")
        self.git("config", "user.email", "ci@example.invalid")
        self.write("source.tex", "original")
        self.base = self.commit()
        self.workflow = "algebraic-geometry-ch24"
        self.marker = f".github/ci-requests/{self.workflow}.json"

    def git(self, *args):
        return subprocess.check_output(["git", "-C", str(self.root), *args], stderr=subprocess.PIPE).decode().strip()

    def write(self, name, content):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    def commit(self):
        self.git("add", "-A")
        self.git("commit", "-qm", "fixture")
        return self.git("rev-parse", "HEAD")

    def request(self, **overrides):
        data = dict(workflow=self.workflow, reviewed_sha=self.base, scope="ALG-24", reason="technical acceptance")
        data.update(overrides)
        self.write(self.marker, json.dumps(data))

    def check(self, head, before=None):
        return validate(self.root, self.workflow, before or self.base, head)

    def test_exact_parent_request(self):
        self.request()
        self.assertEqual(self.check(self.commit())["mode"], "explicit_request")

    def test_ordinary_push(self):
        self.write("source.tex", "changed")
        self.assertEqual(self.check(self.commit())["mode"], "ordinary_push")

    def test_stale_marker_ignored_on_ordinary_push(self):
        self.request()
        parent = self.commit()
        self.write("source.tex", "changed")
        self.assertEqual(self.check(self.commit(), parent)["mode"], "ordinary_push")

    def test_wrong_reviewed_sha(self):
        self.request(reviewed_sha="1" * 40)
        with self.assertRaisesRegex(ValueError, "exact parent"):
            self.check(self.commit())

    def test_wrong_workflow(self):
        self.request(workflow="other")
        with self.assertRaisesRegex(ValueError, "another workflow"):
            self.check(self.commit())

    def test_mixed_source_and_request(self):
        self.request()
        self.write("source.tex", "changed")
        with self.assertRaisesRegex(ValueError, "only its own marker"):
            self.check(self.commit())

    def test_multiple_markers(self):
        self.request()
        self.write(".github/ci-requests/other.json", "{}")
        with self.assertRaisesRegex(ValueError, "only its own marker"):
            self.check(self.commit())

    def test_multi_commit_push(self):
        self.request()
        self.commit()
        self.request(reason="second request")
        with self.assertRaisesRegex(ValueError, "single non-merge commit"):
            self.check(self.commit())

    def test_wrong_checkout(self):
        self.request()
        self.commit()
        with self.assertRaisesRegex(ValueError, "Checkout"):
            self.check(self.base)

    def test_invalid_json(self):
        self.write(self.marker, "{")
        with self.assertRaises(ValueError):
            self.check(self.commit())

    def test_duplicate_field(self):
        self.write(self.marker, '{"scope":"a","scope":"b"}')
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            self.check(self.commit())

    def test_empty_reason(self):
        self.request(reason=" ")
        with self.assertRaisesRegex(ValueError, "Invalid reason"):
            self.check(self.commit())

    def test_wrong_event_sha(self):
        with self.assertRaisesRegex(ValueError, "Invalid event SHA"):
            self.check(self.base, "0" * 40)

    def test_symlink_marker(self):
        (self.root / self.marker).parent.mkdir(parents=True, exist_ok=True)
        (self.root / self.marker).symlink_to("source.tex")
        with self.assertRaisesRegex(ValueError, "ordinary non-executable file"):
            self.check(self.commit())

    def test_deleted_marker(self):
        self.request()
        parent = self.commit()
        (self.root / self.marker).unlink()
        with self.assertRaisesRegex(ValueError, "ordinary non-executable file"):
            self.check(self.commit(), parent)


if __name__ == "__main__":
    unittest.main()
