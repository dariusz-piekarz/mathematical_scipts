"""Canonical advanced algebra cross-domain graph regression."""
import json
from pathlib import Path
import sqlite3
from contextlib import closing
import tempfile
import unittest
from tests.canonical_migration_fixture import ALIASES, canonical_owner, reference_status

from backend.graph_coverage import graph_coverage
from backend.latex_parser import build_database, module_id


class AdvancedAlgebraGraphTest(unittest.TestCase):
    def test_exact_reading_edges(self):
        repository = Path(__file__).resolve().parents[2]
        canonical = repository / "chapters" / "pl"
        if not canonical.is_dir():
            self.skipTest("canonical repository chapters not available")
        expected = (
            ("ALG-04", "AP-08", "tw:noether-norm"),
            ("ALG-04", "AP-09", "tw:dim-trdeg"),
            ("AP-09", "ALG-03", "tw:normalize-cusp"),
            ("AA-52", "LA-31", "prz:lin31-spin3"),
            ("LA-31", "AA-52", "aa:st:binary-quaternions"),
        )
        expected_counts = {("ALG-04", "AP-09", "tw:dim-trdeg"): 2}
        # These two sources now use the current qualified chapter IDs.
        # Preserve historical owner lookup for the reused AA/LA identifiers.
        current_literals = {
            ("AA-52", "LA-31", "prz:lin31-spin3"): "LA-27::prz:lin31-spin3",
            ("LA-31", "AA-52", "aa:st:binary-quaternions"): "AA-26::aa:st:binary-quaternions",
        }
        needed = {canonical_owner(doc) for source, target, _ in expected for doc in (source, target)}
        needed.update(canonical_owner("AA-%02d" % n) for n in range(1, 73))
        catalog = json.loads((repository / "catalog" / "books.json").read_text(encoding="utf-8"))
        sources = {}
        for book in catalog["books"]:
            for relative in book["chapters"]:
                source_path = repository / relative
                chapter = module_id(source_path)
                if chapter in needed:
                    if chapter in sources:
                        self.assertEqual(sources[chapter], source_path)
                    sources[chapter] = source_path
        self.assertEqual(set(sources), needed)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "pl"
            for source_path in sources.values():
                dest = root / source_path.relative_to(canonical)
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(source_path.read_bytes())
            db = Path(tmp) / "index.db"
            build_database(root, db, recursive=True, alias_file=ALIASES)
            with closing(sqlite3.connect(db)) as con:
                edges = {(e["source"], e["target"]): e for e in graph_coverage(con)["edges"]}
                for original_source, original_target, label in expected:
                    source, target = canonical_owner(original_source), canonical_owner(original_target)
                    literal = current_literals.get((original_source, original_target, label), original_target + "::" + label)
                    with self.subTest(source=source, target=target, label=label):
                        rows = con.execute(
                            "SELECT status,target_document,target_entity "
                            "FROM references_tex WHERE source_document=? "
                            "AND command='atlasref' AND target_label=?",
                            (source, literal),
                        ).fetchall()
                        self.assertEqual(len(rows), expected_counts.get((original_source, original_target, label), 1))
                        status, owner, entity = rows[0]
                        self.assertTrue(all(row == rows[0] for row in rows))
                        self.assertEqual(status, reference_status(literal, target))
                        self.assertEqual(owner, target)
                        self.assertIsNotNone(entity)
                        self.assertEqual(con.execute(
                            "SELECT entity_id FROM label_occurrences "
                            "WHERE document_id=? AND name=?", (target, label)
                        ).fetchall(), [(entity,)])
                        self.assertGreaterEqual(edges[(source, target)]["reading"], 1)
                legacy = con.execute(
                    "SELECT source_document,target_label FROM references_tex "
                    "WHERE command='atlasref' AND source_document LIKE 'AA-%' "
                    "AND instr(target_label,'::')=0"
                ).fetchall()
                self.assertEqual(legacy, [])
