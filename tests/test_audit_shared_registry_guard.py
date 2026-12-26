#!/usr/bin/env python3
"""Regression tests for scoped canonical registry changes."""
from copy import deepcopy
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from audit_shared_registry_guard import inspect_document
from audit_registry_view import FILES

class RegistryGuardTests(unittest.TestCase):
    def setUp(self):
        self.p, self.q, self.r = "a.tex", "b.tex", "c.tex"
        self.assignment = {"book": "AA", "chapters": [self.p], "new_chapters": [self.r]}
        self.base = {"schema_version": 1, "scope": "global", "books": [
            {"id": "AA", "chapters": [{"path": self.p, "status": "unknown"},
                                     {"path": self.q, "status": "verified"}]},
            {"id": "AT", "chapters": [{"path": "at.tex", "status": "E3"}]}]}
        self.path = FILES["registry"]

    def check(self, after):
        return inspect_document(self.path, self.base, after, self.assignment)

    def test_scoped_update(self):
        a = deepcopy(self.base)
        a["books"][0]["chapters"][0]["status"] = "in_progress"
        self.assertEqual(self.check(a), [])

    def test_foreign_book(self):
        a = deepcopy(self.base)
        a["books"][1]["chapters"][0]["status"] = "unknown"
        self.assertEqual(self.check(a)[0]["reason"], "foreign_book_changed")

    def test_unassigned_chapter(self):
        a = deepcopy(self.base)
        a["books"][0]["chapters"][1]["status"] = "unknown"
        self.assertEqual(self.check(a)[0]["reason"], "unassigned_chapter_entry_changed")

    def test_global_metadata(self):
        a = deepcopy(self.base)
        a["scope"] = "changed"
        self.assertEqual(self.check(a)[0]["reason"], "global_metadata_requires_central_reconciliation")

    def test_reserved_new_chapter(self):
        a = deepcopy(self.base)
        a["books"][0]["chapters"].append({"path": self.r, "status": "unknown"})
        self.assertEqual(self.check(a), [])
        a["books"][0]["chapters"][-1]["path"] = "unreserved.tex"
        self.assertEqual(self.check(a)[0]["reason"], "unreserved_new_chapter_entry")

    def test_reorder_and_deletion(self):
        a = deepcopy(self.base)
        a["books"][0]["chapters"].reverse()
        self.assertTrue(self.check(a))
        a["books"][0]["chapters"].pop()
        self.assertTrue(self.check(a))

    def test_duplicate_path(self):
        a = deepcopy(self.base)
        a["books"][0]["chapters"].append(a["books"][0]["chapters"][0])
        with self.assertRaises(ValueError):
            self.check(a)

    def test_all_registry_formats(self):
        for name, path in FILES.items():
            a = deepcopy(self.base)
            if name == "catalog":
                for b in a["books"]:
                    b["chapters"] = [c["path"] for c in b["chapters"]]
            self.assertEqual(inspect_document(path, a, deepcopy(a), self.assignment), [])
            b = deepcopy(a)
            if name == "catalog":
                b["books"][1]["chapters"].append("foreign.tex")
            else:
                b["books"][1]["chapters"][0]["status"] = "changed"
            self.assertTrue(inspect_document(path, a, b, self.assignment))

if __name__ == "__main__":
    unittest.main(verbosity=2)
