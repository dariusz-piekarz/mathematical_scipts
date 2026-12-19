#!/usr/bin/env python3
"""Regression tests for the reproducible handoff format."""
from copy import deepcopy
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from audit_resume import make_checkpoint, compare_checkpoint, create, check
from audit_registry_view import FILES, DIMENSIONS, load_snapshot, build_view

class ResumeTests(unittest.TestCase):
    def setUp(self):
        self.p = "chapters/a.tex"
        self.request = {"book": "AA", "chapters": [self.p], "owner": "AA",
                        "plan": "plan.md", "stage": "stabilization",
                        "next_step": "Read the changed proof", "reports": ["report.md"],
                        "dependencies": ["dep.tex"], "blockers": ["CI not verified"]}
        self.blobs = {p: "blob-" + p for p in [self.p, "plan.md", "report.md", "dep.tex",
                     "AGENTS.md", *FILES.values(), "other.tex"]}
        self.rows = [{"path": self.p, "book": "AA", "actual_blob": self.blobs[self.p],
                      "inventory_matches_source": True,
                      **{d: {"recorded_acceptance": True} for d in DIMENSIONS}}]
        self.checkpoint = make_checkpoint("old", self.rows, self.blobs, self.request)

    def test_exact_snapshot_does_not_authorize_write(self):
        result = compare_checkpoint(self.checkpoint, "old", self.rows, self.blobs, self.blobs)
        self.assertFalse(result["requires_reconciliation"])
        self.assertFalse(result["write_authorized"])
        self.assertEqual(result["dependency_coverage"], "unverified")
        self.assertEqual(self.checkpoint["owner_assignment"], "caller_declared_not_locked")

    def test_changed_source_and_dependency(self):
        new = {**self.blobs, self.p: "new", "dep.tex": "changed"}
        rows = deepcopy(self.rows)
        rows[0]["actual_blob"] = "new"
        rows[0]["M"]["recorded_acceptance"] = False
        result = compare_checkpoint(self.checkpoint, "new", rows, self.blobs, new)
        self.assertEqual({x["path"] for x in result["tracked_changes"]}, {self.p, "dep.tex"})
        self.assertEqual(result["chapter_evidence_changes"][0]["dimensions"], ["M"])
        self.assertTrue(result["requires_reconciliation"])

    def test_untracked_changes_not_assumed_safe(self):
        new = {**self.blobs, "other.tex": "changed"}
        result = compare_checkpoint(self.checkpoint, "new", self.rows, self.blobs, new)
        self.assertEqual(result["other_changed_paths"], ["other.tex"])
        self.assertTrue(result["requires_reconciliation"])
        self.assertFalse(result["other_changes_assessed"])

    def test_missing_plan_and_wrong_owner(self):
        with self.assertRaises(ValueError):
            make_checkpoint("old", self.rows, self.blobs, {**self.request, "plan": "absent"})
        with self.assertRaises(ValueError):
            make_checkpoint("old", self.rows, self.blobs, {**self.request, "book": "AT"})

    def test_tampered_blob_rejected(self):
        bad = deepcopy(self.checkpoint)
        bad["tracked_blobs"][self.p] = "fake"
        with self.assertRaises(ValueError):
            compare_checkpoint(bad, "old", self.rows, self.blobs, self.blobs)

    def test_removed_chapter(self):
        new = {k: v for k, v in self.blobs.items() if k != self.p}
        result = compare_checkpoint(self.checkpoint, "new", [], self.blobs, new)
        self.assertEqual(result["chapter_evidence_changes"][0]["reason"], "catalog_owner_or_path_changed")
        self.assertTrue(result["requires_reconciliation"])

    def test_deterministic_generation(self):
        self.assertEqual(self.checkpoint, make_checkpoint("old", self.rows, self.blobs, self.request))

def integration():
    ref = "f0cd1cd2c2092e2d30f0a96d9efbbd547e0f94fb"
    rev, docs, blobs = load_snapshot(ROOT, ref)
    row = next(r for r in build_view(docs, blobs) if r["book"] == "abstract_algebra")
    req = {"book": row["book"], "chapters": [row["path"]], "owner": "test fixture",
           "plan": "docs/pl/PROJEKT_AUDYTOW_PRZYROSTOWYCH.md",
           "stage": "test", "next_step": "test only", "reports": [],
           "dependencies": ["application/backend/label_registry.py"]}
    c = create(ROOT, ref, req)
    same = check(ROOT, ref, c)
    assert not same["requires_reconciliation"]
    current = check(ROOT, "HEAD", c)
    assert current["requires_reconciliation"]
    assert not current["write_authorized"]
    bad = deepcopy(c)
    bad["chapters"][0]["evidence"]["M"]["recorded_acceptance"] = not bad["chapters"][0]["evidence"]["M"]["recorded_acceptance"]
    try:
        check(ROOT, ref, bad)
    except ValueError:
        pass
    else:
        raise AssertionError("altered evidence accepted")
    print(json.dumps({"same_revision": same["revision"], "changed_paths": len(current["other_changed_paths"]),
                      "write_authorized": current["write_authorized"]}))

if __name__ == "__main__":
    if not unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(ResumeTests)).wasSuccessful():
        sys.exit(1)
    if "--integration" in sys.argv:
        integration()
