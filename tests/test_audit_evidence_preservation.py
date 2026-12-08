#!/usr/bin/env python3
"""Synthetic evidence preservation regressions; no fabricated real reviews."""
from copy import deepcopy
from pathlib import Path
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
from audit_evidence_preservation import assess

class PreservationTests(unittest.TestCase):
    def setUp(self):
        def unit(i,kind,ds):
            return {"id":i,"kind":kind,"content_sha256":"hash-"+i,
                    "local_dependency_ids":ds,"dependency_blobs":{"external.tex":"ext"},
                    "reviews":[{"review_id":"old-"+i,"report":"audits/old.md","report_blob":"old-report"}]}
        self.old={"path":"a.tex","revision":"a","source_blob":"old","parser_version":"v",
                  "units":[unit("a","proof",["b"]),unit("b","lemma",["c"]),unit("c","definition",[]),unit("d","example",[])]}
        self.new=deepcopy(self.old)
        self.new.update(revision="b",source_blob="new")
        self.new["units"][2]["content_sha256"]="changed"
        self.ob={"a.tex":"old","external.tex":"ext","audits/old.md":"old-report"}
        self.nb={**self.ob,"a.tex":"new","audits/reconcile.md":"reconcile"}
        self.result={"structural_evidence_complete":True,"revision":"a","path":"a.tex"}
        self.rec={"before_revision":"a","after_revision":"b","before_blob":"old","after_blob":"new",
                  "report":"audits/reconcile.md","report_blob":"reconcile","changed_paths":["a.tex","audits/reconcile.md"],
                  "units":{u["id"]:{k:True for k in ("identity_confirmed","context_unchanged","dependency_scope_reviewed","unresolved_impact_addressed")} | {"reason":"synthetic fixture"} for u in self.new["units"]}}
    def run_check(self):
        return assess(self.old,self.new,self.result,self.ob,self.nb,self.rec)
    def test_only_unaffected_unit_preserved(self):
        r=self.run_check()
        self.assertEqual(list(r["preservation_candidates"]),["d"])
        self.assertEqual({x["unit"] for x in r["pending"]},{"a","b","c"})
        self.assertEqual(r["preservation_candidates"]["d"]["reviews"],self.old["units"][3]["reviews"])
        self.assertFalse(r["audit_status_changes"])
    def test_context_not_confirmed(self):
        self.rec["units"]["d"]["context_unchanged"]=False
        self.assertFalse(self.run_check()["preservation_candidates"])
    def test_dependency_changed(self):
        self.nb["external.tex"]="changed"
        self.rec["changed_paths"].append("external.tex")
        self.assertFalse(self.run_check()["preservation_candidates"])
    def test_missing_dependency_scope(self):
        del self.new["units"][3]["local_dependency_ids"]
        self.assertFalse(self.run_check()["preservation_candidates"])
    def test_report_changed(self):
        self.nb["audits/old.md"]="altered"
        self.rec["changed_paths"].append("audits/old.md")
        self.assertFalse(self.run_check()["preservation_candidates"])
    def test_unlisted_parallel_change(self):
        self.nb["other.tex"]="new"
        with self.assertRaises(ValueError):
            self.run_check()
    def test_incomplete_prior_evidence(self):
        self.result["structural_evidence_complete"]=False
        with self.assertRaises(ValueError):
            self.run_check()
    def test_parser_version_change(self):
        self.new["parser_version"]="v2"
        with self.assertRaises(ValueError):
            self.run_check()
    def test_mismatched_reconciliation(self):
        self.rec["after_blob"]="other"
        with self.assertRaises(ValueError):
            self.run_check()
    def test_two_hops_preserve_original_source_and_all_reports(self):
        first=self.run_check()["preservation_candidates"]
        self.assertEqual(list(first),["d"])
        second=deepcopy(self.new)
        second.update(revision="c",source_blob="latest")
        second["units"][3]["reviews"]=[]
        current=deepcopy(second)
        old=deepcopy(self.new)
        old["units"][3]["reviews"]=[]
        nb={**self.nb,"a.tex":"latest","audits/reconcile2.md":"second"}
        rec=deepcopy(self.rec)
        rec.update(before_revision="b",after_revision="c",before_blob="new",after_blob="latest",
                   report="audits/reconcile2.md",report_blob="second",changed_paths=["a.tex","audits/reconcile2.md"])
        result={"structural_evidence_complete":True,"revision":"b","path":"a.tex","reused_review_units":["d"]}
        out=assess(old,current,result,self.nb,nb,rec,prior_preservation=first)
        d=out["preservation_candidates"]["d"]
        self.assertEqual(d["original_revision"],"a")
        self.assertEqual(d["original_source_blob"],"old")
        self.assertEqual(len(d["history"]),2)
        self.assertEqual(d["reviews"],self.old["units"][3]["reviews"])
        # A missing prior receipt or modified reconciliation must fail closed.
        out=assess(old,current,result,self.nb,nb,rec)
        self.assertNotIn("d",out["preservation_candidates"])
        nb["audits/reconcile.md"]="changed"
        rec["changed_paths"].append("audits/reconcile.md")
        out=assess(old,current,result,self.nb,nb,rec,prior_preservation=first)
        self.assertNotIn("d",out["preservation_candidates"])
    def test_missing_original_identity(self):
        del self.rec["units"]["d"]
        self.assertFalse(self.run_check()["preservation_candidates"])

if __name__=="__main__":
    unittest.main(verbosity=2)
