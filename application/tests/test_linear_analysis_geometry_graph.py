"""Canonical linear algebra, analysis and geometry graph regression."""
import json
from pathlib import Path
import sqlite3
from contextlib import closing
import tempfile
import unittest
from tests.canonical_migration_fixture import ALIASES, canonical_owner, reference_status

from backend.graph_coverage import graph_coverage
from backend.latex_parser import build_database, module_id


class LinearAnalysisGeometryGraphTest(unittest.TestCase):
    def test_exact_reading_edges(self):
        repository = Path(__file__).resolve().parents[2]
        canonical = repository / "chapters" / "pl"
        if not canonical.is_dir():
            self.skipTest("canonical repository chapters not available")
        expected = (
            ("LA-10", "DG-03", "thm:tensor-istnienie"),
            ("LA-11", "DG-03", "thm:wedge-algebra-universal"),
            ("LA-12", "FA-13", "thm:riesz-hilbert13"),
            ("LA-13", "FA-13", "thm:projection-convex13"),
            ("LA-14", "OP-14", "thm:op14-spectral-normal"),
            ("LA-15", "OP-03", "thm:op03-polar"),
            ("DG-03", "LA-10", "thm:lin10-istnienie"),
            ("DG-03", "LA-11", "thm:lin11-zew-uniwersalna"),
            ("FA-13", "LA-12", "thm:lin12-riesz"),
            ("OP-13", "LA-14", "thm:lin14-normal-spectral"),
            ("OP-03", "LA-15", "thm:lin15-polar"),
        )
        needed = {canonical_owner(doc) for source, target, _ in expected for doc in (source, target)}
        needed.update(canonical_owner("LA-%02d" % n) for n in range(1, 33))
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
            build_database(root, db, repository / "application/config/ALIASY_PO_SCALENIACH.json", recursive=True)
            with closing(sqlite3.connect(db)) as con:
                edges = {(e["source"], e["target"]): e for e in graph_coverage(con)["edges"]}
                for original_source, original_target, label in expected:
                    source, target = canonical_owner(original_source), canonical_owner(original_target)
                    with self.subTest(source=source, target=target, label=label):
                        # Legacy qualified spelling is checked against the exact
                        # migrated entity; the inventory test rejects stale consumers.
                        qualified = target + "::" + label
                        legacy = {
                            ("LA-14", "OP-14", "thm:op14-spectral-normal"): "FA-32::thm:spectral-normal32",
                            ("LA-15", "OP-03", "thm:op03-polar"): "FA-32::thm:polar-decomp32",
                        }.get((source, target, label), qualified)
                        rows = con.execute(
                            "SELECT status,target_document,target_entity "
                            "FROM references_tex WHERE source_document=? "
                            "AND command='atlasref' AND target_label IN (?,?)",
                            (source, qualified, legacy),
                        ).fetchall()
                        self.assertEqual(len(rows), 1)
                        status, owner, entity = rows[0]
                        self.assertIn(status, ("external_resolved", "alias_resolved")
                                      if legacy != qualified else ("external_resolved",))
                        self.assertEqual(owner, target)
                        self.assertIsNotNone(entity)
                        self.assertEqual(con.execute(
                            "SELECT entity_id FROM label_occurrences "
                            "WHERE document_id=? AND name=?", (target, label)
                        ).fetchall(), [(entity,)])
                        self.assertGreaterEqual(edges[(source, target)]["reading"], 1)
                legacy = con.execute(
                    "SELECT source_document,target_label FROM references_tex "
                    "WHERE command='atlasref' AND source_document LIKE 'LA-%' "
                    "AND instr(target_label,'::')=0"
                ).fetchall()
                self.assertEqual(legacy, [])
