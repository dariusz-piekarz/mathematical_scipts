"""Regression tests for shared label names and selected output namespaces."""
from contextlib import contextmanager, closing
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from backend import api
from backend.generator import GenerationError, project_files
from backend.latex_parser import build_database, connect


class ScopedLabelConsumers(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        source = root / "source"
        source.mkdir()
        sources = {
            "DG-01": r"\chapter{DG}\label{shared}\ref{shared}" + "\n" + r"% \label{shared} \ref{shared}" + "\n" + r"\verb|\ref{shared}|",
            "TOP-01": r"\chapter{TOP}\label{shared}\ref{shared}",
            "DG-02": r"\chapter{DG2}\label{dg2}\ref{shared}",
            "TOP-02": r"\chapter{TOP2}\label{top2}\ref{shared}",
        }
        for module, content in sources.items():
            (source / (module+"--fixture.tex")).write_text(content, encoding="utf-8")
        db = root / "index.db"
        report = build_database(source, db)
        self.assertEqual(report["duplicate_labels"], 1)
        self.assertEqual(report["ambiguous_references"], 0)
        self.con = connect(db)
        self.addCleanup(self.con.close)

    def test_reader_keeps_both_occurrences(self):
        @contextmanager
        def db_connection():
            yield self.con
        with patch.object(api, "db_connection", db_connection):
            for module in ("DG-01", "TOP-01"):
                outline=api.outline(module)
                owner=next(e for e in outline["entities"] if "shared" in e["labels"])
                self.assertIn("shared", api.entity_detail(owner["id"])["labels"])

    def test_duplicate_selected_labels_namespaced(self):
        files, manifest=project_files(self.con, ["DG-01", "TOP-01", "TOP-02"], [], "Kolizja")
        for m in ("DG-01", "TOP-01"):
            body=files[f"rozdzialy/{m}.tex"].decode()
            name=f"atlas-local-{m}-shared"
            self.assertIn(r"\label{"+name+"}", body)
            self.assertIn(r"\ref{"+name+"}", body)
            self.assertEqual(manifest["renamed_output_labels"][m]["shared"], name)
        self.assertIn(r"\ref{atlas-local-TOP-01-shared}", files["rozdzialy/TOP-02.tex"].decode())
        self.assertIn(r"% \label{shared} \ref{shared}",files["rozdzialy/DG-01.tex"].decode())
        self.assertIn(r"\verb|\ref{shared}|",files["rozdzialy/DG-01.tex"].decode())
        self.assertIn(r"\label{shared}", self.con.execute(
            "SELECT content FROM documents WHERE id='DG-01'").fetchone()[0])
        self.assertEqual(manifest["references_external"],0)

    def test_allocation_avoids_existing_literal_names(self):
        # A reserved literal must never be overwritten by a generated name.
        self.con.execute("UPDATE documents SET content=content || ? WHERE id='DG-02'",
                         (r"\label{atlas-local-DG-01-shared}",))
        offset=self.con.execute("SELECT length(content)-length(?) FROM documents WHERE id='DG-02'",
                                (r"\label{atlas-local-DG-01-shared}",)).fetchone()[0]
        self.con.execute("INSERT INTO label_occurrences VALUES(?,?,?,?,?,?,NULL)",
                         ("DG-02::atlas-local-DG-01-shared","atlas-local-DG-01-shared",
                          "DG-02",None,1,offset))
        files, manifest=project_files(self.con, ["DG-01","TOP-01","DG-02"], [], "Kolizja")
        name=manifest["renamed_output_labels"]["DG-01"]["shared"]
        self.assertEqual(name,"atlas-local-DG-01-shared-1")
        self.assertIn(r"\ref{"+name+"}", files["rozdzialy/DG-02.tex"].decode())

    def test_included_other_owner_does_not_shadow_external_ref(self):
        files, _=project_files(self.con, ["DG-01", "TOP-02"], [], "Zakres")
        self.assertIn(r"\ref{shared}", files["rozdzialy/DG-01.tex"].decode())
        self.assertIn(r"\ref{ext-TOP-01-shared}", files["rozdzialy/TOP-02.tex"].decode())
        self.assertIn(r"\externaldocument[ext-TOP-01-]", files["main.tex"].decode())

    def test_external_rewrites_are_scoped_by_module(self):
        files, _=project_files(self.con, ["DG-02", "TOP-02"], [], "Zakres")
        self.assertIn(r"\ref{ext-DG-01-shared}", files["rozdzialy/DG-02.tex"].decode())
        self.assertIn(r"\ref{ext-TOP-01-shared}", files["rozdzialy/TOP-02.tex"].decode())
