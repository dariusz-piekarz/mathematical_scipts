"""Exercise the future DT/HA layout with the real Atlas resolver, without activation."""
import json
from contextlib import closing
from pathlib import Path
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import unittest

from backend.latex_parser import build_database, module_id

ROOT = Path(__file__).resolve().parents[2]


class DistributionHarmonicSplitTest(unittest.TestCase):
    def test_planned_module_ids_and_aliases(self):
        plan = json.loads((ROOT / "catalog/distribution_harmonic_split_plan.json")
                          .read_text(encoding="utf-8"))
        self.assertIn(plan["status"], ("staged_preflight", "active"))
        active = plan["status"] == "active"
        report = json.loads(subprocess.check_output(
            [sys.executable, str(ROOT / "tools/audit_distribution_harmonic_split.py")],
            cwd=ROOT, text=True, encoding="utf-8"))
        rows = [r for r in plan["chapters"] if r["target_path"]]
        self.assertEqual(report["active_counts"], {
            prefix: sum(r["new_document"].startswith(prefix+"-") for r in rows)
            for prefix in ("DT","HA")})
        self.assertEqual(report["status"], "active_pass" if active else "preflight_pass")
        aliases = report["new_or_retargeted_dt_aliases"]
        self.assertTrue(aliases)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "pl"
            for row in rows:
                dst = root / Path(row["target_path"]).parent.name / Path(row["target_path"]).name
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ROOT / row["target_path" if active else "source_path"], dst)
                self.assertEqual(module_id(dst), row["new_document"])
            probe = root / "measure_theory" / "99-dt-ha-alias-probe.tex"
            probe.parent.mkdir(parents=True)
            probe.write_text(
                r"\section{Kontrola aliasów DT/HA}" + "\n" +
                "\n".join(r"\atlasref{" + a["old_document"] + "::" +
                          a["old_label"] + "}{Kontrola}" for a in aliases),
                encoding="utf-8")
            alias_path = Path(tmp) / "aliases.json"
            alias_path.write_text(json.dumps({"qualified_label_aliases": aliases}),
                                  encoding="utf-8")
            db = Path(tmp) / "index.db"
            build_database(root, db, alias_path, recursive=True)
            with closing(sqlite3.connect(db)) as con:
                domains = dict(con.execute("SELECT id,domain FROM documents"))
                for row in rows:
                    identifier = row["new_document"]
                    expected = ("teoria dystrybucji" if identifier.startswith("DT-")
                                else "analiza harmoniczna")
                    self.assertEqual(domains[identifier], expected, identifier)
                actual = con.execute(
                    "SELECT target_label,status,target_document,target_entity "
                    "FROM references_tex WHERE source_document='ME-99' "
                    "AND command='atlasref'").fetchall()
                self.assertEqual(len(actual), len(aliases))
                by_key = {r[0]: r[1:] for r in actual}
                self.assertEqual(len(by_key), len(aliases))
                for a in aliases:
                    key = a["old_document"] + "::" + a["old_label"]
                    with self.subTest(alias=key):
                        status, owner, entity = by_key[key]
                        self.assertEqual(status, "alias_resolved")
                        self.assertEqual(owner, a["target_document"])
                        self.assertIsNotNone(entity)
                        self.assertEqual(con.execute(
                            "SELECT entity_id FROM label_occurrences "
                            "WHERE document_id=? AND name=?",
                            (owner, a["target_label"])).fetchall(), [(entity,)])
                if "DT-24" in domains:
                    for label in ("def:dt-hankel-transform", "thm:dt-hankel-plancherel"):
                        refs = con.execute(
                            "SELECT status,target_document,target_entity FROM references_tex "
                            "WHERE source_document='DT-24' AND command='atlasref' "
                            "AND target_label=?",
                            ("DT-15::" + label,)).fetchall()
                        self.assertEqual(len(refs), 1, (label, refs))
                        status, owner, entity = refs[0]
                        self.assertIn(status, ("resolved", "external_resolved", "included_resolved"))
                        self.assertEqual(owner, "DT-15")
                        self.assertIsNotNone(entity)
                if "DT-25" in domains:
                    targets = (
                        ("DT-24", "def:dt-laplace-two"),
                        ("DT-09", "thm:dt-fourier-l1-inversion"),
                        ("DT-11", "prop:dt-fourier-l1-l2-compat"),
                        ("DT-11", "thm:plancherel22"),
                        ("DT-24", "thm:dt-laplace-holomorphic"),
                        ("DT-24", "prop:dt-laplace-uniform-decay"),
                    )
                    for doc, label in targets:
                        refs = con.execute(
                            "SELECT status,target_document,target_entity FROM references_tex "
                            "WHERE source_document='DT-25' AND command='atlasref' "
                            "AND target_label=?",
                            (doc + "::" + label,)).fetchall()
                        self.assertEqual(len(refs), 1, (doc, label, refs))
                        status, owner, entity = refs[0]
                        self.assertIn(status, ("resolved", "external_resolved", "included_resolved"))
                        self.assertEqual(owner, doc)
                        self.assertIsNotNone(entity)
                if "DT-26" in domains:
                    targets = (
                        ("DT-10", "prop:schwartz-embeddings22", 2),
                        ("DT-06", "thm:compact-support-E25", 1),
                        ("DT-16", "thm:dt-pws-forward", 1),
                        ("DT-10", "thm:tempered-estimate22", 1),
                        ("DT-10", "def:fourier-tempered22", 1),
                        ("DT-10", "thm:fourier-auto-tempered22", 1),
                        ("DT-07", "thm:dt-convolution-proper", 1),
                        ("DT-24", "def:dt-laplace-two", 1),
                        ("DT-10", "prop:dt-tempered-fourier-l1", 1),
                        ("DT-21", "def:dt-fundamental-solution", 1),
                    )
                    for doc, label, count in targets:
                        refs = con.execute(
                            "SELECT status,target_document,target_entity FROM references_tex "
                            "WHERE source_document='DT-26' AND command='atlasref' "
                            "AND target_label=?",
                            (doc + "::" + label,)).fetchall()
                        self.assertEqual(len(refs), count, (doc, label, refs))
                        for status, owner, entity in refs:
                            self.assertIn(status, ("resolved", "external_resolved", "included_resolved"))
                            self.assertEqual(owner, doc)
                            self.assertIsNotNone(entity)
                for edge in report["cross_book_ordinary_references"]:
                    for label in edge["labels"]:
                        refs = con.execute(
                            "SELECT status,target_document,target_entity FROM references_tex "
                            "WHERE source_document=? AND target_label=?",
                            (edge["source"], label)).fetchall()
                        self.assertTrue(refs, (edge, label))
                        self.assertTrue(all(status in ("resolved", "external_resolved", "included_resolved")
                                            and owner == edge["target"] and entity is not None
                                            for status, owner, entity in refs), (edge, label, refs))


if __name__ == "__main__":
    unittest.main()
