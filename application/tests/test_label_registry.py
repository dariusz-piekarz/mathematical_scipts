"""Deterministic provenance and alias tests; no canonical LaTeX edits."""
import sqlite3
from contextlib import closing
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from backend.label_registry import Owner, resolve
from backend.latex_parser import build_database, connect, module_id, read_curated_aliases
import json


class LabelRegistryTests(unittest.TestCase):
    def test_scoped_owner_before_global_duplicate(self):
        pool=[Owner("TOP-03","thm:chain","label:thm:chain"),
              Owner("DG-06","thm:chain","DG-06::label:thm:chain")]
        result=resolve("TOP-05","thm:chain",pool)
        self.assertEqual(result.status,"resolved")
        self.assertEqual(result.owner.occurrence_id,"TOP-03::thm:chain")
        self.assertEqual(resolve("DG-08","thm:chain",pool).owner.document_id,"DG-06")
        self.assertEqual(resolve("FA-01","thm:chain",pool).status,"ambiguous")

    def test_explicit_prefix_does_not_rewrite_source_label(self):
        pool=[Owner("P1-02","ch:probability"),Owner("P2-02","ch:probability")]
        result=resolve("P4-01","I-ch:probability",pool)
        self.assertEqual(result.status,"external_resolved")
        self.assertEqual(result.owner.occurrence_id,"P1-02::ch:probability")
        self.assertEqual(resolve("TOP-01","I-ch:probability",pool).status,"missing")
        self.assertEqual(resolve("P4-01","I-ch:absent",pool).status,"missing")

    def test_curated_alias_requires_real_owner_and_scope(self):
        owners=[Owner("TOP-03","thm:homotopia-homologia")]
        alias={("TOP-05","old-theorem"):("TOP-03","thm:homotopia-homologia")}
        result=resolve("TOP-05","old-theorem",owners,aliases=alias)
        self.assertEqual(result.status,"alias_resolved")
        self.assertEqual(result.owner.document_id,"TOP-03")
        self.assertEqual(resolve("DG-08","old-theorem",owners,aliases=alias).status,"missing")
        bad={("TOP-05","old-theorem"):("DG-06","thm:homotopia-homologia")}
        self.assertEqual(resolve("TOP-05","old-theorem",owners,aliases=bad).reason,"stale_alias")

    def test_qualified_migration_requires_explicit_target(self):
        old = "FA-25::thm:restriction25"
        migrated = Owner("DT-03", "thm:restriction25")
        unrelated = Owner("PDE-07", "thm:restriction25")
        pool = [migrated, unrelated]
        aliases = {("", old): ("DT-03", "thm:restriction25")}
        self.assertEqual(resolve("ME-01", old, pool).status, "missing")
        result = resolve("ME-01", old, pool, aliases=aliases)
        self.assertEqual(result.status, "alias_resolved")
        self.assertEqual(result.owner, migrated)
        original = Owner("FA-25", "thm:restriction25")
        self.assertEqual(resolve("ME-01", old, [*pool, original], aliases=aliases).owner, original)
        self.assertEqual(resolve("ME-01", old, [*pool, original, original], aliases=aliases).status, "ambiguous")
        self.assertEqual(resolve("ME-01", old, [unrelated], aliases=aliases).reason, "stale_qualified_alias")
        self.assertEqual(resolve("ME-01", old, [migrated, migrated], aliases=aliases).status, "ambiguous")
        self.assertEqual(resolve("ME-01", "FA-25::different", pool, aliases=aliases).status, "missing")

    def test_da10_prefixed_localization_reference_has_actual_owner(self):
        root = Path(__file__).resolve().parents[2]
        aliases = read_curated_aliases(root / "application/config/ALIASY_PO_SCALENIACH.json")
        source = root / "chapters/pl/differential_algebra/10-zbiory-charakterystyczne-pseudodzielenie-i-redukcja.tex"
        target = root / "chapters/pl/commutative_algebra/02-lokalizacja-pierscieni-i-modulow.tex"
        master = root / "books/pl/differential_algebra.tex"
        self.assertIn(r"\externaldocument[AA-]{abstract_algebra}", master.read_text(encoding="utf-8"))
        self.assertIn(r"\externaldocument[AP-]{commutative_algebra}", master.read_text(encoding="utf-8"))
        self.assertIn(r"\ref{AP-aa:tw:localization-saturation}", source.read_text(encoding="utf-8"))
        self.assertEqual(target.read_text(encoding="utf-8").count(r"\label{aa:tw:localization-saturation}"), 1)
        owner = Owner("AP-02", "aa:tw:localization-saturation")
        decision = resolve("DA-10", "AA-aa:tw:localization-saturation", [owner], aliases=aliases)
        self.assertEqual((decision.status, decision.owner), ("alias_resolved", owner))
        current = resolve("DA-10", "AP-aa:tw:localization-saturation", [owner], aliases=aliases)
        self.assertEqual((current.status, current.owner), ("alias_resolved", owner))
        for prefix in ("AA-", "AP-"):
            self.assertEqual(resolve("DA-11", prefix + "aa:tw:localization-saturation", [owner], aliases=aliases).status, "missing")

    def test_distribution_chapter_identifier(self):
        self.assertEqual(module_id(Path("chapters/pl/distribution_theory/03-dystrybucje.tex")), "DT-03")


class IntegratedIndexTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.root=Path(self.tmp.name)
        self.src=self.root/"chapters"/"pl"
        self.src.mkdir(parents=True)
        self.db=self.root/"data"/"app.db"

    def tearDown(self):
        self.tmp.cleanup()

    def add(self,subdir,name,body):
        folder=self.src/subdir
        folder.mkdir(exist_ok=True)
        (folder/name).write_text(body,encoding="utf-8")

    def test_index_resolves_two_domains_and_external_volume(self):
        self.add("algebraic_topology","03-chain.tex",r"\chapter{T}\label{ch:shared}")
        self.add("algebraic_topology","05-homology.tex",r"\chapter{T}\ref{ch:shared}")
        self.add("differential_geometry_and_topology","06-chain.tex",r"\chapter{D}\label{ch:shared}")
        self.add("differential_geometry_and_topology","08-homology.tex",r"\chapter{D}\ref{ch:shared}")
        self.add("probability_volume_i","02-probability.tex",r"\chapter{I}\label{ch:probability}")
        self.add("probability_volume_iv","01-statistics.tex",r"\chapter{IV}\ref{I-ch:probability}")
        results=build_database(self.src,self.db,recursive=True)
        self.assertEqual(results["ambiguous_references"],0)
        self.assertEqual(results["missing_references"],0)
        self.assertEqual(results["external_resolved_references"],1)
        with closing(connect(self.db)) as con:
            r=con.execute("SELECT source_document,target_label,target_document,status FROM references_tex ORDER BY source_document").fetchall()
            self.assertEqual([(x["source_document"],x["target_document"],x["status"]) for x in r],
                             [("DG-08","DG-06","resolved"),("P4-01","P1-02","external_resolved"),("TOP-05","TOP-03","resolved")])
            labels=con.execute("SELECT occurrence_id FROM label_occurrences WHERE name='ch:shared' ORDER BY occurrence_id").fetchall()
            self.assertEqual([x[0] for x in labels],["DG-06::ch:shared","TOP-03::ch:shared"])

    def test_curated_alias_in_actual_index(self):
        self.add("algebraic_topology","03-chain.tex",r"\chapter{T}\label{thm:actual}")
        self.add("algebraic_topology","05-homology.tex",r"\chapter{T}\ref{thm:old}")
        aliases=self.root/"aliases.json"
        aliases.write_text('{"label_aliases":[{"source_document":"TOP-05",'
                           '"original_label":"thm:old","target_document":"TOP-03",'
                           '"target_label":"thm:actual"}]}',encoding="utf-8")
        report=build_database(self.src,self.db,alias_file=aliases,recursive=True)
        self.assertEqual(report["alias_resolved_references"],1)
        with closing(connect(self.db)) as con:
            ref=con.execute("SELECT target_label,target_document,status FROM references_tex").fetchone()
            self.assertEqual((ref["target_label"],ref["target_document"],ref["status"]),
                             ("thm:old","TOP-03","alias_resolved"))
            self.assertEqual(con.execute("SELECT COUNT(*) FROM label_occurrences").fetchone()[0],1)

    def test_qualified_migration_in_actual_index(self):
        self.add("distribution_theory", "03-dystrybucje.tex", r"\section{Dystrybucje}\label{thm:restriction25}")
        self.add("measure_theory", "01-ref.tex", r"\section{Miara}\atlasref{FA-25::thm:restriction25}{Ograniczenie}")
        aliases = self.root / "aliases.json"
        row = {"old_document": "FA-25", "old_label": "thm:restriction25",
               "target_document": "DT-03", "target_label": "thm:restriction25"}
        aliases.write_text(json.dumps({"qualified_label_aliases": [row]}), encoding="utf-8")
        report = build_database(self.src, self.db, alias_file=aliases, recursive=True)
        self.assertEqual(report["alias_resolved_references"], 1)
        self.assertEqual(report["missing_references"], 0)
        with closing(connect(self.db)) as con:
            ref = con.execute("SELECT target_label,target_document,status FROM references_tex").fetchone()
            self.assertEqual(tuple(ref), ("FA-25::thm:restriction25", "DT-03", "alias_resolved"))
            self.assertEqual(con.execute("SELECT COUNT(*) FROM label_occurrences").fetchone()[0], 1)
        conflicting = {**row, "target_document": "DT-04"}
        aliases.write_text(json.dumps({"qualified_label_aliases": [row, conflicting]}), encoding="utf-8")
        with self.assertRaises(ValueError):
            read_curated_aliases(aliases)

    def test_cross_script_ambiguity_remains_visible(self):
        self.add("algebraic_topology","03-chain.tex",r"\label{ch:shared}")
        self.add("differential_geometry_and_topology","06-chain.tex",r"\label{ch:shared}")
        self.add("functional_analysis","01-uses.tex",r"\ref{ch:shared}")
        results=build_database(self.src,self.db,recursive=True)
        self.assertEqual(results["ambiguous_references"],1)
        with closing(connect(self.db)) as con:
            ref=con.execute("SELECT status,target_document FROM references_tex").fetchone()
            self.assertEqual(ref["status"],"ambiguous")
            self.assertIsNone(ref["target_document"])


if __name__ == "__main__":
    unittest.main()
