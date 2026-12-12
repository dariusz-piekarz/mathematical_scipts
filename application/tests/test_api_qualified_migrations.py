"""Opening and describing a migrated reference must agree with the index."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from fastapi import HTTPException
from fastapi.testclient import TestClient
from backend.api import app, resolve_label
from backend.latex_parser import build_database, connect, parse_document, read_curated_aliases
from backend.label_registry import Owner, qualified_occurrence, resolve


class AM2HistoricalAliasCoverageTests(unittest.TestCase):
    def test_am2_integral_block_alias_targets_are_current(self):
        root = Path(__file__).resolve().parents[2]
        book = root / "chapters/pl/mathematical_analysis_ii"
        owners = {}
        for path in sorted(book.glob("*.tex")):
            if not path.name[:2].isdigit() or not 28 <= int(path.name[:2]) <= 40:
                continue
            filename = path.relative_to(root).as_posix()
            doc = parse_document(path.read_text(encoding="utf-8-sig"), filename)
            self.assertEqual(doc.id, "AM2-" + path.name[:2])
            for label in doc.labels:
                self.assertNotIn(label.name, owners)
                owners[label.name] = doc.id
        self.assertTrue(owners)
        data = json.loads((root / "application/config/ALIASY_PO_SCALENIACH.json")
                          .read_text(encoding="utf-8"))
        aliases = data["qualified_label_aliases"]
        relevant = [a for a in aliases if a["target_document"].startswith("AM2-")
                    and (a["target_label"] in owners
                         or int(a["target_document"].split("-")[1]) in range(28, 41))]
        self.assertTrue(relevant)
        for alias in relevant:
            with self.subTest(alias=alias):
                self.assertEqual(owners.get(alias["target_label"]), alias["target_document"])
        for label in ("ma2:ex:line-circle-first", "ma2:ex:line-graph",
                      "ma2:ex:applications-wire"):
            with self.subTest(moved=label):
                matches = [a for a in aliases if a["old_document"] == "AM2-39"
                           and a["old_label"] == label]
                self.assertEqual(matches, [dict(old_document="AM2-39", old_label=label,
                                               target_document="AM2-36", target_label=label)])


    def test_incoming_qualified_links_to_am2_resolve(self):
        # Check the canonical library, not the default branch's code-search
        # index. Use the same parser and resolver as the reader.
        root = Path(__file__).resolve().parents[2]
        books = json.loads((root / "catalog/books.json").read_text(
            encoding="utf-8"))["books"]
        paths = [filename for book in books for filename in book["chapters"]]
        am2 = next(book for book in books if book["id"] == "mathematical_analysis_ii")
        owners = {}
        for filename in am2["chapters"]:
            doc = parse_document((root / filename).read_text(
                encoding="utf-8-sig"), filename)
            for label in doc.labels:
                owners.setdefault(label.name, []).append(
                    Owner(doc.id, label.name, label.entity_id))
        aliases = read_curated_aliases(root / "application/config/ALIASY_PO_SCALENIACH.json")
        checked = 0
        for filename in paths:
            source = (root / filename).read_text(encoding="utf-8-sig")
            if "AM2-" not in source:
                continue
            doc = parse_document(source, filename)
            for reference in doc.references:
                target = qualified_occurrence(reference.target)
                if target is None or not target[0].startswith("AM2-"):
                    continue
                # If an earlier migration moved this occurrence outside AM2,
                # it is not part of this test's ownership scope.
                successor = aliases.get(("", reference.target))
                if successor is not None and not successor[0].startswith("AM2-"):
                    if not any(o.document_id == target[0] for o in owners.get(target[1], [])):
                        continue
                candidates = list(owners.get(target[1], []))
                if successor is not None and successor[1] != target[1]:
                    candidates.extend(owners.get(successor[1], []))
                decision = resolve(doc.id, reference.target, candidates, aliases=aliases)
                with self.subTest(source=filename, line=reference.line, target=reference.target):
                    self.assertIn(decision.status, {"external_resolved", "alias_resolved"},
                                  decision.reason)
                    self.assertIsNotNone(decision.owner)
                checked += 1
        self.assertGreater(checked, 0)


class QualifiedMigrationNavigationTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        root = Path(temporary.name)
        source = root / "source"
        source.mkdir()
        for name, body in {
            "AA-01": r"\chapter{Current}\label{exact}",
            "TG-02": r"\chapter{Successor}\label{moved}",
            "TOP-01": r"\chapter{Other}\label{moved}",
            "AA-03": r"\chapter{Duplicate}\label{duplicate}",
        }.items():
            (source / (name + "--fixture.tex")).write_text(body, encoding="utf-8")
        aliases = root / "aliases.json"
        aliases.write_text(json.dumps({"qualified_label_aliases": [
            dict(old_document="AA-99", old_label="old", target_document="TG-02", target_label="moved"),
            dict(old_document="AA-01", old_label="exact", target_document="TG-02", target_label="moved"),
            dict(old_document="AA-03", old_label="duplicate", target_document="TG-02", target_label="moved"),
        ]}), encoding="utf-8")
        database = root / "index.db"
        build_database(source, database, alias_file=aliases)
        self.con = connect(database)
        self.database = database
        self.addCleanup(self.con.close)
        # A corrupt/legacy index must not make navigation choose one duplicate.
        self.con.execute("INSERT INTO label_occurrences SELECT occurrence_id || ':fixture', "
                         "name,document_id,entity_id,line+1,offset+1,concept_id "
                         "FROM label_occurrences WHERE document_id='AA-03'")

    def test_navigation_and_descriptions_use_the_exact_indexed_successor(self):
        indexed = self.con.execute("SELECT entity_id FROM label_occurrences WHERE document_id='TG-02'").fetchone()[0]
        self.con.commit()
        with patch("backend.api.database_path", return_value=self.database):
            client = TestClient(app)
            detail = client.get("/api/labels/AA-99::old")
            self.assertEqual(detail.status_code, 200)
            data = detail.json()
            self.assertEqual((data["document_id"], data["canonical_label"], data["occurrence_id"], data["resolution_status"]),
                             ("TG-02", "moved", "TG-02::moved", "alias_resolved"))
            self.assertEqual(data["entity_id"], indexed)
            descriptions = client.post("/api/references/descriptions", json={"labels": ["AA-99::old"]})
            self.assertEqual(descriptions.status_code, 200)
            self.assertEqual(descriptions.json()["items"]["AA-99::old"]["entity_id"], indexed)

    def test_existing_occurrence_wins_over_alias(self):
        result = resolve_label(self.con, "AA-01::exact")
        self.assertEqual(result["document_id"], "AA-01")
        self.assertEqual(result["resolution_status"], "external_resolved")

    def test_missing_qualified_occurrence_never_uses_an_unrelated_global_match(self):
        with self.assertRaises(HTTPException) as error:
            resolve_label(self.con, "AA-98::moved")
        self.assertEqual(error.exception.status_code, 404)

    def test_duplicate_current_occurrence_cannot_redirect(self):
        with self.assertRaises(HTTPException) as error:
            resolve_label(self.con, "AA-03::duplicate")
        self.assertEqual(error.exception.status_code, 404)

    def test_conflicting_stale_duplicate_and_chained_aliases_fail_closed(self):
        for successor in ("TOP-01::moved", "TG-99::moved", "AA-03::duplicate", "AA-98::old"):
            with self.subTest(successor=successor):
                self.con.execute("DELETE FROM historical_aliases WHERE old_label='AA-99::old'")
                for new in (["TG-02::moved", successor] if successor == "TOP-01::moved" else [successor]):
                    self.con.execute("INSERT INTO historical_aliases VALUES(?,?,?,?)",
                                     ("AA-99::old", new, "", "qualified_migration_alias"))
                self.con.execute("INSERT OR IGNORE INTO historical_aliases VALUES(?,?,?,?)",
                                 ("AA-98::old", "TG-02::moved", "", "qualified_migration_alias"))
                with self.assertRaises(HTTPException) as error:
                    resolve_label(self.con, "AA-99::old")
                self.assertEqual(error.exception.status_code, 404)
