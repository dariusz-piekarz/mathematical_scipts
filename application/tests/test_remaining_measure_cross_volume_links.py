"""Regression for remaining measure theory chapters and cross-volume references."""
from contextlib import closing
import json
from pathlib import Path
import shutil
import sqlite3
import tempfile
import unittest

from tests.canonical_migration_fixture import ALIASES, canonical_owner, assert_reference_targets
from backend.api import bipartite_graph
from backend.latex_parser import build_database, module_id

ROOT = Path(__file__).resolve().parents[2]
EXPECTED = {
    "ME-01": {"GT-19::def:topog-polskie-borel", "LST-08::def:image-preimage"},
    "ME-02": {"LST-03::def:set-liminf-limsup"},
    "ME-03": {"P1-02::ch:probability"},
    "ME-04": {"AM1-20::ma1:thm:cantor-properties", "LST-26::def:choice"},
    "ME-05": {"GT-04::def:topog-iloczyn", "GT-19::def:topog-polskie"},
    "ME-06": {"AM1-08::ma1:def:liminf-limsup"},
    "ME-07": {"P1-05::ch:expectation"},
    "ME-08": {"AM1-30::ma1:thm:riemann-darboux-equivalence"},
    "ME-10": {"GT-05::thm:topog-tietze", "DT-01::lem:cutoffs17"},
    "ME-11": {"AM1-33::ma1:thm:parameter-differentiation"},
    "ME-12": {"P1-02::ch:probability"},
    "ME-16": {"FA-12::def:banach12"},
    "ME-17": {"P3-08::ch:girsanov"},
    "ME-19": {"P4-01::ch:eksperyment"},
    "ME-24": {"LA-12::thm:lin12-cauchy-schwarz"},
    "GMT-16": {'ME-16::thm:complete-measures-16', 'RTPC-27::rtpc:ch:vector-measures-comparison', 'PDE-07::sec:pde7-def', 'ME-21::thm:riesz-complex-21', 'RTPC-03::ma1:thm:bv-banach', 'DT-03::def:distribution19', 'PDE-07::def:pde7-derivative', 'ME-16::it:thm:stieltjes-signed-bv', 'PDE-09::def:pde9-Wkp', 'ME-18::thm:RN-sigfin-18', 'ME-17::ex:cantor-measure-17'},
    "GMT-18": {'DG-11::ch:metryka-riemannowska', 'RTPC-16::rtpc:def:pfeffer-r'},
    "GMT-32": {"LA-14::thm:lin14-real-spectral"},
    "GMT-31": {"DG-11::eq:dywergencja-lokalna"},
    "GMT-30": {"ME-18::cor:RN-lebesgue-sum-18", "DG-12::thm:levi-civita", "DG-10::thm:stokes-formy", "ME-14::thm:holder-14"},
    "GMT-29": {"ME-21::thm:riesz-positive-21", "RRZ-21::rrz:thm:maximal-flow", "RRZ-10::rrz:thm:nonautonomous-flow-derivatives"},
    "GMT-28": {"GWY-04::gwy:thm:firm-projection", "DG-10::thm:lemat-poincare-formy", "DG-10::thm:stokes-formy"},
    "GMT-27": {"FA-06::thm:hb-normed", "ME-12::thm:fubini-12", "ME-12::thm:tonelli-12"},
    "GMT-26": {"ME-12::thm:fubini-12", "ME-18::cor:RN-lebesgue-sum-18", "ME-08::thm:fatou"},
    "GMT-25": {"ME-20::thm:lch-secondcountable-radon-20"},
    "GMT-24": {"DG-10::thm:stokes-formy", "ME-21::thm:riesz-complex-21", "ME-18::thm:RN-complex-18"},
    "GMT-23": {'RTPC-27::rtpc:ch:vector-measures-comparison', 'RTPC-28::rtpc:ex:BV-gradient-polar', 'GWY-17::gwy:thm:brunn-minkowski', 'DG-15::thm:sard', 'GWY-14::gwy:def:hausdorff-metric'},
    "GMT-15": {"FA-13::thm:riesz-hilbert13", "GRTOP-07::thm:haar-main-23"},
}


class RemainingMeasureCrossVolumeLinks(unittest.TestCase):
    def test_canonical_references_and_graph(self):
        am1_owners = {"AM1-20::ma1:thm:cantor-properties": "AM1-20",
                      "AM1-30::ma1:thm:riemann-darboux-equivalence": "AM1-30",
                      "AM1-33::ma1:thm:parameter-differentiation": "AM1-33"}
        required = {(canonical_owner(src), lab, am1_owners.get(lab, canonical_owner(lab.split("::", 1)[0])))
                    for src, labels in EXPECTED.items() for lab in labels}
        self.assertEqual(len(required), 61)
        wanted = {canonical_owner(src) for src in EXPECTED} | {dst for _, _, dst in required}
        catalog = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "pl"
            copied = set()
            for book in catalog["books"]:
                for filename in book["chapters"]:
                    p = Path(filename)
                    mid = module_id(p)
                    if mid not in wanted:
                        continue
                    dest = root / p.parent.name / p.name
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copyfile(ROOT / p, dest)
                    copied.add(mid)
            self.assertEqual(copied, wanted)
            db = Path(temp) / "index.db"
            build_database(root, db, recursive=True, alias_file=ALIASES)
            with closing(sqlite3.connect(db)) as con, con:
                con.row_factory = sqlite3.Row
                found = {(r["source_document"], r["target_label"], r["target_document"])
                         for r in con.execute(
                             "SELECT source_document,target_label,target_document FROM references_tex "
                             "WHERE command='atlasref' AND status IN ('external_resolved','alias_resolved')")}
                self.assertFalse(required - found, required - found)
                assert_reference_targets(self, con, required)
                domains = {r["id"]: r["domain"] for r in con.execute("SELECT id,domain FROM documents")}
                for left, right in sorted({tuple(sorted((domains[s], domains[t])))
                                           for s, _, t in required}):
                    pairs = {(s, t) if domains[s] == left else (t, s)
                             for s, _, t in required if {domains[s], domains[t]} == {left, right}}
                    for granularity in ("module", "section", "entity"):
                        for a, b in ((left, right), (right, left)):
                            graph = bipartite_graph(con, a, b, granularity, 1, 250)
                            nodes = {n["id"]: n["module"] for n in graph["nodes"]}
                            actual = {(nodes[e["source"]], nodes[e["target"]]) for e in graph["edges"]}
                            if a != left:
                                actual = {(t, s) for s, t in actual}
                            self.assertFalse(pairs - actual, (a, b, granularity, pairs - actual))
