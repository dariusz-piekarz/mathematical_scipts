"""Build the canonical RTPC registration payload without activating it.

Produces a separate directory containing the book, 34 byte-identical chapter
sources, portable preamble and proposed catalogue entry. Never edits the
checkout or registers duplicate labels alongside the old active books.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "application"))
from backend.latex_parser import module_id, masked_source

STRUCTURE = ROOT / "catalog/extended_differentiation_integration_structure.json"


def build(output):
    spec = json.loads(STRUCTURE.read_text(encoding="utf-8"))
    rows = spec["chapters"]
    book = spec["book"]
    master = (ROOT / book["entrypoint"]).read_text(encoding="utf-8")
    inputs = re.findall(r"\\input\{([^}]+)\}", master)
    expected = ["../../" + r["source"] for r in rows]
    if inputs != expected or len(rows) != 34:
        raise ValueError("Canonical plan differs from master order")
    if book["chapters"] != [r["path"] for r in rows]:
        raise ValueError("Catalogue order differs from chapter plan")
    if len(set(book["chapters"])) != 34:
        raise ValueError("Duplicate canonical paths")
    if output.exists():
        raise ValueError("Output directory must not already exist")
    labels = set()
    hashes = []
    for i, row in enumerate(rows, 1):
        target = Path(row["path"])
        if module_id(target) != row["module"] or row["module"] != f"RTPC-{i:02}":
            raise ValueError(f"Incorrect canonical module: {target}")
        raw = (ROOT / row["source"]).read_bytes()
        content = masked_source(raw.decode("utf-8"))
        for label in re.findall(r"\\label\s*\{([^}]+)\}", content):
            if label in labels:
                raise ValueError(f"Duplicate label: {label}")
            labels.add(label)
        destination = output / target
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(raw)
        master = master.replace("\\input{../../" + row["source"] + "}",
                                "\\input{../../" + row["path"] + "}", 1)
        hashes.append({"module": row["module"], "source": row["source"],
                       "path": row["path"], "sha256": hashlib.sha256(raw).hexdigest()})
    if len(labels) != 682:
        raise ValueError(f"Unexpected label count: {len(labels)}")
    p = output / book["entrypoint"]
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(master, encoding="utf-8")
    template = Path("application/config/preambles/RTPC.tex")
    p = output / template
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes((ROOT / template).read_bytes())
    (output / "catalog-entry.json").write_text(json.dumps(book, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (output / "verification.json").write_text(json.dumps(
        {"chapters": len(rows), "labels": len(labels), "files": hashes,
         "status": "staged_not_registered"}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8")
    print(f"RTPC canonical payload: {len(rows)} chapters, {len(labels)} labels")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output", type=Path, required=True)
    build(p.parse_args().output.resolve())
