#!/usr/bin/env python3
"""Regression tests for the read-only audit evidence view."""
import copy
import json
from pathlib import Path
import subprocess
import tempfile
import unittest

from audit_registry_view import FILES, build_view, load_snapshot, summarize, unique_object


P = "chapters/pl/sample/01.tex"


def fixture():
    def doc(row):
        return {"schema_version": 1, "books": [
            {"id": "sample", "chapters": [row]}]}
    return {
        "catalog": doc(P),
        "registry": doc({"path": P, "M": "unknown", "E": "linked",
                         "CI": {"status": "pass", "reviewed_blob": "old"},
                         "PDF": "unknown"}),
        "M": doc({"path": P, "detail_status": "verified",
                  "reviewed_blob": "new", "history": [{"status": "old"}]}),
        "E": doc({"path": P, "status": "E3", "reviewed_blob": "old"}),
        "inventory": doc({"path": P, "blob": "old"}),
    }


class AuditRegistryViewTest(unittest.TestCase):
    def test_distinguishes_evidence_from_current_blob(self):
        docs = fixture()
        before = copy.deepcopy(docs)
        rows = build_view(docs, {P: "new"})
        row, = rows
        self.assertEqual(row["M"]["source_blob_state"], "same_blob")
        self.assertEqual(row["E"]["source_blob_state"], "different_blob")
        self.assertEqual(row["CI"]["source_blob_state"], "different_blob")
        self.assertEqual(row["PDF"]["source_blob_state"], "no_reviewed_blob")
        self.assertFalse(row["M"]["dependency_evidence_revalidated"])
        self.assertEqual(row["registry_links"]["M"], "unknown")
        self.assertEqual(row["M"]["raw_evidence"]["history"], [{"status": "old"}])
        self.assertEqual(docs, before)
        result = summarize(rows)
        self.assertEqual(result["inventory_blob_mismatches"], 1)
        self.assertEqual(result["unknown_link_with_accepted_same_blob"]["M"], 1)
        self.assertEqual(result["both_M_E_recorded_accepted_without_both_technical_pass"], 1)

    def test_matching_unaccepted_status_is_not_promoted(self):
        docs = fixture()
        e = docs["E"]["books"][0]["chapters"][0]
        e.update(status="E2", reviewed_blob="new")
        row, = build_view(docs, {P: "new"})
        self.assertEqual(row["E"]["source_blob_state"], "same_blob")
        self.assertFalse(row["E"]["recorded_acceptance"])

    def test_missing_entry_rejected(self):
        docs = fixture()
        docs["M"]["books"][0]["chapters"] = []
        with self.assertRaisesRegex(ValueError, "coverage mismatch"):
            build_view(docs, {P: "new"})

    def test_duplicate_path_rejected(self):
        docs = fixture()
        docs["catalog"]["books"][0]["chapters"].append(P)
        with self.assertRaisesRegex(ValueError, "duplicate chapter path"):
            build_view(docs, {P: "new"})

    def test_wrong_owner_rejected(self):
        docs = fixture()
        docs["E"]["books"][0]["id"] = "other"
        with self.assertRaisesRegex(ValueError, "wrong_owner"):
            build_view(docs, {P: "new"})

    def test_missing_source_rejected(self):
        with self.assertRaisesRegex(ValueError, "source absent"):
            build_view(fixture(), {})

    def test_unknown_schema_rejected(self):
        docs = fixture()
        docs["inventory"]["schema_version"] = 2
        with self.assertRaisesRegex(ValueError, "unsupported schema_version"):
            build_view(docs, {P: "new"})

    def test_duplicate_json_keys_rejected(self):
        with self.assertRaisesRegex(ValueError, "duplicate JSON key"):
            json.loads('{"a": 1, "a": 2}', object_pairs_hook=unique_object)

    def test_snapshot_uses_committed_not_worktree_content(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            def run(*args):
                return subprocess.check_output(
                    ["git", "-C", tmp, *args], stderr=subprocess.DEVNULL
                ).decode().strip()
            run("init")
            run("config", "user.name", "Registry Test")
            run("config", "user.email", "test@example.invalid")
            for key, path in FILES.items():
                target = root / path
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(json.dumps(fixture()[key]), encoding="utf-8")
            source = root / P
            source.parent.mkdir(parents=True)
            source.write_text("original", encoding="utf-8")
            run("add", ".")
            run("commit", "-m", "fixture")
            initial = run("rev-parse", "HEAD")
            sha = run("rev-parse", "HEAD:" + P)
            source.write_text("changed", encoding="utf-8")
            (root / FILES["E"]).write_text("invalid JSON", encoding="utf-8")
            rev, docs, blobs = load_snapshot(root, initial)
            self.assertEqual(rev, initial)
            self.assertEqual(blobs[P], sha)
            self.assertEqual(docs, fixture())
            self.assertEqual(len(build_view(docs, blobs)), 1)


if __name__ == "__main__":
    unittest.main()
