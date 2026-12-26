#!/usr/bin/env python3
"""Coverage contract regression tests; no real mathematical reviews fabricated."""
from copy import deepcopy
from pathlib import Path
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
from audit_coverage_gate import validate,digest

class GateTests(unittest.TestCase):
    def setUp(self):
        self.raw=b"ctx proof example"
        self.path="chapters/pl/aa/test.tex"
        self.blobs={self.path:"source","dep.tex":"dep",
                    **{f"audits/{i}.md":f"blob{i}" for i in range(5)}}
        self.s={"revision":"r","path":self.path,"source_blob":"source","source_bytes":len(self.raw),"parser_version":"p",
                "units":[{"occurrence_id":"p","kind":"proof","range_bytes":[4,9],"parent_occurrence":None},
                         {"occurrence_id":"e","kind":"example","range_bytes":[10,17],"parent_occurrence":None}],
                "segments":[{"range_bytes":[0,4],"owner":None},{"range_bytes":[4,9],"owner":"p"},
                            {"range_bytes":[9,10],"owner":None},{"range_bytes":[10,17],"owner":"e"}],"diagnostics":[]}
        def unit(uid,kind,rs,anchors,phases):
            h=digest(b"".join((b-a).to_bytes(8,"big")+self.raw[a:b] for a,b in rs))
            return {"id":uid,"kind":kind,"ranges":rs,"content_sha256":h,"lexical_anchors":anchors,
                    "classification_report":"audits/0.md","classification_report_blob":"blob0",
                    "classification_reason":"test fixture only","dependency_blobs":{"dep.tex":"dep"},
                    "dependency_scope_reason":"fixture","reviews":[
                        {"review_id":f"review-{i}","phase":phase,"clean":True,"unit_sha256":h,
                         "source_blob":"source","dependency_blobs":{"dep.tex":"dep"},
                         "report":f"audits/{i}.md","report_blob":f"blob{i}"}
                        for i,phase in phases]}
        self.m={"schema_version":1,"revision":"r","path":self.path,"source_blob":"source","parser_version":"p",
                "coverage_report":"audits/0.md","coverage_report_blob":"blob0","units":[
                    unit("ctx","context",[[0,4],[9,10]],[],[]),
                    unit("proof","proof",[[4,9]],["p"],[(1,"stabilization"),(2,"stabilization"),(3,"skeptical_confirmation")]),
                    unit("ex","example",[[10,17]],["e"],[(1,"stabilization"),(3,"skeptical_confirmation")])]}
        self.row={"actual_blob":"source",**{k:{"recorded_acceptance":True,"source_blob_state":"same_blob"} for k in ("CI","PDF")}}
    def run_gate(self):
        return validate(self.s,self.raw,self.m,self.blobs,self.row)
    def codes(self):
        return {x["code"] for x in self.run_gate()["issues"]}
    def test_complete_structural_evidence(self):
        r=self.run_gate()
        self.assertTrue(r["structural_evidence_complete"],r["issues"])
        self.assertEqual(r["mathematical_correctness"],"not_assessed")
        self.assertFalse(r["audit_status_changes"])
    def test_missing_phase(self):
        self.m["units"][1]["reviews"].pop(1)
        self.assertIn("review_phase_sequence_incomplete",self.codes())
    def test_duplicate_review(self):
        self.m["units"][1]["reviews"][1]=deepcopy(self.m["units"][1]["reviews"][0])
        self.assertIn("duplicate_or_missing_review_id",self.codes())
    def test_stale_dependency(self):
        self.blobs["dep.tex"]="new"
        self.assertIn("dependency_evidence_unresolved",self.codes())
    def test_stale_review_and_pdf(self):
        self.m["units"][1]["reviews"][0]["source_blob"]="old"
        self.row["PDF"]["source_blob_state"]="different_blob"
        self.assertTrue({"review_evidence_inconsistent","technical_evidence_not_current"}<=self.codes())
    def test_missing_inline_coverage(self):
        self.m["units"][0]["ranges"]=[[0,3],[9,10]]
        self.assertIn("uncovered_or_overlapping_range",self.codes())
    def test_proof_disguised_as_example(self):
        self.m["units"][1]["kind"]="example"
        self.assertTrue({"lexical_math_unit_unmapped","mathematical_segment_misclassified"}<=self.codes())
    def test_diagnostic(self):
        self.s["diagnostics"]=[{"code":"unknown","range_bytes":[0,1]}]
        self.assertIn("unresolved_parser_diagnostic",self.codes())
    def test_direct_e3_needs_eligibility(self):
        u=self.m["units"][2]
        u["route"]="direct_e3"
        u["reviews"]=[{**u["reviews"][0],"review_id":"direct","phase":"direct_e3_review"}]
        self.assertIn("direct_e3_eligibility_unverified",self.codes())
        u.update(existing_unchanged_source_blob="source",direct_e3_eligibility_report="audits/0.md",direct_e3_eligibility_report_blob="blob0")
        self.assertTrue(self.run_gate()["structural_evidence_complete"])
    def test_preserved_reviews_keep_original_blob(self):
        unit=self.m["units"][2]
        original=deepcopy(unit["reviews"])
        for review in original:
            review["source_blob"]="previous"
        unit["reviews"]=[]
        record={"original_source_blob":"previous","new_source_blob":"source",
                "unit_sha256":unit["content_sha256"],"reviews":original,
                "reconciliation_report":"audits/4.md","reconciliation_report_blob":"blob4"}
        out=validate(self.s,self.raw,self.m,self.blobs,self.row,verified_preservation={"ex":record})
        self.assertTrue(out["structural_evidence_complete"],out["issues"])
        self.assertEqual(out["reused_review_units"],["ex"])
        self.assertEqual(original[0]["source_blob"],"previous")
        self.assertFalse(self.run_gate()["structural_evidence_complete"])
        record["unit_sha256"]="wrong"
        out=validate(self.s,self.raw,self.m,self.blobs,self.row,verified_preservation={"ex":record})
        self.assertFalse(out["structural_evidence_complete"])
    def test_preservation_cannot_override_new_reviews(self):
        self.m["units"][2]["reviews"].pop()
        out=validate(self.s,self.raw,self.m,self.blobs,self.row,verified_preservation={"ex":{}})
        self.assertFalse(out["structural_evidence_complete"])
        self.assertEqual(out["reused_review_units"],[])
    def test_mixed_snapshot(self):
        self.m["revision"]="other"
        with self.assertRaises(ValueError):
            self.run_gate()

if __name__=="__main__":
    unittest.main(verbosity=2)
