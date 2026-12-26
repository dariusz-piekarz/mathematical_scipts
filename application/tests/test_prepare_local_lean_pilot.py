"""Pilot preparation must retain exact sources and reject stale identities."""
import hashlib
import json
from contextlib import closing
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

from fastapi import HTTPException
from scripts import prepare_local_lean_pilot as pilot
from scripts import prepare_local_lean_request as request_builder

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

    def request(self, ranges=None, **overrides):
        _, context = self.prepare()
        options = dict(module="LST-01", label="thm:pilot",
                       expected_document_sha256=context["indexed_document_sha256"],
                       expected_file_sha256=context["canonical_file_sha256"],
                       context_ranges=[] if ranges is None else ranges)
        options.update(overrides)
        with patch.object(pilot, "CASES", (("LST-01", "thm:pilot"),)):
            return request_builder.prepare_request(self.con, self.root, **options)

    def append_context(self, extra):
        text = SOURCE + extra
        self.path.write_bytes(text.encode("utf-8"))
        self.con.execute("UPDATE documents SET content=?,sha256=?",
                         (text, hashlib.sha256(text.encode("utf-8")).hexdigest()))

    def test_request_preserves_complete_source_and_exact_context_without_authority(self):
        extra = "Założenie żółte\u2028w tym samym wierszu.\nOstatni wiersz bez LF"
        self.append_context(extra)
        before = self.con.total_changes
        with patch("socket.socket") as network, patch("subprocess.Popen") as process:
            result = self.request([[4, 5]])
        network.assert_not_called()
        process.assert_not_called()
        payload = json.loads(result["input"])
        self.assertEqual(payload["source"]["source_latex"], SOURCE)
        self.assertEqual(payload["context"], [{"start_line": 4, "end_line": 5, "content": extra}])
        self.assertEqual(result["input_bytes"], len(result["input"].encode("utf-8")))
        self.assertEqual(result["input_sha256"], hashlib.sha256(result["input"].encode("utf-8")).hexdigest())
        self.assertEqual(result["semantic_review"], "required")
        for key in ("execution_allowed", "model_called", "external_transfer_allowed", "certificate"):
            self.assertIs(result[key], False)
        self.assertEqual(before, self.con.total_changes)

    def test_request_rejects_stale_document_and_physical_file_selection(self):
        for key in ("expected_document_sha256", "expected_file_sha256"):
            with self.subTest(key=key), self.assertRaisesRegex(ValueError, "changed"):
                self.request(**{key: "0" * 64})

    def test_request_ranges_reject_overlap_invalid_coordinates_and_coercion(self):
        self.append_context("Kontekst\nKoniec\n")
        for ranges in (None, (), [[True, 5]], [[4.0, 5]], [[4]], [[4, 5, 6]],
                       [[0, 1]], [[5, 4]], [[4, 6]], [[1, 3]], [[3, 4]],
                       [[4, 5], [5, 5]], [[5, 5], [4, 4]], [[4, 4]] * 17):
            with self.subTest(ranges=ranges), patch.object(pilot, "CASES", (("LST-01", "thm:pilot"),)):
                _, context = self.prepare()
                with self.assertRaises(ValueError):
                    request_builder.prepare_request(
                        self.con, self.root, module="LST-01", label="thm:pilot",
                        expected_document_sha256=context["indexed_document_sha256"],
                        expected_file_sha256=context["canonical_file_sha256"], context_ranges=ranges)

    def test_request_checks_complete_serialized_utf8_input_at_exact_limit(self):
        base = self.request()
        instructions = request_builder.INSTRUCTIONS
        padding = request_builder.MAX_INPUT_BYTES - base["input_bytes"]
        # A multibyte character proves this is a byte limit, not a character limit.
        with patch.object(request_builder, "INSTRUCTIONS", instructions + "ż" + "x" * (padding - 2)):
            exact = self.request()
            self.assertEqual(exact["input_bytes"], 32_768)
        with patch.object(request_builder, "INSTRUCTIONS", instructions + "ż" + "x" * (padding - 1)):
            with self.assertRaisesRegex(ValueError, "exceeds 32 KiB"):
                self.request()

    def test_request_does_not_truncate_large_selected_context(self):
        self.append_context("ż" * 17000 + "\n")
        with self.assertRaisesRegex(ValueError, "exceeds 32 KiB"):
            self.request([[4, 4]])
        # Explicitly excluding context is mechanically valid, still unreviewed.
        result = self.request([])
        self.assertEqual(json.loads(result["input"])["context"], [])
        self.assertEqual(result["semantic_review"], "required")

    def test_request_identity_changes_with_selection_and_physical_bytes(self):
        self.append_context("Pierwszy\nDrugi\n")
        first = self.request([[4, 4]])
        self.assertEqual(first, self.request([[4, 4]]))
        second = self.request([[5, 5]])
        self.assertNotEqual(first["request_id"], second["request_id"])
        self.path.write_bytes(self.path.read_bytes().replace(b"\n", b"\r\n"))
        crlf = self.request([[4, 4]])
        self.assertEqual(first["input_sha256"], crlf["input_sha256"])
        self.assertNotEqual(first["request_id"], crlf["request_id"])

    def test_request_refuses_cases_outside_fixed_pilot(self):
        with self.assertRaisesRegex(ValueError, "unsupported"):
            self.request(label="thm:other")

    def test_request_cli_requires_explicit_selection_and_preserves_output(self):
        self.con.commit()
        database = self.root / "index.db"
        with closing(sqlite3.connect(database)) as target:
            self.con.backup(target)
        _, context = self.prepare()
        output = self.root / "request.json"
        args = ["--db", str(database), "--module", "LST-01", "--label", "thm:pilot",
                "--expected-document-sha256", context["indexed_document_sha256"],
                "--expected-file-sha256", context["canonical_file_sha256"], "--out", str(output)]
        with patch.object(pilot, "ROOT", self.root), patch.object(pilot, "CASES", (("LST-01", "thm:pilot"),)):
            with patch("sys.stderr"), self.assertRaises(SystemExit):
                request_builder.main(args)
            self.assertFalse(output.exists())
            with patch("builtins.print"):
                request_builder.main(args + ["--no-context"])
            saved = output.read_bytes()
            self.assertEqual(json.loads(saved)["status"], "prepared_only")
            with self.assertRaises(FileExistsError):
                request_builder.main(args + ["--no-context"])
            self.assertEqual(output.read_bytes(), saved)


if __name__ == "__main__":
    unittest.main()
