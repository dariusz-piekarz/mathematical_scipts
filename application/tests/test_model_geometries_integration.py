"""Model geometries: canonical modules, external reading links and appendix."""
import json
from contextlib import closing
from pathlib import Path
import tempfile
import sqlite3
import unittest
from unittest.mock import patch
from backend.latex_parser import build_database, module_id
from backend.generator import project_files

ROOT = Path(__file__).resolve().parents[2]


class ModelGeometriesIntegration(unittest.TestCase):
    def test_book_and_reader(self):
        book = next(b for b in json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))["books"]
                    if b["id"] == "model_geometries")
        self.assertEqual(len(book["chapters"]), 62)
        self.assertEqual(len(book["supplements"]), 1)
        paths = book["chapters"] + book["supplements"]
        self.assertEqual([module_id(Path(p)) for p in paths],
                         [f"GMK-{n:02d}" for n in range(1, 64)])
        self.assertTrue((ROOT / paths[-1]).read_text(encoding="utf-8").startswith(r"\chapter*{Atlas"))
        # Build target chapters + exact canonical reading-reference owners.
        import re, shutil
        owners = set()
        for p in paths:
            owners.update(re.findall(r"\\atlasref\{([A-Z0-9]+-\d{2})::", (ROOT / p).read_text(encoding="utf-8")))
        all_books = json.loads((ROOT / 'catalog/books.json').read_text(encoding="utf-8"))['books']
        targets = {p for b in all_books for p in b['chapters'] if module_id(Path(p)) in owners}
        self.assertEqual(owners, {module_id(Path(p)) for p in targets})
        with tempfile.TemporaryDirectory() as d:
            base = Path(d)
            for p in set(paths) | targets:
                dest = base / p
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ROOT / p, dest)
            db = base / 'reader.sqlite'
            build_database(base / 'chapters/pl', db, recursive=True)
            with closing(sqlite3.connect(db)) as con:
                con.row_factory = sqlite3.Row
                statuses = dict(con.execute("select status,count(*) from references_tex where source_document like 'GMK-%' group by status"))
                self.assertEqual(set(statuses), {"resolved", "external_resolved"})
                self.assertGreater(statuses["resolved"], 1500)
                self.assertGreater(statuses["external_resolved"], 70)
                files, manifest = project_files(con, ["GMK-62", "GMK-63"], [], "Geometrie modelowe")
                self.assertEqual(manifest["preamble"], "GMK")
                self.assertEqual(manifest["modules"], ["GMK-62", "GMK-63"])
            from backend.api import modules
            with patch.dict("os.environ", {"MATLIB_DB": str(db)}):
                data = modules(domain="geometrie płaszczyzn i program Kleina", limit=100, offset=0)
            self.assertEqual(data["total"], 63)
            self.assertEqual(data["items"][-1]["display_id"], "Atlas")
            self.assertEqual(data["items"][-1]["id"], "GMK-63")
