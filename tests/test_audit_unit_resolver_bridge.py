#!/usr/bin/env python3
"""Execution-level smoke tests for the pinned resolver bridge."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from audit_unit_resolver_bridge import attach_registry, map_references

class BridgeTests(unittest.TestCase):
    def test_exact_unicode_offset_and_alias(self):
        src = "ą😀\\atlasref{OLD-01::x}{opis}"
        target = "\\begin{lemat}\\label{x} teza\\end{lemat}"
        ss = [{"path": "a", "source_blob": "a", "commands": [
            {"command": "atlasref", "value": "OLD-01::x",
             "range_bytes": [len("ą😀".encode()), len(src.encode())]}], "units": []},
              {"path": "b", "source_blob": "b", "commands": [],
               "units": [{"range_bytes": [0, len(target.encode())],
                          "occurrence_id": "unit"}]}]
        docs = [{"id": "A", "path": "a", "content": src, "raw_exact": True},
                {"id": "B", "path": "b", "content": target, "raw_exact": True}]
        es = {"e": {"document_id": "B", "start_offset": 0}}
        rs = [{"source_document": "A", "command": "atlasref",
               "target_label": "OLD-01::x", "offset": 2, "status": "alias_resolved",
               "target_document": "B", "target_entity": "e"}]
        self.assertEqual(map_references(ss, docs, es, rs)[0]["to"], "unit")
        self.assertIsNone(map_references(ss, docs, es, rs * 2)[0]["to"])
        self.assertIsNone(map_references(ss[:1], docs, es, rs)[0]["to"])
        self.assertIsNone(map_references(ss, docs, es, [{**rs[0], "status": "included_resolved"}])[0]["to"])
        docs[0]["raw_exact"] = False
        self.assertIsNone(map_references(ss, docs, es, rs)[0]["to"])

    def test_registry_chapter_evidence_not_unit_acceptance(self):
        row = {"path": "a", "actual_blob": "blob", "book": "AA",
               **{d: {"recorded_acceptance": True} for d in ("M", "E", "CI", "PDF")}}
        s = {"path": "a", "revision": "r", "source_blob": "blob", "book": "AA"}
        self.assertFalse(attach_registry("r", [s], [row])[0]["unit_acceptance_inferred"])
        with self.assertRaises(ValueError):
            attach_registry("r", [{**s, "source_blob": "old"}], [row])

def integration():
    ref = "f0cd1cd2c2092e2d30f0a96d9efbbd547e0f94fb"
    paths = [
        "chapters/pl/abstract_algebra/01-grupy-podgrupy-i-grupy-cykliczne.tex",
        "chapters/pl/mathematical_analysis_i/01-konstrukcja-systemow-liczbowych.tex",
        "chapters/pl/algebraic_topology/01-jezyk-i-podstawowe-konstrukcje-topologiczne.tex",
    ]
    snapshots = [json.loads(subprocess.check_output(
        ["node", str(ROOT / "tools/audit_unit_extract.mjs"), str(ROOT), ref, p]))
        for p in paths]
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        ex, bridge, request = (tmp / name for name in ("extracts.json", "bridge.json", "request.json"))
        ex.write_text(json.dumps(snapshots), encoding="utf-8")
        raw = subprocess.check_output([sys.executable, str(ROOT / "tools/audit_unit_resolver_bridge.py"),
                                       "--root", str(ROOT), "--ref", ref, "--extracts", str(ex)])
        bridge.write_bytes(raw)
        b = json.loads(raw)
        assert b["revision"] == ref and len(b["registry_evidence"]) == len(paths)
        assert not b["automatic_status_changes"]
        assert all(not x["unit_acceptance_inferred"] for x in b["registry_evidence"])
        assert len(b["decisions"]) == sum(c["command"] != "label" for s in snapshots for c in s["commands"])
        assert any(d["to"] for d in b["decisions"]), "no canonical references mapped"
        request.write_text(json.dumps({"paths": paths}), encoding="utf-8")
        result = json.loads(subprocess.check_output(
            ["node", str(ROOT / "tools/audit_unit_impact.mjs"), str(ROOT), ref,
             str(request), "-", str(bridge)]))
        g = result["graph"]
        assert g["resolver_mode"] == "canonical_bridge"
        assert any(e["origin"] == "canonical_reference_candidate" for e in g["edges"])
        assert all(e["type"] == "unknown" for e in g["edges"] if e["origin"] == "canonical_reference_candidate")
        assert not result["impact"]["automatic_status_changes"]
        print(json.dumps({"canonical_candidates": sum(d["to"] is not None for d in b["decisions"]),
                          "unresolved": sum(d["to"] is None for d in b["decisions"]),
                          "registry_chapters": len(b["registry_evidence"])}))

if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(BridgeTests)
    if not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful():
        sys.exit(1)
    if "--integration" in sys.argv:
        integration()
