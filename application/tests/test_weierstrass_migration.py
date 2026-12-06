"""Regression for canonical scalar approximation ownership after the AM1/AM2 cutover."""
from contextlib import closing
import json
from pathlib import Path
import re
import shutil
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

from backend.api import label_detail
from backend.latex_parser import build_database
from tests.canonical_migration_fixture import ALIASES, assert_reference_targets

ROOT = Path(__file__).resolve().parents[2]
AM1 = "chapters/pl/mathematical_analysis_i/18-ciagi-i-szeregi-funkcyjne.tex"
AM2 = "chapters/pl/mathematical_analysis_ii/12-teoria-aproksymacji.tex"
LABELS = (
    "ma2:def:approx-bernstein",
    "ma2:lem:approx-bernstein-moments",
    "ma2:thm:approx-bernstein",
    "ma2:thm:approx-weierstrass",
    "ma2:ex:approx-bernstein-square",
    "ma2:ex:approx-bernstein-lipschitz",
)


class WeierstrassMigrationTest(unittest.TestCase):
    def test_canonical_ownership_and_historical_aliases(self):
        aliases = json.loads(ALIASES.read_text(encoding="utf-8"))
        qualified = {
            (row["old_document"], row["old_label"]):
            (row["target_document"], row["target_label"])
            for row in aliases["qualified_label_aliases"]
        }
        owners = {label: [] for label in LABELS}
        for path in sorted((ROOT / "chapters/pl").rglob("*.tex")):
            source = path.read_text(encoding="utf-8")
            for label in re.findall(r"\\label\{([^}]+)\}", source):
                if label in owners:
                    owners[label].append(path.relative_to(ROOT).as_posix())
            if path.parent.name == "mathematical_analysis_ii":
                for label in LABELS:
                    self.assertNotIn(r"\ref{" + label + "}", source, str(path))
        for label in LABELS:
            self.assertEqual(owners[label], [AM1], label)
            self.assertEqual(qualified[("AM2-12", label)], ("AM1-18", label))
        source = (ROOT / AM2).read_text(encoding="utf-8")
        for label in (
            "ma2:thm:approx-bernstein-multi",
            "ma2:thm:approx-stone-weierstrass",
            "ma2:thm:approx-stone-complex",
        ):
            self.assertIn(r"\label{" + label + "}", source)

    def test_actual_atlas_reading_links_and_old_qualified_ids(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "pl"
            for rel in (AM1, AM2):
                path = ROOT / rel
                dest = root / path.parent.name / path.name
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(path, dest)
            db = Path(temp) / "index.db"
            build_database(root, db, recursive=True, alias_file=ALIASES)
            with closing(sqlite3.connect(db)) as con, con:
                assert_reference_targets(
                    self, con,
                    {("AM2-12", "AM1-18::" + label, "AM1-18") for label in LABELS},
                )
                con.row_factory = sqlite3.Row
                with patch("backend.api.db_connection", return_value=con):
                    for label in LABELS:
                        detail = label_detail("AM2-12::" + label, "AM2-12")
                        self.assertEqual(detail["document_id"], "AM1-18")
                        self.assertEqual(detail["canonical_label"], label)


if __name__ == "__main__":
    unittest.main()
