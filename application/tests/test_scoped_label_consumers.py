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
            "DG-01": r"\chapter{DG}\label{shared}\ref{shared}",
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

    def test_duplicate_selected_labels_rejected(self):
        with self.assertRaisesRegex(GenerationError, "Kolizja etykiety shared"):
            project_files(self.con, ["DG-01", "TOP-01"], [], "Kolizja")

    def test_included_other_owner_does_not_shadow_external_ref(self):
        files, _=project_files(self.con, ["DG-01", "TOP-02"], [], "Zakres")
        self.assertIn(r"\ref{shared}", files["rozdzialy/DG-01.tex"].decode())
        self.assertIn(r"\ref{ext-TOP-01-shared}", files["rozdzialy/TOP-02.tex"].decode())
        self.assertIn(r"\externaldocument[ext-TOP-01-]", files["main.tex"].decode())

    def test_external_rewrites_are_scoped_by_module(self):
        files, _=project_files(self.con, ["DG-02", "TOP-02"], [], "Zakres")
        self.assertIn(r"\ref{ext-DG-01-shared}", files["rozdzialy/DG-02.tex"].decode())
        self.assertIn(r"\ref{ext-TOP-01-shared}", files["rozdzialy/TOP-02.tex"].decode())
