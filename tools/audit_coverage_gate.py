#!/usr/bin/env python3
"""Read-only structural audit coverage gate for newly mapped chapter evidence.

No status is awarded. Historical chapter acceptance is not rewritten.
A human/agent review must classify every byte range and document each
mathematical review. This tool verifies consistency, not mathematical truth.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from collections import defaultdict

from audit_registry_view import load_snapshot, build_view, unique_object

ROOT = Path(__file__).resolve().parents[1]
THEORY = {"definition", "theorem", "lemma", "corollary", "proposition", "proof", "remark", "argument"}
EXAMPLES = {"example", "counterexample", "example_calculation"}
KINDS = THEORY | EXAMPLES | {"context", "nonmathematical"}
LEXICAL = THEORY | {"example", "counterexample"}

def digest(raw):
    return hashlib.sha256(raw).hexdigest()

def validate(snapshot, raw, manifest, blobs, row, *, verified_preservation=None):
    issues = []
    def issue(code, **details):
        issues.append({"code": code, **details})
    def report_ok(path, sha):
        return isinstance(path, str) and path.startswith("audits/") and bool(sha) and blobs.get(path) == sha
    def dependencies_ok(deps):
        return isinstance(deps, dict) and all(isinstance(p, str) and isinstance(v, str) and blobs.get(p) == v for p, v in deps.items())
    path = snapshot["path"]
    if (manifest["schema_version"] != 1 or manifest["revision"] != snapshot["revision"]
            or manifest["path"] != path or manifest["source_blob"] != snapshot["source_blob"]
            or manifest["parser_version"] != snapshot["parser_version"]
            or blobs.get(path) != snapshot["source_blob"] or row["actual_blob"] != snapshot["source_blob"]
            or len(raw) != snapshot["source_bytes"]):
        raise ValueError("coverage input snapshot mismatch")
    # Every byte is assigned exactly once, including inline prose and structural
    # TeX. Semantic units may consist of disjoint ranges (e.g. nested examples).
    units, anchors, spans = {}, defaultdict(list), []
    for u in manifest["units"]:
        uid, kind = u["id"], u["kind"]
        if not isinstance(uid, str) or not uid or uid in units or kind not in KINDS:
            raise ValueError("invalid or duplicate semantic unit")
        units[uid] = u
        rs = u["ranges"]
        if not rs:
            raise ValueError("empty semantic unit")
        for a,b in rs:
            if type(a) is not int or type(b) is not int or not 0 <= a < b <= len(raw):
                raise ValueError("invalid semantic byte range")
            raw[a:b].decode("utf-8", errors="strict")
            spans.append((a,b,uid))
        # Frame lengths explicitly so disjoint ranges cannot hash ambiguously.
        framed = b"".join(len(raw[a:b]).to_bytes(8,"big") + raw[a:b] for a,b in sorted(rs))
        if digest(framed) != u["content_sha256"]:
            issue("unit_digest_mismatch", unit=uid)
        for anchor in u.get("lexical_anchors", []):
            anchors[anchor].append(uid)
        if not report_ok(u.get("classification_report"), u.get("classification_report_blob")):
            issue("classification_evidence_missing", unit=uid)
        if kind in {"context","nonmathematical"} and not str(u.get("classification_reason","")).strip():
            issue("context_classification_unexplained", unit=uid)
    end = 0
    for a,b,uid in sorted(spans):
        if a != end:
            issue("uncovered_or_overlapping_range", start=a, previous_end=end, unit=uid)
        end = max(end,b)
    if end != len(raw):
        issue("uncovered_tail", start=end, end=len(raw))
    lexical = {u["occurrence_id"]:u for u in snapshot["units"]}
    for anchor, ids in anchors.items():
        if anchor not in lexical:
            issue("unknown_lexical_anchor", anchor=anchor)
            continue
        a,b = lexical[anchor]["range_bytes"]
        for uid in ids:
            if not any(a <= x < y <= b for x,y in units[uid]["ranges"]):
                issue("anchor_without_contained_range", anchor=anchor, unit=uid)
    for anchor, node in lexical.items():
        kind = node["kind"]
        if kind not in LEXICAL:
            continue
        ids = anchors.get(anchor,[])
        # A proof cannot be marked as an example to evade the 2+1 path.
        compatible = {kind}
        if kind == "remark":
            compatible = {"remark","argument","example","example_calculation","counterexample"}
        if not ids or not any(units[uid]["kind"] in compatible for uid in ids):
            issue("lexical_math_unit_unmapped", anchor=anchor, kind=kind)
    # Each lexical segment inside a mathematical environment must be
    # mapped to a compatible semantic unit, including nested structural math.
    # This prevents a one-byte anchor from hiding the rest of a proof.
    ordered = sorted(spans)
    cursor = 0
    for seg in snapshot["segments"]:
        start, stop = seg["range_bytes"]
        anchor = seg["owner"]
        while anchor is not None and lexical[anchor]["kind"] not in LEXICAL:
            anchor = lexical[anchor]["parent_occurrence"]
        if anchor is None:
            continue
        kind = lexical[anchor]["kind"]
        compatible = {kind} if kind != "remark" else {"remark","argument","example","example_calculation","counterexample"}
        while cursor < len(ordered) and ordered[cursor][1] <= start:
            cursor += 1
        j = cursor
        while j < len(ordered) and ordered[j][0] < stop:
            a,b,uid = ordered[j]
            if b > start and (units[uid]["kind"] not in compatible or anchor not in units[uid].get("lexical_anchors", [])):
                issue("mathematical_segment_misclassified",anchor=anchor,unit=uid,range_bytes=[max(a,start),min(b,stop)])
            j += 1
    # Diagnostics need explicit dispositions; no inferred semantic coverage.
    dispositions = manifest.get("diagnostic_dispositions", [])
    for d in snapshot["diagnostics"]:
        matches = [x for x in dispositions if x.get("diagnostic") == d]
        if (len(matches) != 1 or not str(matches[0].get("reason","")).strip()
                or not report_ok(matches[0].get("report"), matches[0].get("report_blob"))):
            issue("unresolved_parser_diagnostic", diagnostic=d)
    if not report_ok(manifest.get("coverage_report"),manifest.get("coverage_report_blob")):
        issue("chapter_coverage_evidence_missing")
    # Each review is tied to the exact unit, whole source blob and declared
    # dependency snapshot. Existing historical exceptions are not inferred.
    shared_reviews = {}
    reused = []
    preserved = verified_preservation or {}
    for uid,u in units.items():
        if u["kind"] not in THEORY | EXAMPLES:
            continue
        deps = u.get("dependency_blobs")
        if not dependencies_ok(deps) or not str(u.get("dependency_scope_reason","")).strip():
            issue("dependency_evidence_unresolved", unit=uid)
        reviews = u.get("reviews", [])
        original_blob = snapshot["source_blob"]
        reused_record = preserved.get(uid)
        if reused_record is not None and not reviews:
            if (reused_record.get("new_source_blob") != snapshot["source_blob"]
                    or reused_record.get("unit_sha256") != u["content_sha256"]
                    or not report_ok(reused_record.get("reconciliation_report"), reused_record.get("reconciliation_report_blob"))):
                issue("preservation_record_mismatch", unit=uid)
            else:
                reviews = reused_record["reviews"]
                original_blob = reused_record["original_source_blob"]
                reused.append(uid)
        phases = []
        seen_ids = set()
        for r in reviews:
            rid = r.get("review_id")
            if not isinstance(rid,str) or not rid.strip() or rid in seen_ids:
                issue("duplicate_or_missing_review_id",unit=uid)
            else:
                seen_ids.add(rid)
                identity = (r.get("phase"),r.get("report"),r.get("report_blob"))
                if rid in shared_reviews and shared_reviews[rid] != identity:
                    issue("shared_review_identity_inconsistent",unit=uid,review_id=rid)
                shared_reviews[rid] = identity
            if (r.get("clean") is not True or r.get("unit_sha256") != u["content_sha256"]
                    or r.get("source_blob") != original_blob
                    or r.get("dependency_blobs") != deps
                    or not report_ok(r.get("report"),r.get("report_blob"))):
                issue("review_evidence_inconsistent",unit=uid,review_id=rid)
            phases.append(r.get("phase"))
        if u["kind"] in THEORY:
            expected = ["stabilization","stabilization","skeptical_confirmation"]
        elif u.get("route") == "direct_e3":
            expected = ["direct_e3_review"]
            if uid not in reused and (u.get("existing_unchanged_source_blob") != snapshot["source_blob"]
                    or not report_ok(u.get("direct_e3_eligibility_report"),u.get("direct_e3_eligibility_report_blob"))):
                issue("direct_e3_eligibility_unverified",unit=uid)
        else:
            expected = ["stabilization","skeptical_confirmation"]
        if phases != expected:
            issue("review_phase_sequence_incomplete",unit=uid,expected=expected,observed=phases)
        if len({r.get("report") for r in reviews}) != len(reviews) or len({r.get("report_blob") for r in reviews}) != len(reviews):
            issue("review_reports_not_distinct",unit=uid)
    if not any(u["kind"] in EXAMPLES for u in units.values()):
        if not str(manifest.get("no_examples_reason","")).strip():
            issue("absence_of_examples_unexplained")
    technical = {}
    for d in ("CI","PDF"):
        e = row[d]
        technical[d] = {"recorded_acceptance":e["recorded_acceptance"],"source_blob_state":e["source_blob_state"]}
        if not e["recorded_acceptance"] or e["source_blob_state"] != "same_blob":
            issue("technical_evidence_not_current",dimension=d)
    return {"revision":snapshot["revision"],"path":path,"issues":issues,
            "mapped_units":len(units),"reused_review_units":reused,"structural_evidence_complete":not issues,
            "technical_recorded_evidence":technical,"mathematical_correctness":"not_assessed",
            "dependency_completeness":"not_independently_verified","audit_status_changes":False,
            "limitations":"Validates declared coverage and evidence correspondence only. No PASS or review independence is inferred. Historical evidence is not invalidated."}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root",type=Path,default=ROOT)
    parser.add_argument("--ref",required=True)
    parser.add_argument("--manifest",type=Path,required=True)
    args = parser.parse_args()
    m = json.loads(args.manifest.read_text(encoding="utf-8"),object_pairs_hook=unique_object)
    revision,documents,blobs = load_snapshot(args.root,args.ref)
    path=m["path"]
    rows=build_view(documents,blobs)
    row=next(r for r in rows if r["path"]==path)
    raw=subprocess.check_output(["git","-C",str(args.root),"show",revision+":"+path])
    snapshot=json.loads(subprocess.check_output(["node",str(ROOT/"tools/audit_unit_extract.mjs"),str(args.root),revision,path]))
    result=validate(snapshot,raw,m,blobs,row)
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return 0 if result["structural_evidence_complete"] else 2

if __name__=="__main__":
    try:
        sys.exit(main())
    except (ValueError, KeyError, TypeError, OSError, StopIteration, subprocess.CalledProcessError) as exc:
        print(f"audit_coverage_gate: {exc}",file=sys.stderr)
        sys.exit(2)
