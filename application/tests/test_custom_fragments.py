"""Regression tests for user-authored scripts assembled from exact source lines."""
import io
from contextlib import closing
from pathlib import Path
import sqlite3
import tempfile
import unittest
import zipfile

from fastapi.testclient import TestClient
from backend.api import ROOT, app
from backend.generator import GenerationError, project_files
from backend.latex_parser import build_database


class CustomScriptTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.con = sqlite3.connect(ROOT / "data" / "biblioteka.db")
        cls.con.row_factory = sqlite3.Row

    @classmethod
    def tearDownClass(cls):
        cls.con.close()

    def build(self, items, **kwargs):
        return project_files(self.con, [], [], "Mój skrypt", items=items, **kwargs)


    def test_closure_scopes_first_hop_to_chosen_source_lines(self):
        # The first two lines have no references: other references in ALG-09
        # must NOT pull unrelated chapters into the custom script.
        files, manifest = self.build([
            {"kind": "lines", "module": "ALG-09", "start_line": 1, "end_line": 2}
        ], closure_depth=1)
        self.assertEqual(manifest["modules"], ["ALG-09"])
        self.assertEqual(manifest["references_external"], 0)
        self.assertEqual(len(manifest["ordered_items"]), 1)
        self.assertIn("rozdzialy/ALG-09-001.tex", files)

    def test_closure_includes_actual_excerpt_reference(self):
        target = self.con.execute("""
            SELECT line,target_document FROM references_tex
            WHERE source_document='ALG-09'
              AND target_document IS NOT NULL AND target_document != 'ALG-09'
            ORDER BY line LIMIT 1
        """).fetchone()
        self.assertIsNotNone(target)
        files, manifest = self.build([
            {"kind": "lines", "module": "ALG-09",
             "start_line": target["line"], "end_line": target["line"]}
        ], closure_depth=1)
        self.assertIn(target["target_document"], manifest["whole_modules"])
        self.assertIn(target["target_document"], manifest["modules"])
        self.assertIn(f"rozdzialy/{target['target_document']}.tex", files)

    def test_exact_lines_and_source_provenance(self):
        original = self.con.execute(
            "SELECT content,sha256 FROM documents WHERE id='ALG-09'").fetchone()
        lines = original["content"].splitlines(keepends=True)
        # Choose lines with no reference commands: external refs are intentionally
        # rewritten by the generator and therefore are not byte-identical.
        import re
        start = next(i for i in range(len(lines) - 2)
                     if all(not re.search(
                         r"\\(?:ref|eqref|pageref|autoref|nameref|cref|Cref|vref|Vref)\s*\{",
                         lines[j]) for j in range(i, i + 3)))
        first, last = start + 1, start + 3
        files, manifest = self.build([
            {"kind": "lines", "module": "ALG-09", "start_line": first, "end_line": last},
        ])
        excerpt = "".join(lines[start:start+3])
        generated = files["rozdzialy/ALG-09-001.tex"].decode("utf-8")
        self.assertTrue(generated.endswith(excerpt))
        self.assertEqual(manifest["source_sha256"]["ALG-09"], original["sha256"])
        self.assertEqual(manifest["ordered_items"][0]["start_line"], first)
        self.assertEqual(manifest["ordered_items"][0]["end_line"], last)
        self.assertIn(r"\input{rozdzialy/ALG-09-001.tex}", files["main.tex"].decode())

    def test_interleaved_excerpts_keep_exact_user_order(self):
        files, manifest = self.build([
            {"kind": "lines", "module": "ALG-09", "start_line": 1, "end_line": 2},
            {"kind": "lines", "module": "AA-01", "start_line": 1, "end_line": 2},
            {"kind": "lines", "module": "ALG-09", "start_line": 4, "end_line": 5},
        ])
        expected = ["rozdzialy/ALG-09-001.tex", "rozdzialy/AA-01-001.tex",
                    "rozdzialy/ALG-09-002.tex"]
        self.assertEqual([x["output_file"] for x in manifest["ordered_items"]], expected)
        main = files["main.tex"].decode()
        self.assertLess(main.index(expected[0]), main.index(expected[1]))
        self.assertLess(main.index(expected[1]), main.index(expected[2]))
        for name in expected:
            self.assertIn(name, files)
        self.assertEqual(len(manifest["fragments"]["ALG-09"]), 2)

    def test_contained_duplicates_removed_and_partly_overlapping_rejected(self):
        files, report = self.build([
            {"kind": "lines", "module": "ALG-09", "start_line": 1, "end_line": 12},
            {"kind": "lines", "module": "ALG-09", "start_line": 3, "end_line": 5},
            {"kind": "lines", "module": "ALG-09", "start_line": 1, "end_line": 12},
        ])
        self.assertEqual(len(report["ordered_items"]), 1)
        self.assertEqual(len([x for x in files if x.startswith("rozdzialy/")]), 1)
        with self.assertRaisesRegex(GenerationError, "Częściowo zachodzące"):
            self.build([
                {"kind": "lines", "module": "ALG-09", "start_line": 2, "end_line": 7},
                {"kind": "lines", "module": "ALG-09", "start_line": 5, "end_line": 9},
            ])

    def test_whole_module_wins_over_excerpts(self):
        files, report = self.build([
            {"kind": "lines", "module": "AA-01", "start_line": 1, "end_line": 2},
            {"kind": "module", "id": "AA-01"},
            {"kind": "lines", "module": "AA-01", "start_line": 3, "end_line": 4},
        ])
        self.assertEqual(report["whole_modules"], ["AA-01"])
        self.assertEqual([x["kind"] for x in report["ordered_items"]], ["module"])
        raw = self.con.execute("SELECT content FROM documents WHERE id='AA-01'").fetchone()[0]
        self.assertIn(raw.splitlines()[0], files["rozdzialy/AA-01.tex"].decode())

    def test_entity_and_lines_can_be_combined(self):
        files, manifest = self.build([
            {"kind": "entity", "id": "ALG-09/proof/0004"},
            {"kind": "lines", "module": "AA-01", "start_line": 1, "end_line": 2},
        ])
        self.assertEqual([x["kind"] for x in manifest["ordered_items"]], ["entity", "lines"])
        self.assertIn("ALG-09/proof/0004", manifest["fragments"]["ALG-09"])
        self.assertIn("rozdzialy/ALG-09-001.tex", files)

    def test_reject_invalid_or_mixed_selection(self):
        bad = [
            {"kind": "lines", "module": "ALG-09", "start_line": 0, "end_line": 3},
            {"kind": "lines", "module": "ALG-09", "start_line": 5, "end_line": 4},
            {"kind": "lines", "module": "ALG-09", "start_line": 1, "end_line": 100000000},
            {"kind": "lines", "module": "../secret", "start_line": 1, "end_line": 2},
            {"kind": "lines", "module": "ALG-09", "start_line": True, "end_line": 2},
            {"kind": "entity", "id": "not-here"},
            {"kind": "invalid", "id": "ALG-09"},
        ]
        for item in bad:
            with self.subTest(item=item), self.assertRaises(GenerationError):
                self.build([item])
        with self.assertRaises(GenerationError):
            project_files(self.con, ["AA-01"], [], "Bad", items=[{"kind": "module", "id": "AA-01"}])


    def test_every_indexed_subject_has_generator_preamble(self):
        from backend.generator import PROJECT_TEMPLATE_KEYS
        prefixes = {r[0].split("-", 1)[0] for r in self.con.execute("SELECT id FROM documents")}
        self.assertTrue({"LA", "LST", "FA", "DG", "PDE", "ME"} <= prefixes)
        for prefix in prefixes:
            with self.subTest(prefix=prefix):
                self.assertIn(prefix, PROJECT_TEMPLATE_KEYS)
                name = PROJECT_TEMPLATE_KEYS[prefix]
                self.assertTrue((ROOT / "config" / "preambles" / f"{name}.tex").is_file())

    def test_harmonic_analysis_project_generation(self):
        row = self.con.execute(
            "SELECT id,path FROM documents WHERE id='HA-01'").fetchone()
        if row is None:
            self.fail("HA-01 missing from active split")
        self.assertIn("harmonic_analysis/", row["path"])
        files, manifest = self.build([
            {"kind": "lines", "module": "HA-01", "start_line": 1, "end_line": 2}
        ])
        self.assertEqual(manifest["modules"], ["HA-01"])
        self.assertIn("rozdzialy/HA-01-001.tex", files)

    def test_am2_canonical_id_domain_and_generation(self):
        row = self.con.execute(
            "SELECT id,domain,path FROM documents WHERE id='AM2-01'").fetchone()
        self.assertIsNotNone(row)
        self.assertEqual(row["domain"], "analiza matematyczna II")
        self.assertIn("mathematical_analysis_ii/", row["path"])
        files, manifest = project_files(self.con, ["AM2-01"], [], "AM2")
        self.assertEqual(manifest["modules"], ["AM2-01"])
        self.assertIn("rozdzialy/AM2-01.tex", files)
        files, manifest = self.build([
            {"kind": "lines", "module": "AM2-01", "start_line": 1, "end_line": 1}
        ])
        self.assertEqual(manifest["modules"], ["AM2-01"])
        self.assertIn("rozdzialy/AM2-01-001.tex", files)

    def test_new_subject_excerpts_and_migrated_chapter(self):
        for prefix in ("LA", "LST", "FA", "DG", "PDE", "ME", "RU", "GMT"):
            row = self.con.execute(
                "SELECT id FROM documents WHERE id LIKE ? ORDER BY id LIMIT 1",
                (prefix + "-%",)
            ).fetchone()
            self.assertIsNotNone(row, prefix)
            with self.subTest(module=row[0]):
                files, manifest = self.build([
                    {"kind": "lines", "module": row[0], "start_line": 1, "end_line": 1}
                ])
                self.assertEqual(manifest["modules"], [row[0]])
                self.assertIn(f"rozdzialy/{row[0]}-001.tex", files)
        files, manifest = self.build([
            {"kind": "lines", "module": "RTPC-22", "start_line": 1, "end_line": 1}
        ])
        self.assertEqual(manifest["modules"], ["RTPC-22"])
        self.assertIn("rozdzialy/RTPC-22-001.tex", files)

    def test_explicit_empty_items_and_legacy_selection(self):
        with self.assertRaisesRegex(GenerationError, "Wybierz od 1"):
            self.build([])
        with self.assertRaisesRegex(GenerationError, "Nie łącz"):
            project_files(self.con, ["AA-01"], [], "Zestaw", items=[])
        files, manifest = project_files(self.con, ["AA-01"], [], "Dawny klient")
        self.assertEqual(manifest["modules"], ["AA-01"])
        self.assertIn("rozdzialy/AA-01.tex", files)

    def test_lettered_chapter_export_uses_isolated_fixture(self):
        # FA-15A was retired; keep suffix support covered without restoring it.
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "pl"
            chapter = root / "functional_analysis" / "15A-fixture.tex"
            chapter.parent.mkdir(parents=True)
            chapter.write_text(r"\chapter{Fixture}", encoding="utf-8")
            db = Path(tmp) / "index.db"
            build_database(root, db, recursive=True)
            with closing(sqlite3.connect(db)) as con:
                con.row_factory = sqlite3.Row
                files, manifest = project_files(con, [], [], "Fixture", items=[
                    {"kind": "lines", "module": "FA-15A", "start_line": 1, "end_line": 1}
                ])
                self.assertEqual(manifest["modules"], ["FA-15A"])
                self.assertIn("rozdzialy/FA-15A-001.tex", files)

    def test_http_manifest_zip_and_draft_accept_custom_items(self):
        request = {"title": "Wybór fragmentu", "items": [
            {"kind": "lines", "module": "AA-01", "start_line": 1, "end_line": 2},
        ]}
        with TestClient(app) as client:
            response = client.post("/api/generate/manifest", json=request)
            self.assertEqual(response.status_code, 200, response.text)
            self.assertEqual(response.json()["ordered_items"][0]["kind"], "lines")
            archive = client.post("/api/generate", json=request)
            self.assertEqual(archive.status_code, 200, archive.text)
            with zipfile.ZipFile(io.BytesIO(archive.content)) as z:
                self.assertIsNone(z.testzip())
                self.assertIn("rozdzialy/AA-01-001.tex", z.namelist())
                self.assertIn("manifest.json", z.namelist())
            invalid = client.post("/api/generate", json={
                **request, "modules": ["AA-01"]})
            self.assertEqual(invalid.status_code, 422)
            legacy = client.post("/api/generate/manifest", json={"modules": ["AA-01"]})
            self.assertEqual(legacy.status_code, 200, legacy.text)
            empty = client.post("/api/generate/manifest", json={"items": [], "modules": ["AA-01"]})
            self.assertEqual(empty.status_code, 422)


if __name__ == "__main__":
    unittest.main()
