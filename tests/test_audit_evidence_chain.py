#!/usr/bin/env python3
"""Replay a three-revision synthetic chapter with original reports in Git."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
from audit_evidence_preservation import replay, snapshot
from audit_coverage_gate import digest
from audit_registry_view import FILES, load_snapshot

class ChainTests(unittest.TestCase):
    def test_real_chain(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td)
            def git(*args):
                return subprocess.check_output(["git","-C",td,*args]).decode().strip()
            def save(path,data):
                f=root/path
                f.parent.mkdir(parents=True,exist_ok=True)
                f.write_text(data if isinstance(data,str) else json.dumps(data),encoding="utf-8")
            def commit(message):
                git("add",".");git("commit","-qm",message)
                return git("rev-parse","HEAD")
            git("init","-q");git("config","user.name","Chain fixture");git("config","user.email","fixture@example.invalid")
            path="chapters/pl/aa/test.tex"
            for i in range(4):
                save(f"audits/fixture-{i}.md",f"synthetic report {i}")
            commit("reports")
            steps=[]
            previous=None
            for i in range(3):
                raw=f"% comment version {i}\n\\begin{{proof}}\nSynthetic proof.\n\\end{{proof}}\n"
                save(path,raw)
                git("add",path)
                sha=git("rev-parse",":"+path)
                rows={"catalog":path,"registry":{"path":path,"CI":{"status":"pass","reviewed_blob":sha},"PDF":{"status":"pass","reviewed_blob":sha}},
                      "M":{"path":path,"detail_status":"pending"},"E":{"path":path,"status":"E0"},"inventory":{"path":path,"blob":sha}}
                for k,p in FILES.items():
                    save(p,{"schema_version":1,"books":[{"id":"aa","chapters":[rows[k]]}]})
                if i:
                    save(f"audits/reconcile-{i}.md",f"synthetic reconciliation {i}")
                rev=commit(f"source version {i}")
                s,b,blobs,row=snapshot(root,rev,{"path":path})
                p=next(u for u in s["units"] if u["kind"]=="proof")
                a,z=p["range_bytes"]
                def unit(uid,kind,rs,anchors):
                    h=digest(b"".join((y-x).to_bytes(8,"big")+b[x:y] for x,y in rs))
                    return {"id":uid,"kind":kind,"ranges":rs,"content_sha256":h,"lexical_anchors":anchors,
                            "classification_report":"audits/fixture-0.md","classification_report_blob":blobs["audits/fixture-0.md"],
                            "classification_reason":"synthetic context","dependency_scope_reason":"fixture",
                            "dependency_blobs":{},"local_dependency_ids":[],"reviews":[]}
                proof=unit("proof","proof",[[a,z]],[p["occurrence_id"]])
                if i==0:
                    proof["reviews"]=[{"review_id":f"review-{j}","phase":phase,"clean":True,
                      "unit_sha256":proof["content_sha256"],"source_blob":sha,"dependency_blobs":{},
                      "report":f"audits/fixture-{j}.md","report_blob":blobs[f"audits/fixture-{j}.md"]}
                      for j,phase in enumerate(("stabilization","stabilization","skeptical_confirmation"),1)]
                context=unit("context","context",[[x,y] for x,y in ((0,a),(z,len(b))) if x<y],[])
                manifest={"schema_version":1,"revision":rev,"path":path,"source_blob":sha,"parser_version":s["parser_version"],
                          "coverage_report":"audits/fixture-0.md","coverage_report_blob":blobs["audits/fixture-0.md"],
                          "no_examples_reason":"synthetic proof-only fixture","units":[context,proof]}
                mp=f"audits/manifest-{i}.json";save(mp,manifest)
                step={"revision":rev,"manifest":mp}
                if i:
                    old_rev,old_sha,old_blobs=previous
                    rec={"before_revision":old_rev,"after_revision":rev,"before_blob":old_sha,"after_blob":sha,
                         "report":f"audits/reconcile-{i}.md","report_blob":blobs[f"audits/reconcile-{i}.md"],
                         "changed_paths":sorted(p for p in set(old_blobs)|set(blobs) if old_blobs.get(p)!=blobs.get(p)),
                         "units":{"proof":{"identity_confirmed":True,"context_unchanged":True,"dependency_scope_reviewed":True,
                                           "unresolved_impact_addressed":True,"reason":"only comment changed"}}}
                    rp=f"audits/reconciliation-{i}.json";save(rp,rec);step["reconciliation"]=rp
                step["evidence_ref"]=commit(f"manifest version {i}")
                steps.append(step);previous=(rev,sha,blobs)
            result=replay(root,steps)
            self.assertTrue(result["coverage"]["structural_evidence_complete"],result)
            proof=result["preserved_original_reviews"]["proof"]
            self.assertEqual(proof["original_revision"],steps[0]["revision"])
            self.assertEqual(len(proof["history"]),2)
            self.assertEqual(len(proof["reviews"]),3)
            with self.assertRaises(ValueError):
                replay(root,[steps[0],steps[1],steps[1]])
            with self.assertRaises(ValueError):
                replay(root,[steps[0],steps[2]])

if __name__=="__main__":
    unittest.main(verbosity=2)
