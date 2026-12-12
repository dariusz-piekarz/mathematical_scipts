#!/usr/bin/env python3
"""Read-only, deliberately narrow retirement guard for an integrated draft."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from audit_registry_view import load_snapshot, build_view, unique_object, git, DIMENSIONS

ROOT=Path(__file__).resolve().parents[1]
LEDGER="catalog/work_assignments.json"

def inspect_scope(base,candidate,parents,diff,request,assignment,blobs,catalog,row):
    draft,target=request["draft"],request["target"]
    book=assignment["book"]
    if request["expected_revision"]!=base or parents!=[base]:
        raise ValueError("stale base or non-single-parent candidate")
    if assignment["id"]!=request["id"] or assignment["owner"]!=request["actor"]:
        raise ValueError("assignment owner mismatch")
    if draft not in assignment.get("drafts",[]) or target not in assignment["chapters"]:
        raise ValueError("draft and active target must both be reserved")
    if any(x["draft"]==draft for x in assignment.get("activations",[])):
        raise ValueError("activation still pending")
    if not (draft.startswith(f"drafts/pl/{book}/") or draft.startswith(f"sources/pl/{book}_candidate/")) or not draft.endswith(".tex"):
        raise ValueError("invalid draft namespace")
    if catalog.get(target)!=book or draft in catalog:
        raise ValueError("catalog ownership mismatch")
    if row["path"]!=target or row["book"]!=book or row["actual_blob"]!=blobs.get(target):
        raise ValueError("wrong active chapter evidence")
    if not row["inventory_matches_source"] or any(not row[d]["recorded_acceptance"] or row[d]["source_blob_state"]!="same_blob" for d in DIMENSIONS):
        raise ValueError("active chapter formal acceptance incomplete or stale")
    if not blobs.get(draft) or blobs[draft]!=blobs.get(target) or blobs[draft]!=request["integrated_blob"]:
        raise ValueError("draft and active source are not the exact integrated copy")
    if diff!=[("D",draft)]:
        raise ValueError("retirement commit must delete only the declared draft")
    report=request["report"]
    if not report.startswith("audits/"+book+"/") or not report.endswith(".md") or not request["report_blob"] or blobs.get(report)!=request["report_blob"]:
        raise ValueError("missing pinned retirement report")
    if not all(request.get(k) is True for k in ("owner_confirmed","dependencies_revalidated","historical_evidence_preserved","active_references_reviewed","retirement_approved")):
        raise ValueError("explicit retirement assessment incomplete")
    deps=request["dependency_blobs"]
    if not isinstance(deps,dict) or not str(request.get("dependency_scope_reason","")).strip() or any(not b or blobs.get(p)!=b for p,b in deps.items()):
        raise ValueError("stale or unresolved declared dependencies")
    return {"base":base,"candidate":candidate,"draft":draft,"target":target,
            "publication_check":"eligible_for_guarded_retirement",
            "write_authorized":False,"audit_status_changes":False,
            "limitations":"Formal records and declared dependency assessment checked, not mathematical correctness or exhaustiveness of references."}

def pin(root,ref):
    return git(root,"rev-parse","--verify","--end-of-options",ref+"^{commit}").decode().strip()

def inspect(root,base_ref,candidate_ref,req):
    base,docs,blobs=load_snapshot(root,base_ref)
    candidate=pin(root,candidate_ref)
    draft,target=req["draft"],req["target"]
    ledger=json.loads(git(root,"show",base+":"+LEDGER),object_pairs_hook=unique_object)
    assignment=next(a for a in ledger["active"] if a["id"]==req["id"])
    if req["expected_generation"]!=ledger["generation"]:
        raise ValueError("stale generation")
    with tempfile.TemporaryDirectory() as td:
        request=Path(td)/"preflight.json"
        request.write_text(json.dumps({**req,"changed_paths":[draft,target],"expected_blobs":{draft:req["integrated_blob"],target:req["integrated_blob"]}}),encoding="utf-8")
        check=json.loads(subprocess.check_output(["node",str(ROOT/"tools/audit_coordination.mjs"),"preflight",str(root),base,str(request)]))
        if not check["conflict_free"]:
            raise ValueError("coordination preflight blocked")
    parents=git(root,"rev-list","--parents","-n","1",candidate).decode().split()[1:]
    raw=git(root,"diff-tree","--no-commit-id","-r","--name-status","--no-renames","-z",base,candidate).decode().split("\0")
    if raw.pop()!="" or len(raw)%2:
        raise ValueError("invalid diff")
    diff=list(zip(raw[::2],raw[1::2]))
    catalog={p:b["id"] for b in docs["catalog"]["books"] for p in b["chapters"]}
    row=next(r for r in build_view(docs,blobs) if r["path"]==target)
    result=inspect_scope(base,candidate,parents,diff,req,assignment,blobs,catalog,row)
    for p in (draft,target):
        entry=git(root,"ls-tree","-z",base,"--",p).split(b"\0")[0]
        if not entry.startswith(b"100644 blob "):
            raise ValueError("retirement requires regular non-executable TeX files")
    # Verify a real ancestor that first registered the identical target.
    activation=pin(root,req["activation_revision"])
    if subprocess.run(["git","-C",str(root),"merge-base","--is-ancestor",activation,base]).returncode:
        raise ValueError("activation is not an ancestor")
    ap=git(root,"rev-list","--parents","-n","1",activation).decode().split()[1:]
    if len(ap)!=1:
        raise ValueError("activation needs a single parent")
    def blob(ref,p):
        try:
            return git(root,"rev-parse","--verify",ref+":"+p).decode().strip()
        except subprocess.CalledProcessError:
            return None
    if blob(ap[0],target) is not None or any(blob(r,p)!=req["integrated_blob"] for r,p in ((ap[0],draft),(activation,draft),(activation,target))):
        raise ValueError("historical exact activation not established")
    # Require exact active catalog ownership at activation as well.
    act_catalog=json.loads(git(root,"show",activation+":catalog/books.json"),object_pairs_hook=unique_object)
    owners=[b["id"] for b in act_catalog["books"] if target in b["chapters"]]
    if owners!=[assignment["book"]]:
        raise ValueError("historical catalog activation not established")
    # Active literal-path check is supplemental, not a parser for dynamic inputs.
    grep=subprocess.run(["git","-C",str(root),"grep","-I","-F","-l","-e",draft,base,"--","books","chapters","catalog","application/config",":(exclude)catalog/work_assignments.json"],capture_output=True,text=True)
    if grep.returncode not in (0,1):
        raise ValueError("active literal reference check failed")
    if grep.stdout.strip():
        raise ValueError("active literal references remain: "+grep.stdout.strip())
    result["activation_revision"]=activation
    result["active_literal_reference_check"]="no_exact_full_path_match"
    return result

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root",type=Path,default=ROOT)
    parser.add_argument("--base",required=True)
    parser.add_argument("--candidate",required=True)
    parser.add_argument("--request",type=Path,required=True)
    args=parser.parse_args()
    result=inspect(args.root,args.base,args.candidate,json.loads(args.request.read_text(encoding="utf-8"),object_pairs_hook=unique_object))
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return 0
if __name__=="__main__":
    try:
        sys.exit(main())
    except (ValueError,KeyError,TypeError,StopIteration,OSError,subprocess.CalledProcessError) as exc:
        print(f"audit_draft_retirement: {exc}",file=sys.stderr)
        sys.exit(2)
