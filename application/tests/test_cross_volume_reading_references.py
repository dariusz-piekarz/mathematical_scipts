"""Regression: cross-volume reading links and graph resolution."""
import json
from pathlib import Path
import shutil
import sqlite3
from contextlib import closing
import tempfile
import unittest
from unittest.mock import patch

from backend.api import bipartite_graph, label_detail
from fastapi import HTTPException
from backend.generator import closure
from backend.label_registry import Owner, resolve
from backend.latex_parser import build_database, parse_document, module_id
from tests.canonical_migration_fixture import ALIASES, canonical_owner, reference_status, assert_reference_targets, reading_literal, expected_owner

ROOT = Path(__file__).resolve().parents[2]


class CrossVolumeReadingReferencesTest(unittest.TestCase):
    def test_migrated_birkhoff_and_scalar_reading_links(self):
        # The former FA-15B and ME-30 material now has one canonical home.
        files = (
            ROOT / "chapters/pl/extended_differentiation_integration/23-birkhoff.tex",
            ROOT / "chapters/pl/extended_differentiation_integration/27-miary-i-porownanie-calek.tex",
            ROOT / "chapters/pl/measure_theory/08-twierdzenia-graniczne-dla-calki-lebesguea.tex",
            ROOT / "chapters/pl/measure_theory/12-miary-produktowe-twierdzenia-tonellego-i-fubiniego.tex",
        )
        expected = {
            ("RTPC-23", "thm:birkhoff-vector-measure15b", "RTPC-27"),
            ("RTPC-23", "prop:birkhoff-seminorm15b", "RTPC-27"),
            ("RTPC-27", "sec:birkhoff15b", "RTPC-23"),
            ("RTPC-27", "ME-08::thm:vitali-l1", "ME-08"),
            ("RTPC-27", "ME-12::thm:fubini-12", "ME-12"),
        }
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "pl"
            for path in files:
                dest = root / path.parent.name / path.name
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(path, dest)
            db = Path(temp) / "index.db"
            build_database(root, db, recursive=True, alias_file=ALIASES)
            with closing(sqlite3.connect(db)) as con, con:
                con.row_factory = sqlite3.Row
                actual = set()
                for row in con.execute(
                    "SELECT source_document,target_label,target_document,"
                    "status,target_entity FROM references_tex"
                ):
                    key = (row["source_document"], row["target_label"], row["target_document"])
                    if key in expected:
                        actual.add(key)
                        self.assertIn(row["status"],
                                      {"resolved", "external_resolved", "alias_resolved"})
                        self.assertIsNotNone(row["target_entity"])
                self.assertEqual(actual, expected)
                with patch("backend.api.db_connection", return_value=con):
                    for source, target, owner in sorted(expected):
                        detail = label_detail(target, source)
                        self.assertEqual(detail["document_id"], owner)
                        self.assertEqual(detail["canonical_label"], target.split("::")[-1])
                # Scalar reading references do not force generator dependencies.
                known = {row["id"]: dict(row) for row in con.execute(
                    "SELECT id,content FROM documents")}
                source = "RTPC-27"
                chosen = {source: {"spans": [(0, len(known[source]["content"]))]}}
                closure(con, chosen, known, 1)
                self.assertNotIn("ME-08", chosen)
                self.assertNotIn("ME-12", chosen)

    def test_parser_ignores_comments_and_recognizes_real_link(self):
        source = r"""\chapter{Test}
\providecommand{\atlasref}[2]{#2}
% \atlasref{ignored}{Comment}
\atlasref{aa:ch:test}{AA-20: test}
"""
        doc = parse_document(source, "pl/galois_theory/00-test.tex")
        self.assertEqual(
            [(r.command, r.target) for r in doc.references],
            [("atlasref", "aa:ch:test")],
        )

    def test_real_alg_aa_section_and_object_graph(self):
        expected_labels = {
            "ALG-00": {"aa:ch:pierscienie": "AA-09", "aa:ch:wielomiany": "AA-11"},
            "ALG-01": {"aa:tw:radical-intersection-primes": "AA-12",
                       "aa:tw:hilbert-basis": "AA-13", "aa:def:algebraic-closure": "AA-21"},
            "ALG-02": {"aa:ch:wielomiany": "AA-11"},
            "ALG-03": {"aa:def:localization": "AA-12",
                       "aa:tw:nakayama-minimal-generators": "AA-14",
                       "aa:prz:integral-cusp-normalization": "AA-40"},
            "ALG-04": {"aa:tw:localization-universal": "AA-12",
                       "aa:ch:modules-introduction": "AA-16",
                       "aa:ch:module-tensor-product": "AA-18",
                       "aa:ch:integral-extensions": "AA-40",
                       "aa:tw:noether-normalization": "AA-38",
                       "aa:def:krull-dimension": "AA-39",
                       "aa:tw:transcendence-degree": "AA-37"},
        }
        target_ids = {expected_owner(s, m, lab) for s, labels in expected_labels.items() for lab, m in labels.items()}
        alg_ids = set(expected_labels)
        books = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))["books"]
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "pl"
            for book in books:
                if book["id"] not in {"algebraic_geometry", "abstract_algebra", "galois_theory", "commutative_algebra"}:
                    continue
                wanted = alg_ids if book["id"] == "algebraic_geometry" else target_ids
                for path in book["chapters"]:
                    p = Path(path)
                    if module_id(p) not in wanted:
                        continue
                    dest = root / p.parent.name / p.name
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copyfile(ROOT / p, dest)
            db = Path(temp) / "index.db"
            build_database(root, db, recursive=True, alias_file=ALIASES)
            with closing(sqlite3.connect(db)) as con, con:
                con.row_factory = sqlite3.Row
                rows = con.execute(
                    "SELECT r.source_document, r.target_label, r.target_document, r.status,"
                    " s.kind AS source_kind, t.kind AS target_kind"
                    " FROM references_tex r LEFT JOIN entities s ON r.source_entity=s.id"
                    " LEFT JOIN entities t ON r.target_entity=t.id"
                    " WHERE r.command='atlasref' AND r.source_document LIKE 'ALG-%'"
                ).fetchall()
                expected = {(s, reading_literal(s, dst, lab), expected_owner(s, dst, lab)) for s, labels in expected_labels.items()
                            for lab, dst in labels.items()}
                found = {(r["source_document"], r["target_label"], r["target_document"])
                         for r in rows}
                self.assertFalse(expected - found, expected - found)
                for row in rows:
                    if (row["source_document"], row["target_label"], row["target_document"]) in expected:
                        self.assertIn(row["status"], {"resolved", "external_resolved", "alias_resolved"})
                        self.assertIsNotNone(row["source_kind"])
                        self.assertIsNotNone(row["target_kind"])
                # Preserve the section-level reading edge while also checking
                # the added citations inside proofs after migration.
                section_edges = {(row["source_document"], row["target_label"], row["target_document"])
                                 for row in rows if row["source_kind"] == "section"}
                self.assertTrue(expected <= section_edges, expected - section_edges)
                pairs = {(s, dst) for s, _, dst in expected}
                assert_reference_targets(self, con, expected)
                for level in ("module", "section", "entity"):
                    for left, right in (("geometria algebraiczna", "teoria Galois"),
                                        ("teoria Galois", "geometria algebraiczna")):
                        graph = bipartite_graph(con, left, right, level, 1, 250)
                        nodes = {n["id"]: n["module"] for n in graph["nodes"]}
                        edge = ("ALG-01", "TG-02") if left == "geometria algebraiczna" else ("TG-02", "ALG-01")
                        self.assertIn(edge, {(nodes[e["source"]], nodes[e["target"]]) for e in graph["edges"]})
                for prefix, domain in (("AA-", "algebra abstrakcyjna"), ("AP-", "algebra przemienna")):
                    for left, right in (("geometria algebraiczna", domain), (domain, "geometria algebraiczna")):
                        for granularity in ("module", "section", "entity"):
                            graph = bipartite_graph(con, left, right, granularity, 1, 250)
                            nodes = {n["id"]: n["module"] for n in graph["nodes"]}
                            actual = {(nodes[e["source"]], nodes[e["target"]]) for e in graph["edges"]}
                            if left == domain:
                                actual = {(b, a) for a, b in actual}
                            self.assertTrue({(s,t) for s,t in pairs if t.startswith(prefix)} <= actual)


    def test_qualified_reference_never_guesses_duplicate_owner(self):
        owners = [Owner("TOP-11", "thm:example", "top"),
                  Owner("DG-17", "thm:example", "dg")]
        decision = resolve("ALG-10", "TOP-11::thm:example", owners)
        self.assertEqual(decision.status, "external_resolved")
        self.assertEqual(decision.owner.entity_id, "top")
        missing = resolve("ALG-10", "TOP-12::thm:example", owners)
        self.assertEqual(missing.status, "missing")
        self.assertIsNone(missing.owner)
        duplicate = resolve("ALG-10", "TOP-11::thm:example", owners + [owners[0]])
        self.assertEqual(duplicate.status, "ambiguous")
        self.assertIsNone(duplicate.owner)
        self.assertEqual(resolve("ALG-10", "thm:example", owners).status, "ambiguous")

    def test_real_advanced_alg_graph_qualified_targets(self):
        expected = {
            "ALG-05": {"AA-40::aa:prz:integral-cusp-normalization",
                       "AA-18::aa:def:flat-module",
                       "TOP-29::thm:xvii-blowup-general"},
            "ALG-06": {"TOP-11::thm:przeciecie-kubek-16",
                       "TOP-29::thm:xvii-canonical",
                       "TOP-29::thm:xvii-hodge-index"},
            "ALG-07": {"TOP-11::thm:przeciecie-kubek-16",
                       "TOP-11::sec:klasy-char-16",
                       "TOP-29::ch:xvii-topologia-odmian"},
            "ALG-08": {"AA-37::aa:tw:transcendence-degree",
                       "TOP-11::thm:forma-przeciecia-16",
                       "TOP-29::thm:xvii-blowup-general"},
            "ALG-09": {"TOP-24::def:sheaf-v12",
                       "TOP-24::def:sheaf-cohom-v12",
                       "TOP-26::thm:kahler-hodge-xiv"},
            "ALG-10": {"TOP-09::thm:de-rham",
                       "TOP-11::thm:poincare-dualnosc-16",
                       "TOP-29::ch:xvii-topologia-odmian",
                       "TOP-29::thm:xvii-blowup-general",
                       "TOP-29::thm:xvii-hard-lefschetz",
                       "TOP-26::def:nearby-vanishing-xiv",
                       "TOP-26::thm:picard-lefschetz-xiv"},
        }
        modules = set(expected) | {expected_owner(src, *lab.split("::", 1))
                                   for src, labels in expected.items() for lab in labels}
        prefixes = {"algebraic_geometry": "ALG", "abstract_algebra": "AA",
                    "algebraic_topology": "TOP", "commutative_algebra": "AP"}
        books = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))["books"]
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "pl"
            for book in books:
                prefix = prefixes.get(book["id"])
                if prefix is None:
                    continue
                for path in book["chapters"]:
                    p = Path(path)
                    if prefix + "-" + p.name.split("-", 1)[0] not in modules:
                        continue
                    dest = root / p.parent.name / p.name
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copyfile(ROOT / p, dest)
            db = Path(temp) / "index.db"
            build_database(root, db, recursive=True, alias_file=ALIASES)
            with closing(sqlite3.connect(db)) as con, con:
                con.row_factory = sqlite3.Row
                rows = con.execute(
                    "SELECT r.source_document,r.target_label,r.target_document,r.status,"
                    " s.kind AS source_kind,t.kind AS target_kind"
                    " FROM references_tex r LEFT JOIN entities s ON r.source_entity=s.id"
                    " LEFT JOIN entities t ON r.target_entity=t.id"
                    " WHERE r.command='atlasref' AND r.source_document LIKE 'ALG-%'"
                ).fetchall()
                required = {(src, reading_literal(src, *lab.split("::", 1)),
                             expected_owner(src, *lab.split("::", 1)))
                            for src, labels in expected.items() for lab in labels}
                actual = {(r["source_document"], r["target_label"], r["target_document"])
                          for r in rows}
                self.assertEqual(len(required), 22)
                with patch("backend.api.db_connection", return_value=con):
                    for source in (None, "ALG-10"):
                        detail = label_detail("TOP-11::thm:poincare-dualnosc-16", source)
                        self.assertEqual(detail["document_id"], "TOP-11")
                        self.assertEqual(detail["canonical_label"], "thm:poincare-dualnosc-16")
                    with self.assertRaises(HTTPException) as error:
                        label_detail("TOP-12::thm:poincare-dualnosc-16", "ALG-10")
                    self.assertEqual(error.exception.status_code, 404)
                self.assertTrue(required <= actual)
                for r in rows:
                    if (r["source_document"], r["target_label"], r["target_document"]) in required:
                        self.assertEqual(r["status"], reference_status(r["target_label"], r["target_document"]))
                        self.assertIn(r["source_kind"], {"section", "subsection"})
                        self.assertIsNotNone(r["target_kind"])
                for prefix, domain in [("AA", "algebra abstrakcyjna"),
                                       ("TOP", "topologia algebraiczna"),
                                       ("AP", "algebra przemienna")]:
                    pairs = {(src, dst) for src, _, dst in required
                             if dst.startswith(prefix + "-")}
                    for left, right in [("geometria algebraiczna", domain),
                                        (domain, "geometria algebraiczna")]:
                        for granularity in ("module", "section", "entity"):
                            graph = bipartite_graph(con, left, right, granularity, 1, 250)
                            nodes = {n["id"]: n["module"] for n in graph["nodes"]}
                            edges = {(nodes[e["source"]], nodes[e["target"]])
                                     for e in graph["edges"]}
                            if left == domain:
                                edges = {(b, a) for a, b in edges}
                            self.assertTrue(pairs <= edges)


    def test_real_la_aa_module_and_tensor_links(self):
        expected = {
            "LA-01": {"AA-16::aa:tw:modules-free-universal"},
            "LA-02": {"AA-16::aa:def:modules-direct-sum",
                      "AA-16::aa:tw:modules-first-isomorphism"},
            "LA-03": {"AA-16::aa:tw:modules-first-isomorphism"},
            "LA-10": {"AA-18::aa:tw:tensor-universal",
                      "AA-18::aa:st:tensor-vspace-dimension",
                      "AA-18::aa:tw:tensor-right-exact"},
            "LA-22": {"AA-17::aa:tw:pid-structure",
                      "AA-17::aa:tw:smith-normal-form"},
            "LA-23": {"AA-17::aa:tw:pid-structure"},
        }
        modules = set(expected) | {canonical_owner(lab.split("::", 1)[0])
                                   for labels in expected.values() for lab in labels}
        prefixes = {"linear_algebra": "LA", "abstract_algebra": "AA"}
        books = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))["books"]
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "pl"
            for book in books:
                prefix = prefixes.get(book["id"])
                if prefix is None:
                    continue
                for path in book["chapters"]:
                    p = Path(path)
                    if prefix + "-" + p.name.split("-", 1)[0] not in modules:
                        continue
                    dest = root / p.parent.name / p.name
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copyfile(ROOT / p, dest)
            db = Path(temp) / "index.db"
            build_database(root, db, recursive=True, alias_file=ALIASES)
            with closing(sqlite3.connect(db)) as con, con:
                con.row_factory = sqlite3.Row
                required = {(src, lab, canonical_owner(lab.split("::", 1)[0]))
                            for src, labels in expected.items() for lab in labels}
                actual = {(r["source_document"], r["target_label"], r["target_document"])
                          for r in con.execute(
                              "SELECT source_document,target_label,target_document FROM references_tex "
                              "WHERE command='atlasref' AND status='external_resolved'")}
                self.assertEqual(len(required), 10)
                self.assertTrue(required <= actual)
                for granularity in ("module", "section", "entity"):
                    graph = bipartite_graph(con, "algebra liniowa", "algebra abstrakcyjna",
                                            granularity, 1, 250)
                    nodes = {n["id"]: n["module"] for n in graph["nodes"]}
                    edges = {(nodes[e["source"]], nodes[e["target"]]) for e in graph["edges"]}
                    self.assertTrue({(src, dst) for src, _, dst in required} <= edges)


if __name__ == "__main__":
    unittest.main()
