"""Pilot preparation must retain exact sources and reject stale identities."""
import hashlib
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

from fastapi import HTTPException
from scripts import prepare_local_lean_pilot as pilot

SOURCE = "\\begin{twierdzenie}\\label{thm:pilot}\nDla każdego p, p implikuje p.\n\\end{twierdzenie}\n"


class LocalPilotPreparationTests(unittest.TestCase):
    def test_selected_model_metadata_passes_validation_without_authority(self):
        from backend import lean_local_manifest, lean_local_runtime
        directory = Path(__file__).resolve().parents[1] / "config/local_lean_pilot"
        profile = (directory / "qwen25-coder7b.profile.json").read_bytes()
        raw = (directory / "qwen25-coder7b.manifest.json").read_bytes()
        result = lean_local_manifest.validate_manifest(
            profile, raw,
            expected_manifest_sha256="dae161e27b0e90dd1856c8bb3209201fd6736d8eb66298e75ed87571486f4364")
        self.assertEqual(lean_local_runtime.validate_profile(profile)["status"], "profile_validated")
        self.assertEqual(result["status"], "manifest_validated")
        for key in ("runtime_verified", "model_verified", "license_verified", "limits_enforced",
                    "offline_verified", "available", "model_called", "execution_allowed", "certificate"):
            self.assertIs(result[key], False)

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        directory = self.root / "chapters/pl/logic_and_set_theory"
        directory.mkdir(parents=True)
        self.path = directory / "01-fixture.tex"
        self.path.write_bytes(SOURCE.replace("\n", "\r\n").encode("utf-8"))
        self.con = sqlite3.connect(":memory:")
        self.addCleanup(self.con.close)
        self.con.row_factory = sqlite3.Row
        self.con.executescript("""
            CREATE TABLE documents(id TEXT, title TEXT, sha256 TEXT, content TEXT);
            CREATE TABLE entities(id TEXT, document_id TEXT, kind TEXT, title TEXT,
                start_line INTEGER, end_line INTEGER, start_offset INTEGER, end_offset INTEGER);
            CREATE TABLE labels(name TEXT, entity_id TEXT, offset INTEGER);
            CREATE TABLE label_conflicts(name TEXT);
        """)
        self.con.execute("INSERT INTO documents VALUES(?,?,?,?)",
                         ("LST-01", "Pilot", hashlib.sha256(SOURCE.encode()).hexdigest(), SOURCE))
        self.con.execute("INSERT INTO entities VALUES(?,?,?,?,?,?,?,?)",
                         ("e1", "LST-01", "theorem", "Pilot", 1, 3, 0, len(SOURCE)))
        self.con.execute("INSERT INTO labels VALUES(?,?,?)",
                         ("thm:pilot", "e1", SOURCE.index(r"\label{")))

    def prepare(self):
        return pilot.prepare_case(self.con, self.root, "LST-01", "thm:pilot")

    def test_exact_snapshot_and_distinct_physical_byte_hash(self):
        before = self.con.total_changes
        item, context = self.prepare()
        self.assertEqual(item["source_latex"], SOURCE)
        self.assertEqual(context["content"], SOURCE)
        self.assertEqual(context["canonical_file_sha256"], hashlib.sha256(self.path.read_bytes()).hexdigest())
        self.assertNotEqual(context["canonical_file_sha256"], context["indexed_document_sha256"])
        with patch.object(pilot, "CASES", (("LST-01", "thm:pilot"),)):
            pack = pilot.build_pack(self.con, self.root)
        self.assertEqual(pack["status"], "prepared_only")
        for key in ("model_called", "execution_allowed", "external_transfer_allowed", "certificate"):
            self.assertIs(pack[key], False)
        self.assertEqual(self.con.total_changes, before)

    def test_changed_canonical_source_is_rejected(self):
        self.path.write_text(SOURCE + "% Changed source\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "index differs"):
            self.prepare()

    def test_invalid_indexed_digest_is_rejected(self):
        self.con.execute("UPDATE documents SET sha256=?", ("0" * 64,))
        with self.assertRaises(HTTPException):
            self.prepare()

    def test_ambiguous_label_is_rejected(self):
        self.con.execute("INSERT INTO labels SELECT * FROM labels")
        with self.assertRaisesRegex(ValueError, "ambiguous"):
            self.prepare()

    def test_corrupted_entity_range_is_rejected(self):
        self.con.execute("UPDATE entities SET start_line=2")
        with self.assertRaises(HTTPException):
            self.prepare()

    def test_missing_and_oversized_canonical_sources_are_rejected(self):
        self.path.unlink()
        with self.assertRaisesRegex(ValueError, "missing"):
            self.prepare()
        self.path.write_bytes(b"x" * (pilot.MAX_CHAPTER_BYTES + 1))
        with self.assertRaisesRegex(ValueError, "read limit"):
            self.prepare()


if __name__ == "__main__":
    unittest.main()
