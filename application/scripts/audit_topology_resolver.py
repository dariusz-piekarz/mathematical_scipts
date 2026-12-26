"""Audit actual canonical application resolver for all AT outbound and inbound qualified references."""
from collections import Counter
from contextlib import closing
import json
from pathlib import Path
import sqlite3
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "application"))
sys.path.insert(0, str(ROOT / "tools"))
from audit_algebraic_topology_global import chapter_sequence_errors
from backend.latex_parser import build_database, read_curated_aliases

def main():
    alias_file = ROOT / "application/config/ALIASY_PO_SCALENIACH.json"
    aliases = read_curated_aliases(alias_file)
    resolved = {"resolved", "external_resolved", "alias_resolved", "included_resolved"}
    with tempfile.TemporaryDirectory() as tmp:
        db = Path(tmp) / "index.db"
        build_database(ROOT / "chapters/pl", db, alias_file, recursive=True)
        with closing(sqlite3.connect(db)) as con:
            con.row_factory = sqlite3.Row
            documents = {r[0] for r in con.execute("SELECT id FROM documents")}
            catalog = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))
            books = [b for b in catalog["books"] if b["id"] == "algebraic_topology"]
            assert len(books) == 1, "unique AT catalogue entry"
            paths = books[0]["chapters"]
            sequence_errors = chapter_sequence_errors(ROOT, paths)
            assert not sequence_errors, sequence_errors
            top = {f"TOP-{i:02d}" for i in range(len(paths))}
            assert top == {d for d in documents if d.startswith("TOP-")}, "AT catalogue/index mismatch"
            owners = {}
            for row in con.execute("SELECT document_id,name,entity_id FROM label_occurrences"):
                owners.setdefault(row["name"], {})[row["document_id"]] = row["entity_id"]
            rows = con.execute("""SELECT source_document,command,target_label,line,
                target_document,target_entity,status FROM references_tex
                ORDER BY source_document,line,id""")
            counts, errors, review = Counter(), [], []
            for row in rows:
                rec = dict(row)
                source, label, dest = rec["source_document"], rec["target_label"], rec["target_document"]
                requested = label.split("::", 1) if "::" in label else None
                qualified_alias = aliases.get(("", label))
                inbound = (dest in top or
                    (requested is not None and requested[0] in top) or
                    (qualified_alias is not None and qualified_alias[0] in top))
                if source not in top and not inbound:
                    if rec["status"] not in resolved and top.intersection(owners.get(label, {})):
                        review.append(rec)
                    continue
                counts["outbound" if source in top else "inbound"] += 1
                counts[rec["status"]] += 1
                if rec["status"] not in resolved or dest is None:
                    errors.append({**rec, "reason": "unresolved"})
                    continue
                expected = None
                if requested is not None:
                    doc, name = requested
                    if doc in owners.get(name, {}):
                        expected = (doc, name)
                    elif qualified_alias:
                        expected = qualified_alias
                elif source in top:
                    local = top.intersection(owners.get(label, {}))
                    if len(local) == 1 and rec["status"] != "included_resolved":
                        expected = (next(iter(local)), label)
                if expected is not None:
                    expected_doc, expected_name = expected
                    expected_entity = owners.get(expected_name, {}).get(expected_doc)
                    if expected_entity is None or dest != expected_doc or rec["target_entity"] != expected_entity:
                        errors.append({**rec, "reason": "wrong owner or entity", "expected": expected})
            report = {"scope": "all indexed TOP outbound and resolved or explicitly TOP inbound references; ambiguous unqualified external references with TOP candidates are listed separately",
                      "chapters": len(top), "counts": dict(counts),
                      "errors": errors, "external_unqualified_review": review}
    output = ROOT / "audits/generated/TOP_RESOLVER.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({**report, "external_unqualified_review": len(review)}, ensure_ascii=False))
    return int(bool(errors))

if __name__ == "__main__":
    raise SystemExit(main())
