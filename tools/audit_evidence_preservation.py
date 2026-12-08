#!/usr/bin/env python3
"""Check preservation of explicitly mapped mathematical review evidence.

No new reviews are manufactured. Same unit bytes alone never suffice.
The reconciliation report is a declared review, not a proof of semantics.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import subprocess
import sys
from audit_registry_view import load_snapshot, build_view, unique_object
from audit_coverage_gate import validate, THEORY, EXAMPLES

ROOT = Path(__file__).resolve().parents[1]

def assess(old, new, old_result, old_blobs, new_blobs, reconciliation, *, prior_preservation=None):
    if old["path"] != new["path"] or old["parser_version"] != new["parser_version"]:
        raise ValueError("migration or parser change requires separate reconciliation")
    if not old_result["structural_evidence_complete"]:
        raise ValueError("prior mapped evidence is incomplete")
    if old["revision"] != reconciliation["before_revision"] or new["revision"] != reconciliation["after_revision"]:
        raise ValueError("reconciliation revision mismatch")
    if old["source_blob"] != reconciliation["before_blob"] or new["source_blob"] != reconciliation["after_blob"]:
        raise ValueError("reconciliation source mismatch")
    if old_result["revision"] != old["revision"] or old_result["path"] != old["path"]:
        raise ValueError("prior gate snapshot mismatch")
    report = reconciliation["report"]
    if not isinstance(report,str) or not report.startswith("audits/") or new_blobs.get(report) != reconciliation["report_blob"] or not reconciliation["report_blob"]:
        raise ValueError("missing reconciliation report")
    # Require explicit dispositions for all other changes in the pinned trees.
    # This can be grouped in one report; it is not a new mathematical audit.
    changed = {p for p in set(old_blobs)|set(new_blobs) if old_blobs.get(p)!=new_blobs.get(p)}
    listed = reconciliation["changed_paths"]
    if not isinstance(listed,list) or len(set(listed))!=len(listed) or set(listed)!=changed:
        raise ValueError("reconciliation change scope incomplete")
    previous = {u["id"]:u for u in old["units"]}
    current = {u["id"]:u for u in new["units"]}
    if len(previous)!=len(old["units"]) or len(current)!=len(new["units"]):
        raise ValueError("duplicate semantic unit id")
    assessments = reconciliation["units"]
    if not isinstance(assessments,dict) or set(assessments)-set(current):
        raise ValueError("unknown unit in reconciliation")
    accepted, pending = {}, []
    prior_preservation = prior_preservation or {}
    for uid,u in current.items():
        if u["kind"] not in THEORY | EXAMPLES:
            continue
        a, c = previous.get(uid), assessments.get(uid,{})
        reasons=[]
        inherited = prior_preservation.get(uid) if uid in old_result.get("reused_review_units",[]) else None
        if uid in old_result.get("reused_review_units",[]) and inherited is None:
            reasons.append("prior_preservation_missing")
        if inherited is not None and (a is None or inherited["new_source_blob"] != old["source_blob"] or inherited["unit_sha256"] != a["content_sha256"]):
            reasons.append("prior_preservation_mismatch")
        reviews = inherited["reviews"] if inherited is not None else (a or {}).get("reviews",[])
        history = inherited["history"] if inherited is not None else []
        eligibility = inherited.get("original_eligibility") if inherited is not None else (
            {"report":a.get("direct_e3_eligibility_report"),"blob":a.get("direct_e3_eligibility_report_blob")}
            if a and a.get("route")=="direct_e3" else None)
        if not reviews:
            reasons.append("original_reviews_missing")
        for hop in history:
            if old_blobs.get(hop["report"]) != hop["report_blob"] or new_blobs.get(hop["report"]) != hop["report_blob"]:
                reasons.append("earlier_reconciliation_changed_or_missing")
        if a is None:
            reasons.append("no_prior_mapped_unit")
        else:
            if a["kind"]!=u["kind"] or a["content_sha256"]!=u["content_sha256"]:
                reasons.append("unit_content_or_kind_changed")
            if a.get("route")!=u.get("route"):
                reasons.append("review_route_changed")
            deps=a.get("dependency_blobs")
            if not isinstance(deps,dict) or deps!=u.get("dependency_blobs") or any(old_blobs.get(p)!=b or new_blobs.get(p)!=b for p,b in (deps or {}).items()):
                reasons.append("external_dependency_changed")
            # Intra-chapter dependencies are listed by stable semantic id.
            # Compare their transitive closure, not just immediate dependencies.
            stack=[uid]; seen=set()
            while stack:
                x=stack.pop()
                if x in seen:
                    continue
                seen.add(x)
                left,right=previous.get(x),current.get(x)
                if left is None or right is None or left["kind"]!=right["kind"] or left["content_sha256"]!=right["content_sha256"]:
                    reasons.append("local_dependency_changed")
                    continue
                ld,rd=left.get("local_dependency_ids"),right.get("local_dependency_ids")
                if not isinstance(ld,list) or not isinstance(rd,list) or sorted(ld)!=sorted(rd) or len(set(ld))!=len(ld):
                    reasons.append("local_dependency_scope_unresolved")
                    continue
                ext=left.get("dependency_blobs")
                if not isinstance(ext,dict) or ext!=right.get("dependency_blobs") or any(old_blobs.get(p)!=b or new_blobs.get(p)!=b for p,b in (ext or {}).items()):
                    reasons.append("transitive_external_dependency_changed")
                stack.extend(ld)
            if a.get("route") == "direct_e3" and (not eligibility or not eligibility["blob"] or new_blobs.get(eligibility["report"]) != eligibility["blob"]):
                reasons.append("original_direct_e3_eligibility_changed")
            if any(new_blobs.get(r.get("report"))!=r.get("report_blob") for r in reviews):
                reasons.append("original_report_changed_or_missing")
        if not all(c.get(key) is True for key in ("identity_confirmed","context_unchanged","dependency_scope_reviewed","unresolved_impact_addressed")) or not str(c.get("reason","")).strip():
            reasons.append("explicit_reconciliation_missing")
        if reasons:
            pending.append({"unit":uid,"reasons":sorted(set(reasons))})
        else:
            accepted[uid]={"original_revision":inherited["original_revision"] if inherited else old["revision"],
                           "original_source_blob":inherited["original_source_blob"] if inherited else old["source_blob"],
                           "reviews":reviews,"unit_sha256":a["content_sha256"],"reconciliation_report":report,
                           "reconciliation_report_blob":reconciliation["report_blob"],
                           "original_eligibility":eligibility,
                           "history":[*history,{"before_revision":old["revision"],"after_revision":new["revision"],
                               "before_blob":old["source_blob"],"after_blob":new["source_blob"],
                               "report":report,"report_blob":reconciliation["report_blob"]}],
                           "new_source_blob":new["source_blob"]}
    return {"before_revision":old["revision"],"after_revision":new["revision"],"path":new["path"],
            "preservation_candidates":accepted,"pending":pending,
            "audit_status_changes":False,"semantic_equivalence":"reviewer_declared_not_independently_proved",
            "limitations":"Exact-byte preservation only. Chains require replay of every pinned step; technical equivalence with changed bytes and legacy unmapped evidence require separate handling. No automatic PASS."}

def read_manifest(root, revision, path):
    return json.loads(subprocess.check_output(["git","-C",str(root),"show",revision+":"+path]),object_pairs_hook=unique_object)

def snapshot(root, ref, manifest):
    rev,docs,blobs=load_snapshot(root,ref)
    path=manifest["path"]
    row=next(r for r in build_view(docs,blobs) if r["path"]==path)
    raw=subprocess.check_output(["git","-C",str(root),"show",rev+":"+path])
    extract=json.loads(subprocess.check_output(["node",str(ROOT/"tools/audit_unit_extract.mjs"),str(root),rev,path]))
    return extract,raw,blobs,row

def replay(root, steps):
    """Recompute every hop from Git; never import a claimed preservation result."""
    if not isinstance(steps,list) or len(steps)<2:
        raise ValueError("chain needs at least two snapshots")
    def pin(ref):
        return subprocess.check_output(["git","-C",str(root),"rev-parse","--verify","--end-of-options",ref+"^{commit}"]).decode().strip()
    def ancestor(a,b):
        if subprocess.run(["git","-C",str(root),"merge-base","--is-ancestor",a,b]).returncode != 0:
            raise ValueError("chain ancestry mismatch")
    previous = None
    carried = {}
    seen = set()
    for i, step in enumerate(steps):
        rev, evidence_ref = pin(step["revision"]), pin(step["evidence_ref"])
        if rev in seen:
            raise ValueError("repeated revision")
        seen.add(rev)
        ancestor(rev,evidence_ref)
        m = read_manifest(root,evidence_ref,step["manifest"])
        s,raw,blobs,row = snapshot(root,rev,m)
        result = validate(s,raw,m,blobs,row)
        if i:
            old,old_result,old_blobs,old_evidence = previous
            ancestor(old_evidence,rev)
            rec = read_manifest(root,evidence_ref,step["reconciliation"])
            permitted={"review_phase_sequence_incomplete","technical_evidence_not_current","direct_e3_eligibility_unverified"}
            if any(issue["code"] not in permitted for issue in result["issues"]):
                raise ValueError("chain mapping has unresolved coverage or evidence defects")
            hop = assess(old,m,old_result,old_blobs,blobs,rec,prior_preservation=carried)
            result=validate(s,raw,m,blobs,row,verified_preservation=hop["preservation_candidates"])
            carried={uid:hop["preservation_candidates"][uid] for uid in result["reused_review_units"]}
        if not result["structural_evidence_complete"]:
            if i<len(steps)-1:
                raise ValueError("intermediate evidence incomplete at "+rev)
        previous=(m,result,blobs,evidence_ref)
    return {"revisions": [step["revision"] for step in steps], "coverage":result,
            "preserved_original_reviews":carried,"audit_status_changes":False,
            "limitations":"All supplied hops replayed; completeness of semantic dependency declarations and review independence remain human responsibilities."}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root",type=Path,default=ROOT)
    parser.add_argument("--chain",type=Path,help="JSON array of pinned revision/evidence_ref/manifest and reconciliation paths")
    parser.add_argument("--before")
    parser.add_argument("--after")
    parser.add_argument("--old-manifest",help="tracked manifest path at old evidence commit")
    parser.add_argument("--old-evidence-ref",help="commit containing the original manifest; may follow the reviewed source commit")
    parser.add_argument("--new-manifest",type=Path)
    parser.add_argument("--reconciliation",type=Path)
    args=parser.parse_args()
    if args.chain:
        result=replay(args.root,json.loads(args.chain.read_text(encoding="utf-8"),object_pairs_hook=unique_object))
        print(json.dumps(result,ensure_ascii=False,indent=2))
        return 0 if result["coverage"]["structural_evidence_complete"] else 2
    if not all((args.before,args.after,args.old_manifest,args.old_evidence_ref,args.new_manifest,args.reconciliation)):
        parser.error("provide --chain or all one-hop arguments")
    # Resolve symbolic refs once.
    pin=lambda ref:subprocess.check_output(["git","-C",str(args.root),"rev-parse","--verify","--end-of-options",ref+"^{commit}"]).decode().strip()
    before,after=pin(args.before),pin(args.after)
    evidence_ref=pin(args.old_evidence_ref)
    for ancestor, descendant in ((before,evidence_ref),(evidence_ref,after)):
        if subprocess.run(["git","-C",str(args.root),"merge-base","--is-ancestor",ancestor,descendant]).returncode != 0:
            raise ValueError("reviewed source, evidence commit and target must follow ancestry")
    old=read_manifest(args.root,evidence_ref,args.old_manifest)
    new=json.loads(args.new_manifest.read_text(encoding="utf-8"),object_pairs_hook=unique_object)
    rec=json.loads(args.reconciliation.read_text(encoding="utf-8"),object_pairs_hook=unique_object)
    os,oraw,ob,orr=snapshot(args.root,before,old)
    ns,nraw,nb,nrr=snapshot(args.root,after,new)
    # Verify both mappings; missing new review/technical evidence is allowed
    # here, but any classification/coverage problem blocks preservation.
    old_result=validate(os,oraw,old,ob,orr)
    new_result=validate(ns,nraw,new,nb,nrr)
    permitted={"review_phase_sequence_incomplete","technical_evidence_not_current","direct_e3_eligibility_unverified"}
    if any(i["code"] not in permitted for i in new_result["issues"]):
        raise ValueError("new mapping has unresolved coverage or evidence defects")
    result=assess(old,new,old_result,ob,nb,rec)
    # Recompute preservation inside the same process, never trust an imported
    # list of candidates. A complete new set of reviews takes precedence.
    result["coverage_with_preservation"]=validate(ns,nraw,new,nb,nrr,
        verified_preservation=result["preservation_candidates"])
    result["old_evidence_commit"]=evidence_ref
    result["old_manifest_path"]=args.old_manifest
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return 0 if result["coverage_with_preservation"]["structural_evidence_complete"] else 2
if __name__=="__main__":
    try:
        sys.exit(main())
    except (ValueError,KeyError,TypeError,OSError,StopIteration,subprocess.CalledProcessError) as exc:
        print(f"audit_evidence_preservation: {exc}",file=sys.stderr)
        sys.exit(2)
