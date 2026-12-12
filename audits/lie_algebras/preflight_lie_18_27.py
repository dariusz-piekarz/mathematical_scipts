"""Temporary branch-only diagnostic. No registry status changes."""
from collections import Counter
from pathlib import Path
import json
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "application"))
from backend.latex_parser import build_database

def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args])

BASE = "44e78b4dcdf376709d08987bef846d4f4df9b2d9"
assert git("rev-parse", "HEAD^").decode().strip() == BASE, "Unexpected input base"
SRC = ROOT / "chapters/pl"
DRAFT = ROOT / "drafts/pl/lie_algebras"
NEW = {f"LIE-{i:02}" for i in range(18, 28)}
drafts = sorted(DRAFT.glob("*.tex"))
assert [int(p.name[:2]) for p in drafts] == list(range(18, 28))
for p in drafts:
    assert p.read_bytes() == git("show", BASE + ":" + p.relative_to(ROOT).as_posix())
alias = ROOT / "application/config/ALIASY_PO_SCALENIACH.json"
result = {"base": BASE, "run_commit": git("rev-parse", "HEAD").decode().strip(), "errors": []}

def query(db, sql, args=()):
    with sqlite3.connect(db) as con:
        con.row_factory = sqlite3.Row
        return [dict(row) for row in con.execute(sql, args)]

def rows(db):
    return query(db, """SELECT source_document,command,target_label,offset,line,target_document,target_entity,status
                       FROM references_tex ORDER BY source_document,offset,command,target_label""")

def key(row):
    return tuple(row[k] for k in ("source_document", "offset", "command", "target_label"))

def successful(row):
    return row["status"] in {"resolved", "external_resolved", "alias_resolved", "included_resolved"}

def decision(row):
    return row["status"], row["target_document"], row["target_entity"]

with tempfile.TemporaryDirectory() as tmp:
    before, after = Path(tmp)/"before.db", Path(tmp)/"after.db"
    b = build_database(SRC, before, alias, recursive=True)
    old = rows(before)
    old_docs = {r["id"] for r in query(before, "SELECT id FROM documents")}
    assert not old_docs & NEW
    for p in drafts:
        target = SRC / "lie_algebras" / p.name
        assert not target.exists()
        shutil.copyfile(p, target)
        assert target.read_bytes() == p.read_bytes()
    a = build_database(SRC, after, alias, recursive=True)
    new = rows(after)
    new_docs = {r["id"] for r in query(after, "SELECT id FROM documents")}
    assert new_docs - old_docs == NEW and old_docs <= new_docs
    outgoing = [r for r in new if r["source_document"] in NEW]
    incoming = [r for r in new if r["source_document"] not in NEW and r["target_document"] in NEW]
    failures = [r for r in outgoing if not successful(r)]
    old_by_key = {key(r): r for r in old}
    changed = [{"before": old_by_key[key(r)], "after": r} for r in new
               if key(r) in old_by_key and decision(r) != decision(old_by_key[key(r)])]
    old_keys = set(old_by_key)
    new_keys = {key(r) for r in new if r["source_document"] not in NEW}
    labels = query(after, "SELECT name,document_id FROM label_occurrences")
    own = [r for r in labels if r["document_id"] in NEW]
    names = {r["name"] for r in own}
    collisions = [r for r in labels if r["name"] in names and r["document_id"] not in NEW]
    shared_collisions = query(after, "SELECT * FROM included_label_origins")
    shared_collisions = [r for r in shared_collisions if r.get("name", r.get("label")) in names]
    # Imports use unprefixed labels in the standalone book; inspect all native
    # label owners across the intended four-book import context.
    imports = [r for r in labels if r["document_id"].split("-")[0] in {"AA","LA","TR","LIE"}]
    import_counts = Counter(r["name"] for r in imports)
    import_conflicts = [r for r in imports if import_counts[r["name"]] > 1]
    result.update({
        "before": {k:v for k,v in b.items() if isinstance(v,(int,bool))},
        "after": {k:v for k,v in a.items() if isinstance(v,(int,bool))},
        "new_documents": sorted(new_docs-old_docs),
        "new_labels": len(own), "unique_new_labels": len(names),
        "outgoing_count": len(outgoing),
        "outgoing_status": dict(Counter(r["status"] for r in outgoing)),
        "outgoing_by_chapter": {d: dict(Counter(r["status"] for r in outgoing if r["source_document"]==d)) for d in sorted(NEW)},
        "outgoing_failures": failures,
        "incoming": incoming,
        "changed_existing_reference_decisions": changed,
        "existing_reference_keys_removed": len(old_keys-new_keys),
        "existing_reference_keys_added": len(new_keys-old_keys),
        "native_label_collisions": collisions, "included_label_collisions": shared_collisions,
        "import_native_label_conflicts": import_conflicts,
    })
    if len(own)!=287 or len(names)!=287:
        result["errors"].append("Unexpected new-label count")
    if failures or collisions or shared_collisions:
        result["errors"].append("New outgoing or label conflict")
    if old_keys != new_keys:
        result["errors"].append("Existing source reference keys changed")
    if any(successful(c["before"]) and decision(c["before"]) != decision(c["after"]) for c in changed):
        result["errors"].append("Previously resolved existing reference changed")
    # Lexical incoming scan in all tracked TeX outside the draft block.
    # This complements the actual resolver, does not replace it.
    hits = []
    tex_paths = [p for p in git("ls-tree","-r","--name-only","-z",BASE).decode().split("\0") if p.endswith(".tex")]
    for rel in tex_paths:
        if rel.startswith("drafts/pl/lie_algebras/"):
            continue
        for line_no, line in enumerate((ROOT/rel).read_text(encoding="utf-8-sig").splitlines(),1):
            line = re.split(r"(?<!\\)%", line, maxsplit=1)[0]
            for m in re.finditer(r"\\(label|ref|eqref|pageref|autoref|nameref|cref|Cref|vref|Vref|atlasref)\s*\{([^}]+)\}",line):
                raw = m.group(2)
                if raw in names or raw.split("::")[-1] in names or re.match(r"LIE-(?:18|19|2[0-7])::",raw):
                    hits.append({"path":rel,"line":line_no,"command":m.group(1),"target":raw})
    result["lexical_tex_files_scanned"] = len(tex_paths)-len(drafts)
    result["lexical_incoming_or_conflicts"] = hits
    # The worktree is ephemeral, but restore originals for transparency.
    for p in drafts:
        (SRC/"lie_algebras"/p.name).unlink()

out = ROOT / "lie-preflight.json"
out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print(json.dumps({k:v for k,v in result.items() if k not in {"incoming","changed_existing_reference_decisions","lexical_incoming_or_conflicts","import_native_label_conflicts","outgoing_failures"}},ensure_ascii=False,indent=2))
for k in ("incoming","changed_existing_reference_decisions","lexical_incoming_or_conflicts","import_native_label_conflicts","outgoing_failures"):
    print(k, len(result[k]), json.dumps(result[k][:10],ensure_ascii=False))
if result["errors"]:
    raise SystemExit(1)
