"""Read-only Lean catalog: integrity, navigation and fail-closed statuses."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sqlite3
from contextlib import closing
import tempfile
import unittest
from unittest.mock import patch

from fastapi import HTTPException
from backend import lean_catalog
from backend import lean_chapter_report


SOURCE = "\\begin{twierdzenie}\\label{t:x}\nPrawa logiczne.\n\\end{twierdzenie}\n"


class LeanCatalogTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "application" / "lean"
        (self.root / "src").mkdir(parents=True)
        (self.root / "src" / "T.lean").write_text(
            "theorem t (p : Prop) : p → p := by intro h; exact h\n",
            encoding="utf-8", newline="\n")
        self.digest = hashlib.sha256(SOURCE.encode("utf-8")).hexdigest()
        self.item = {
            "id": "t", "source_module": "LST-01", "source_label": "t:x",
            "lean_file": "src/T.lean", "lean_theorem": "t",
            "statement_status": "needs_review",
        }
        self.save_manifest()
        self.con = sqlite3.connect(":memory:")
        self.con.row_factory = sqlite3.Row
        self.addCleanup(self.con.close)
        self.con.executescript("""
          CREATE TABLE documents(id TEXT, title TEXT, sha256 TEXT, content TEXT);
          CREATE TABLE entities(id TEXT, document_id TEXT, kind TEXT, title TEXT,
            start_line INTEGER, end_line INTEGER, start_offset INTEGER, end_offset INTEGER);
          CREATE TABLE labels(name TEXT, entity_id TEXT, offset INTEGER);
        """)
        self.con.execute("INSERT INTO documents VALUES(?,?,?,?)",
                         ("LST-01", "Test", self.digest, SOURCE))
        self.con.execute("INSERT INTO entities VALUES(?,?,?,?,?,?,?,?)",
                         ("theorem-one", "LST-01", "theorem", "Test", 1, 3, 0, len(SOURCE)))
        self.con.execute("INSERT INTO labels VALUES(?,?,?)", ("t:x", "theorem-one", SOURCE.index("\\label{")))
        self.con.commit()

    def save_manifest(self):
        (self.root / "manifest.json").write_text(
            json.dumps({"schema_version": 1, "items": [self.item]}),
            encoding="utf-8", newline="\n")

    def test_draft_is_navigable_but_does_not_claim_proof(self):
        result = lean_catalog.list_formalizations(self.con, lean_root=self.root)
        self.assertEqual((result["total"], result["draft"], result["ready"]), (1, 1, 0))
        self.assertFalse(result["proof_status_included"])
        entry = result["items"][0]
        self.assertEqual(entry["source_entity_id"], "theorem-one")
        self.assertEqual(entry["index_status"], "ok")
        self.assertEqual(entry["statement_status"], "needs_review")
        self.assertNotIn("proof_status", entry)
        self.assertFalse(entry["certificate"])

    def test_l142_document_integrity_digest_once_per_module_per_call(self):
        # One read-only catalog invocation already holds a single SQLite
        # document row per module; hashing the same immutable content again
        # for every registered label adds cost without a freshness guarantee.
        # A later invocation MUST recheck the changed index.
        second = dict(self.item, id="t-two")
        (self.root / "manifest.json").write_text(
            json.dumps({"schema_version": 1, "items": [self.item, second]}),
            encoding="utf-8", newline="\n")
        original = hashlib.sha256
        source_bytes = SOURCE.encode("utf-8")
        checks = []

        def count_document_digest(*args, **kwargs):
            if args and args[0] == source_bytes:
                checks.append(True)
            return original(*args, **kwargs)

        with patch.object(lean_catalog.hashlib, "sha256",
                          side_effect=count_document_digest):
            first = lean_catalog.list_formalizations(self.con, lean_root=self.root)
        self.assertEqual(first["draft"], 2)
        self.assertEqual(len(checks), 1)  # one digest, not once per mapping
        self.con.execute("UPDATE documents SET sha256=? WHERE id='LST-01'",
                         ("0" * 64,))
        self.con.commit()
        with patch.object(lean_catalog.hashlib, "sha256",
                          side_effect=count_document_digest):
            changed = lean_catalog.list_formalizations(self.con, lean_root=self.root)
        self.assertEqual(len(checks), 2)  # new request revalidates
        self.assertEqual(changed["stale"], 2)
        self.assertTrue(all(
            item["index_status"] == "corrupt_document"
            and item["statement_status"] == "needs_review"
            for item in changed["items"]))

    def test_l142_distinct_labels_keep_independent_provenance(self):
        # Same chapter digest, different real label owners. Neither a good
        # owner nor a bad owner may be inherited by the other mapping.
        second_source = SOURCE.replace("t:x", "t:y")
        source = SOURCE + second_source
        digest = hashlib.sha256(source.encode("utf-8")).hexdigest()
        tex = self.set_l14_canonical_file()
        tex.write_text(source, encoding="utf-8", newline="\n")
        self.item.update(source_document_sha256=digest,
                         statement_status="approved")
        second = dict(self.item, id="t-two", source_label="t:y")
        self.con.execute("UPDATE documents SET content=?,sha256=?",
                         (source, digest))
        start = len(SOURCE)
        second_offset = start + second_source.index("\\label{")
        self.con.execute("INSERT INTO entities VALUES(?,?,?,?,?,?,?,?)",
                         ("theorem-two", "LST-01", "theorem", "Second",
                          4, 6, start, len(source)))
        self.con.execute("INSERT INTO labels VALUES(?,?,?)",
                         ("t:y", "theorem-two", second_offset))
        self.con.commit()
        original_hash = hashlib.sha256

        def catalog(entries):
            (self.root / "manifest.json").write_text(
                json.dumps({"schema_version": 1, "items": entries}),
                encoding="utf-8", newline="\n")
            document_hashes = []

            def count_hash(*args, **kwargs):
                if args and args[0] == source.encode("utf-8"):
                    document_hashes.append(True)
                return original_hash(*args, **kwargs)

            with patch.object(lean_catalog.hashlib, "sha256",
                              side_effect=count_hash):
                result = lean_catalog.list_formalizations(
                    self.con, lean_root=self.root)
            self.assertEqual(len(document_hashes), 1)
            self.assertFalse(result["proof_status_included"])
            self.assertTrue(all(not item["certificate"] and
                                "proof_status" not in item
                                for item in result["items"]))
            return result, {item["source_label"]: item
                            for item in result["items"]}

        result, items = catalog([self.item, second])
        self.assertEqual((result["ready"], result["stale"]), (2, 0))
        self.assertEqual(items["t:x"]["source_entity_id"], "theorem-one")
        self.assertEqual(items["t:y"]["source_entity_id"], "theorem-two")

        # Corrupt one indexed label without changing the document digest.
        # Exercise both owners and both manifest orders, including a bad
        # owner encountered first. Restore the other label between cases.
        offsets = {"t:x": SOURCE.index("\\label{"), "t:y": second_offset}
        owners = {"t:x": "theorem-one", "t:y": "theorem-two"}
        for bad, good in (("t:x", "t:y"), ("t:y", "t:x")):
            self.con.execute("UPDATE labels SET offset=? WHERE name=?",
                             (offsets[bad] + 1, bad))
            self.con.commit()
            for entries in ([self.item, second], [second, self.item]):
                with self.subTest(bad=bad, first=entries[0]["source_label"]):
                    result, items = catalog(entries)
                    self.assertEqual((result["ready"], result["stale"]),
                                     (1, 1))
                    self.assertEqual(items[good]["index_status"], "ok")
                    self.assertEqual(items[good]["source_entity_id"],
                                     owners[good])
                    self.assertEqual(items[good]["formalization_status"], "ready")
                    self.assertEqual(items[good]["statement_status"], "approved")
                    self.assertEqual(items[bad]["index_status"],
                                     "invalid_label_binding")
                    self.assertIsNone(items[bad]["source_entity_id"])
                    self.assertEqual(items[bad]["formalization_status"], "stale")
                    self.assertEqual(items[bad]["statement_status"], "needs_review")
            self.con.execute("UPDATE labels SET offset=? WHERE name=?",
                             (offsets[bad], bad))
            self.con.commit()
        result, _ = catalog([second, self.item])
        self.assertEqual((result["ready"], result["stale"]), (2, 0))

    def test_pinned_mapping_becomes_stale_on_source_change(self):
        self.item.update(source_document_sha256=self.digest,
                         statement_status="approved")
        self.save_manifest()
        ready = lean_catalog.list_formalizations(self.con, lean_root=self.root)
        self.assertEqual(ready["items"][0]["formalization_status"], "ready")
        self.assertEqual(ready["items"][0]["statement_status"], "approved")
        changed = SOURCE + "% edited\n"
        self.con.execute("UPDATE documents SET content=?,sha256=?",
                         (changed, hashlib.sha256(changed.encode()).hexdigest()))
        self.con.commit()
        stale = lean_catalog.list_formalizations(self.con, lean_root=self.root)
        self.assertEqual(stale["stale"], 1)
        self.assertEqual(stale["items"][0]["statement_status"], "needs_review")

    def test_real_tex_change_without_reindex_invalidates_pinned_status(self):
        tex = Path(self.temp.name) / "chapters" / "pl" / "math" / "01.tex"
        tex.parent.mkdir(parents=True)
        tex.write_text(SOURCE, encoding="utf-8", newline="\n")
        self.item.update(source_document_sha256=self.digest,
                         source_document_path="chapters/pl/math/01.tex",
                         statement_status="approved")
        self.save_manifest()
        self.assertEqual(
            lean_catalog.list_formalizations(self.con, lean_root=self.root)["ready"], 1)
        tex.write_text(SOURCE + "% edit\n", encoding="utf-8", newline="\n")
        self.assertEqual(
            lean_catalog.list_formalizations(self.con, lean_root=self.root)["stale"], 1)

    def test_corrupt_and_ambiguous_index_never_show_current_mapping(self):
        self.con.execute("UPDATE documents SET sha256=?", ("0" * 64,))
        self.con.commit()
        broken = lean_catalog.list_formalizations(self.con, lean_root=self.root)["items"][0]
        self.assertEqual(broken["index_status"], "corrupt_document")
        self.assertIsNone(broken["source_entity_id"])
        self.assertEqual(broken["formalization_status"], "stale")
        self.con.execute("UPDATE documents SET sha256=?", (self.digest,))
        self.con.execute("INSERT INTO entities VALUES(?,?,?,?,?,?,?,?)",
                         ("theorem-two", "LST-01", "theorem", "Other", 1, 3, 0, len(SOURCE)))
        self.con.execute("INSERT INTO labels VALUES(?,?,?)", ("t:x", "theorem-two", 2))
        self.con.commit()
        ambiguous = lean_catalog.list_formalizations(self.con, lean_root=self.root)["items"][0]
        self.assertEqual(ambiguous["index_status"], "ambiguous_label")
        self.assertIsNone(ambiguous["source_entity_id"])
        self.assertEqual(ambiguous["formalization_status"], "stale")

    def test_missing_label_and_document_are_stale(self):
        self.con.execute("DELETE FROM labels")
        self.con.commit()
        unlinked = lean_catalog.list_formalizations(self.con, lean_root=self.root)["items"][0]
        self.assertEqual(unlinked["index_status"], "unlinked_label")
        self.con.execute("DELETE FROM documents")
        self.con.commit()
        missing = lean_catalog.list_formalizations(self.con, lean_root=self.root)["items"][0]
        self.assertEqual(missing["index_status"], "missing_document")
        self.assertEqual(missing["formalization_status"], "stale")

    def test_entry_limit_is_bounded(self):
        with patch.object(lean_catalog, "MAX_ENTRIES", 0):
            with self.assertRaises(HTTPException) as err:
                lean_catalog.list_formalizations(self.con, lean_root=self.root)
        self.assertEqual(err.exception.status_code, 503)


    def set_l14_canonical_file(self):
        tex = Path(self.temp.name) / "chapters" / "pl" / "logic" / "01.tex"
        tex.parent.mkdir(parents=True, exist_ok=True)
        tex.write_text(SOURCE, encoding="utf-8", newline="\n")
        self.item["source_document_path"] = "chapters/pl/logic/01.tex"
        return tex

    def test_l143_chapter_report_scopes_catalog_work(self):
        self.item.update(source_document_sha256=self.digest,
                         statement_status="approved")
        self.set_l14_canonical_file()
        other_source = SOURCE.replace("t:x", "t:y")
        other_digest = hashlib.sha256(other_source.encode("utf-8")).hexdigest()
        other_path = "chapters/pl/logic/02.tex"
        (Path(self.temp.name) / other_path).write_text(other_source, encoding="utf-8", newline="\n")
        other = dict(self.item, id="t-other", source_module="LST-02",
                     source_label="t:y", source_document_sha256=other_digest,
                     source_document_path=other_path)
        (self.root / "manifest.json").write_text(
            json.dumps({"schema_version": 1, "items": [other, self.item]}),
            encoding="utf-8", newline="\n")
        self.con.execute("INSERT INTO documents VALUES(?,?,?,?)",
                         ("LST-02", "Other", other_digest, other_source))
        self.con.execute("INSERT INTO entities VALUES(?,?,?,?,?,?,?,?)",
                         ("theorem-other", "LST-02", "theorem", "Other",
                          1, 3, 0, len(other_source)))
        self.con.execute("INSERT INTO labels VALUES(?,?,?)",
                         ("t:y", "theorem-other", other_source.index("\\label{")))
        self.con.commit()

        provenance = lean_catalog.lean_source_provenance
        with patch.object(provenance, "owner_status",
                          wraps=provenance.owner_status) as owners, \
             patch.object(lean_catalog.lean, "_source_file_current",
                          wraps=lean_catalog.lean._source_file_current) as files:
            report = lean_chapter_report.chapter_report(
                self.con, "LST-01", lean_root=self.root)
        self.assertEqual((report["total"], report["ready"]), (1, 1))
        self.assertEqual(report["items"][0]["source_entity_id"], "theorem-one")
        self.assertFalse(report["certificate"])
        # Preserve all three target owner checks and two physical TeX checks.
        # No work on the unrelated chapter should be necessary.
        self.assertEqual([call.args[1] for call in owners.call_args_list],
                         ["LST-01"] * 3)
        self.assertEqual([call.args[0]["source_module"] for call in files.call_args_list],
                         ["LST-01"] * 2)

        # The public unfiltered catalogue still covers the entire registry.
        full = lean_catalog.list_formalizations(self.con, lean_root=self.root)
        self.assertEqual((full["total"], full["ready"]), (2, 2))
        self.assertEqual(report["items"], [item for item in full["items"]
                                           if item["source_module"] == "LST-01"])

        # Global manifest limit and global label conflicts still apply.
        with patch.object(lean_catalog, "MAX_ENTRIES", 1):
            with self.assertRaises(HTTPException) as err:
                lean_chapter_report.chapter_report(self.con, "LST-01",
                                                   lean_root=self.root)
            self.assertEqual(err.exception.status_code, 503)
        self.con.execute("CREATE TABLE label_conflicts(name TEXT)")
        self.con.execute("INSERT INTO label_conflicts VALUES(?)", ("t:x",))
        self.con.commit()
        conflict = lean_chapter_report.chapter_report(
            self.con, "LST-01", lean_root=self.root)
        self.assertEqual((conflict["ready"], conflict["stale"]), (0, 1))
        self.assertEqual(conflict["items"][0]["index_status"], "ambiguous_label")
        self.assertFalse(conflict["certificate"])

    def test_l143_benchmark_compares_real_reports(self):
        from scripts.benchmark_lean_chapter_report import benchmark

        self.set_l14_canonical_file()
        self.item.update(source_document_sha256=self.digest,
                         statement_status="approved")
        self.save_manifest()
        db = Path(self.temp.name) / "benchmark.db"
        with closing(sqlite3.connect(db)) as target, target:
            self.con.backup(target)
        result = benchmark(db, lean_root=self.root, samples=2)
        self.assertFalse(result["certificate"])
        self.assertEqual(result["registry_entries"], 1)
        self.assertEqual(result["indexed_chapters"], 1)
        row = result["results"][0]
        self.assertTrue(row["reports_equal"])
        self.assertEqual(row["ready"], 1)
        self.assertEqual(row["operation_counts"]["scoped"]["owner_checks"], 3)
        self.assertEqual(row["operation_counts"]["scoped"]["canonical_checks"], 2)
        self.assertEqual(len(row["samples_seconds"]["legacy"]), 2)
        self.assertEqual(len(row["samples_seconds"]["scoped"]), 2)
        with self.assertRaises(ValueError):
            benchmark(db, lean_root=self.root, samples=0)

    def test_l14_chapter_report_ready_is_not_compilation(self):
        self.item.update(source_document_sha256=self.digest,
                         statement_status="approved")
        self.set_l14_canonical_file()
        self.save_manifest()
        data = lean_chapter_report.chapter_report(self.con, "LST-01", lean_root=self.root)
        self.assertEqual(data["report_schema_version"], 1)
        self.assertEqual((data["total"], data["ready"], data["draft"],
                          data["stale"], data["statement_approved"]), (1, 1, 0, 0, 1))
        self.assertEqual(data["source_document_sha256"], self.digest)
        self.assertEqual(data["scope"], "manifest_and_index_only")
        self.assertFalse(data["run_history_checked"])
        self.assertFalse(data["dependency_fingerprint_checked"])
        self.assertFalse(data["proof_status_included"])
        self.assertFalse(data["certificate"])
        self.assertNotIn("proof_status", data["items"][0])

    def test_l14_chapter_report_fails_closed_on_corrupt_index(self):
        self.item.update(source_document_sha256=self.digest,
                         statement_status="approved")
        self.save_manifest()
        self.con.execute("UPDATE documents SET sha256=?", ("0" * 64,))
        self.con.commit()
        data = lean_chapter_report.chapter_report(self.con, "LST-01", lean_root=self.root)
        self.assertEqual(data["source_index_status"], "corrupt_document")
        self.assertIsNone(data["source_document_sha256"])
        self.assertEqual((data["ready"], data["stale"], data["statement_approved"]),
                         (0, 1, 0))
        self.assertEqual(data["items"][0]["statement_status"], "needs_review")
        self.assertFalse(data["certificate"])

    def test_l14_chapter_report_never_runs_fingerprint_or_history(self):
        from backend import lean_results
        with patch.object(lean_results, "fingerprint",
                          side_effect=AssertionError("Not a report dependency")), \
             patch.object(lean_results, "last_run",
                          side_effect=AssertionError("Not a report dependency")):
            data = lean_chapter_report.chapter_report(self.con, "LST-01",
                                                      lean_root=self.root)
        self.assertEqual(data["draft"], 1)
        self.assertFalse(data["run_history_checked"])

    def test_l14_chapter_report_rejects_unknown_and_unsafe_module(self):
        with self.assertRaises(HTTPException) as missing:
            lean_chapter_report.chapter_report(self.con, "LA-09",
                                               lean_root=self.root)
        self.assertEqual(missing.exception.status_code, 404)
        with self.assertRaises(HTTPException) as malformed:
            lean_chapter_report.chapter_report(self.con, "../LST-01",
                                               lean_root=self.root)
        self.assertEqual(malformed.exception.status_code, 400)

    def test_l14_chapter_report_empty_registered_module(self):
        source = "No registered Lean mapping."
        digest = hashlib.sha256(source.encode("utf-8")).hexdigest()
        self.con.execute("INSERT INTO documents VALUES(?,?,?,?)",
                         ("LST-02", "Second", digest, source))
        self.con.commit()
        data = lean_chapter_report.chapter_report(self.con, "LST-02",
                                                  lean_root=self.root)
        self.assertEqual((data["total"], data["ready"], data["draft"], data["stale"]),
                         (0, 0, 0, 0))
        self.assertEqual(data["source_index_status"], "ok")
        self.assertFalse(data["certificate"])


    def test_l14_chapter_report_does_not_leak_future_cached_fields(self):
        current = lean_catalog.list_formalizations(self.con, lean_root=self.root)
        malicious = dict(current["items"][0], proof_status="compiled",
                         last_run_log="untrusted", certificate=True)
        with patch.object(lean_chapter_report.lean_catalog, "list_formalizations",
                          return_value={"items": [malicious]}):
            data = lean_chapter_report.chapter_report(self.con, "LST-01",
                                                      lean_root=self.root)
        self.assertEqual(data["total"], 1)
        self.assertNotIn("proof_status", data["items"][0])
        self.assertNotIn("last_run_log", data["items"][0])
        self.assertFalse(data["items"][0]["certificate"])
        self.assertFalse(data["proof_status_included"])


    def test_l14_chapter_report_does_not_join_two_sqlite_generations(self):
        self.item.update(source_document_sha256=self.digest,
                         statement_status="approved")
        self.set_l14_canonical_file()
        self.save_manifest()
        initial = lean_catalog.list_formalizations(self.con, lean_root=self.root)
        self.assertEqual(initial["ready"], 1)
        next_content = SOURCE + "% new index generation\\n"
        next_digest = hashlib.sha256(next_content.encode("utf-8")).hexdigest()

        def change_generation(*args, **kwargs):
            # Simulate an atomic index update after the report's first SELECT.
            self.con.execute("UPDATE documents SET content=?,sha256=? WHERE id=?",
                             (next_content, next_digest, "LST-01"))
            self.con.commit()
            # Adversarially return a formerly approved catalogue snapshot.
            return initial

        with patch.object(lean_chapter_report.lean_catalog,
                          "list_formalizations", side_effect=change_generation):
            result = lean_chapter_report.chapter_report(self.con, "LST-01",
                                                        lean_root=self.root)
        self.assertEqual(result["source_index_status"], "changed_during_report")
        self.assertIsNone(result["source_document_sha256"])
        self.assertEqual((result["ready"], result["stale"],
                          result["statement_approved"]), (0, 1, 0))
        self.assertEqual(result["items"][0]["index_status"],
                         "changed_during_report")
        self.assertEqual(result["items"][0]["statement_status"], "needs_review")
        self.assertFalse(result["certificate"])


    def test_l14_pinned_approved_without_canonical_path_is_not_ready(self):
        self.item.update(source_document_sha256=self.digest,
                         statement_status="approved")
        self.save_manifest()
        # The older catalogue by itself says ready, since no physical TeX
        # path was supplied. The stricter chapter report must not.
        self.assertEqual(
            lean_catalog.list_formalizations(self.con, lean_root=self.root)["ready"], 1)
        data = lean_chapter_report.chapter_report(self.con, "LST-01",
                                                  lean_root=self.root)
        self.assertEqual(data["source_index_status"], "ok")
        self.assertEqual((data["ready"], data["stale"],
                          data["statement_approved"]), (0, 1, 0))
        self.assertEqual(data["items"][0]["index_status"],
                         "unverifiable_canonical_source")
        self.assertEqual(data["items"][0]["statement_status"], "needs_review")
        self.assertFalse(data["certificate"])

    def test_l14_tex_changed_after_catalog_downgrades_ready(self):
        self.item.update(source_document_sha256=self.digest,
                         statement_status="approved")
        tex = self.set_l14_canonical_file()
        self.save_manifest()
        original = lean_catalog.list_formalizations

        def change_source_after_catalog(*args, **kwargs):
            catalogue = original(*args, **kwargs)
            self.assertEqual(catalogue["ready"], 1)
            tex.write_text(SOURCE + "% changed on disk\\n", encoding="utf-8", newline="\n")
            return catalogue

        with patch.object(lean_chapter_report.lean_catalog,
                          "list_formalizations",
                          side_effect=change_source_after_catalog):
            data = lean_chapter_report.chapter_report(self.con, "LST-01",
                                                      lean_root=self.root)
        self.assertEqual((data["ready"], data["stale"],
                          data["statement_approved"]), (0, 1, 0))
        self.assertEqual(data["items"][0]["index_status"],
                         "unverifiable_canonical_source")
        self.assertFalse(data["certificate"])


    def test_l14_draft_with_unchanged_canonical_tex_stays_draft(self):
        # An unapproved mapping with a real canonical source is still a
        # valid draft; a provenance check must not silently grant approval.
        self.set_l14_canonical_file()
        self.save_manifest()
        data = lean_chapter_report.chapter_report(self.con, "LST-01",
                                                  lean_root=self.root)
        self.assertEqual((data["ready"], data["draft"], data["stale"],
                          data["statement_approved"]), (0, 1, 0, 0))
        entry = data["items"][0]
        self.assertEqual(entry["index_status"], "ok")
        self.assertEqual(entry["formalization_status"], "draft")
        self.assertEqual(entry["statement_status"], "needs_review")
        self.assertFalse(entry["certificate"])
        self.assertFalse(data["certificate"])

    def test_l14_draft_tex_changed_after_catalog_downgrades_draft(self):
        # A draft is navigable, but must not remain current if its actual
        # canonical TeX changes after catalogue construction.
        tex = self.set_l14_canonical_file()
        self.save_manifest()
        original = lean_catalog.list_formalizations

        def change_draft_source_after_catalog(*args, **kwargs):
            catalogue = original(*args, **kwargs)
            self.assertEqual((catalogue["draft"], catalogue["stale"]), (1, 0))
            self.assertEqual(catalogue["items"][0]["statement_status"],
                             "needs_review")
            tex.write_text(SOURCE + "% altered after catalogue\n", encoding="utf-8", newline="\n")
            return catalogue

        with patch.object(lean_chapter_report.lean_catalog,
                          "list_formalizations",
                          side_effect=change_draft_source_after_catalog):
            data = lean_chapter_report.chapter_report(self.con, "LST-01",
                                                      lean_root=self.root)
        self.assertEqual((data["ready"], data["draft"], data["stale"],
                          data["statement_approved"]), (0, 0, 1, 0))
        self.assertEqual(data["items"][0]["index_status"],
                         "unverifiable_canonical_source")
        self.assertEqual(data["items"][0]["formalization_status"], "stale")
        self.assertEqual(data["items"][0]["statement_status"], "needs_review")
        self.assertFalse(data["certificate"])

    def test_l14_manifest_approval_revoked_after_catalog_is_stale(self):
        self.item.update(source_document_sha256=self.digest,
                         statement_status="approved")
        self.set_l14_canonical_file()
        self.save_manifest()
        real_catalog = lean_catalog.list_formalizations

        def revoke_approval(*args, **kwargs):
            catalog = real_catalog(*args, **kwargs)
            self.assertEqual(catalog["ready"], 1)
            self.item["statement_status"] = "needs_review"
            self.save_manifest()
            return catalog

        with patch.object(lean_chapter_report.lean_catalog,
                          "list_formalizations", side_effect=revoke_approval):
            data = lean_chapter_report.chapter_report(
                self.con, "LST-01", lean_root=self.root)
        self.assertEqual((data["ready"], data["stale"],
                          data["statement_approved"]), (0, 1, 0))
        self.assertEqual(data["items"][0]["index_status"],
                         "changed_manifest_during_report")
        self.assertEqual(data["items"][0]["statement_status"], "needs_review")
        self.assertFalse(data["certificate"])

    def test_l14_manifest_addition_after_catalog_is_not_silently_omitted(self):
        self.item.update(source_document_sha256=self.digest,
                         statement_status="approved")
        self.set_l14_canonical_file()
        self.save_manifest()
        real_catalog = lean_catalog.list_formalizations

        def register_another(*args, **kwargs):
            catalog = real_catalog(*args, **kwargs)
            added = dict(self.item, id="t-two")
            (self.root / "manifest.json").write_text(
                json.dumps({"schema_version": 1, "items": [self.item, added]}),
                encoding="utf-8", newline="\n")
            return catalog

        with patch.object(lean_chapter_report.lean_catalog,
                          "list_formalizations", side_effect=register_another):
            data = lean_chapter_report.chapter_report(
                self.con, "LST-01", lean_root=self.root)
        self.assertEqual((data["ready"], data["stale"],
                          data["statement_approved"]), (0, 1, 0))
        self.assertEqual(data["items"][0]["index_status"],
                         "changed_manifest_during_report")
        self.assertFalse(data["certificate"])

    def test_l14_relocated_label_after_catalog_downgrades_ready(self):
        self.item.update(source_document_sha256=self.digest,
                         statement_status="approved")
        self.set_l14_canonical_file()
        self.save_manifest()
        real_catalog = lean_catalog.list_formalizations

        def remove_owner(*args, **kwargs):
            catalog = real_catalog(*args, **kwargs)
            self.assertEqual(catalog["ready"], 1)
            self.con.execute("DELETE FROM labels")
            self.con.commit()
            return catalog

        with patch.object(lean_chapter_report.lean_catalog,
                          "list_formalizations", side_effect=remove_owner):
            data = lean_chapter_report.chapter_report(
                self.con, "LST-01", lean_root=self.root)
        self.assertEqual(data["source_index_status"], "ok")
        self.assertEqual((data["ready"], data["stale"],
                          data["statement_approved"]), (0, 1, 0))
        self.assertEqual(data["items"][0]["index_status"], "changed_index_binding")
        self.assertEqual(data["items"][0]["statement_status"], "needs_review")
        self.assertFalse(data["certificate"])


    def test_l14_same_owner_changed_title_downgrades_ready(self):
        self.item.update(source_document_sha256=self.digest,
                         statement_status="approved")
        self.set_l14_canonical_file()
        self.save_manifest()
        real_catalog = lean_catalog.list_formalizations

        def alter_indexed_title(*args, **kwargs):
            catalog = real_catalog(*args, **kwargs)
            self.assertEqual(catalog["ready"], 1)
            self.con.execute(
                "UPDATE entities SET title=? WHERE id=?",
                ("Changed metadata", "theorem-one"))
            self.con.commit()
            # The owner ID and source-document SHA have not changed.
            self.assertEqual(
                real_catalog(
                    self.con, lean_root=self.root)["ready"], 1)
            return catalog

        with patch.object(lean_chapter_report.lean_catalog,
                          "list_formalizations", side_effect=alter_indexed_title):
            data = lean_chapter_report.chapter_report(
                self.con, "LST-01", lean_root=self.root)
        self.assertEqual(data["source_index_status"], "ok")
        self.assertEqual((data["ready"], data["stale"],
                          data["statement_approved"]), (0, 1, 0))
        self.assertEqual(data["items"][0]["index_status"], "changed_index_binding")
        self.assertEqual(data["items"][0]["statement_status"], "needs_review")
        self.assertFalse(data["certificate"])

    def test_l14_same_owner_changed_span_downgrades_ready(self):
        self.item.update(source_document_sha256=self.digest,
                         statement_status="approved")
        self.set_l14_canonical_file()
        self.save_manifest()
        real_catalog = lean_catalog.list_formalizations

        def alter_indexed_span(*args, **kwargs):
            catalog = real_catalog(*args, **kwargs)
            self.assertEqual(catalog["ready"], 1)
            self.con.execute(
                "UPDATE entities SET end_offset=? WHERE id=?",
                (len(SOURCE) - 1, "theorem-one"))
            self.con.commit()
            self.assertEqual(
                real_catalog(
                    self.con, lean_root=self.root)["ready"], 1)
            return catalog

        with patch.object(lean_chapter_report.lean_catalog,
                          "list_formalizations", side_effect=alter_indexed_span):
            data = lean_chapter_report.chapter_report(
                self.con, "LST-01", lean_root=self.root)
        self.assertEqual((data["ready"], data["stale"],
                          data["statement_approved"]), (0, 1, 0))
        self.assertEqual(data["items"][0]["index_status"], "changed_index_binding")
        self.assertFalse(data["certificate"])

    def test_l14_canonical_path_swapped_after_catalog_is_stale(self):
        self.item.update(source_document_sha256=self.digest,
                         statement_status="approved")
        original_tex = self.set_l14_canonical_file()
        self.save_manifest()
        replacement = original_tex.with_name("02.tex")
        replacement.write_text(SOURCE, encoding="utf-8", newline="\n")
        real_catalog = lean_catalog.list_formalizations

        def swap_path(*args, **kwargs):
            catalog = real_catalog(*args, **kwargs)
            self.assertEqual(catalog["ready"], 1)
            self.item["source_document_path"] = "chapters/pl/logic/02.tex"
            self.save_manifest()
            self.assertEqual(
                real_catalog(
                    self.con, lean_root=self.root)["ready"], 1)
            return catalog

        with patch.object(lean_chapter_report.lean_catalog,
                          "list_formalizations", side_effect=swap_path):
            data = lean_chapter_report.chapter_report(
                self.con, "LST-01", lean_root=self.root)
        self.assertEqual((data["ready"], data["stale"],
                          data["statement_approved"]), (0, 1, 0))
        self.assertEqual(data["items"][0]["index_status"],
                         "changed_manifest_during_report")
        self.assertFalse(data["certificate"])


if __name__ == "__main__":
    unittest.main()
