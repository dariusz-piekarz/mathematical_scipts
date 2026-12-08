#!/usr/bin/env python3
"""Real Git fixture for conservative draft retirement."""
from pathlib import Path
import tempfile
import json
import subprocess
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
from audit_draft_retirement import inspect
from audit_registry_view import FILES

class RetirementTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)
        self.d="drafts/pl/aa/draft.tex"
        self.t="chapters/pl/aa/02-x.tex"
        self.report="audits/aa/retirement.md"
        self.plan="docs/pl/plan.md"
        self.git("init","-q")
        self.git("config","user.name","Retirement fixture")
        self.git("config","user.email","fixture@example.invalid")
        self.save(self.d,"mathematical draft")
        self.save(self.plan,"plan")
        self.catalog(False)
        self.git("add",".")
        self.git("commit","-qm","draft")
        self.sha=self.git("rev-parse","HEAD:"+self.d)
        self.save(self.t,"mathematical draft")
        self.catalog(True)
        self.git("add",".")
        self.git("commit","-qm","exact activation")
        self.activation=self.git("rev-parse","HEAD")
        self.save(self.report,"fixture report")
        self.save("catalog/work_assignments.json",{"schema_version":1,"generation":1,"active":[{
          "id":"a","owner":"fixture","book":"aa","paths":sorted([self.d,self.t,self.plan]),
          "chapters":[self.t],"new_chapters":[],"files":[self.plan],"drafts":[self.d],
          "plan":self.plan,"acquired_revision":self.activation}]})
        self.git("add",".");self.git("commit","-qm","record evidence and owner")
        self.base=self.git("rev-parse","HEAD")
        self.req={"draft":self.d,"target":self.t,"expected_revision":self.base,
                  "id":"a","actor":"fixture","expected_generation":1,"integrated_blob":self.sha,
                  "report":self.report,"report_blob":self.git("rev-parse","HEAD:"+self.report),
                  "activation_revision":self.activation,
                  "dependency_blobs":{self.plan:self.git("rev-parse","HEAD:"+self.plan)},
                  "dependency_scope_reason":"synthetic fixture",
                  **dict.fromkeys(("owner_confirmed","dependencies_revalidated","historical_evidence_preserved","active_references_reviewed","retirement_approved"),True)}
        self.git("rm",self.d);self.git("commit","-qm","retire exact draft")
        self.candidate=self.git("rev-parse","HEAD")
    def git(self,*args):
        return subprocess.check_output(["git","-C",str(self.root),*args],stderr=subprocess.DEVNULL).decode().strip()
    def save(self,p,v):
        f=self.root/p;f.parent.mkdir(parents=True,exist_ok=True)
        f.write_text(v if isinstance(v,str) else json.dumps(v),encoding="utf-8")
    def catalog(self,active):
        t=self.t
        sha=self.sha if active else None
        rows={"catalog":t,"registry":{"path":t,"M":"verified","E":"E3",
             "CI":{"status":"pass","reviewed_blob":sha},"PDF":{"status":"pass","reviewed_blob":sha}},
             "M":{"path":t,"detail_status":"verified","reviewed_blob":sha},
             "E":{"path":t,"status":"E3","reviewed_blob":sha},"inventory":{"path":t,"blob":sha}}
        for k,p in FILES.items():
            self.save(p,{"schema_version":1,"books":[{"id":"aa","chapters":[rows[k]] if active else []}]})
    def test_exact_retirement(self):
        r=inspect(self.root,self.base,self.candidate,self.req)
        self.assertEqual(r["publication_check"],"eligible_for_guarded_retirement")
        self.assertFalse(r["write_authorized"])
        self.assertEqual(self.git("rev-parse","HEAD:"+self.t),self.sha)
        self.assertEqual(self.git("rev-parse",self.base+":"+self.d),self.sha)
    def test_stale_report(self):
        with self.assertRaises(ValueError):
            inspect(self.root,self.base,self.candidate,{**self.req,"report_blob":"wrong"})
    def test_missing_approval(self):
        with self.assertRaises(ValueError):
            inspect(self.root,self.base,self.candidate,{**self.req,"retirement_approved":False})
    def test_stale_dependency(self):
        with self.assertRaises(ValueError):
            inspect(self.root,self.base,self.candidate,{**self.req,"dependency_blobs":{self.plan:"wrong"}})
    def test_wrong_activation(self):
        with self.assertRaises(ValueError):
            inspect(self.root,self.base,self.candidate,{**self.req,"activation_revision":self.base})
    def test_hidden_extra_change(self):
        self.git("checkout","-q","--detach",self.base)
        self.git("rm",self.d)
        self.save(self.plan,"hidden edit")
        self.git("add",".");self.git("commit","-qm","extra edit")
        with self.assertRaises(ValueError):
            inspect(self.root,self.base,"HEAD",self.req)

if __name__=="__main__":
    unittest.main(verbosity=2)
