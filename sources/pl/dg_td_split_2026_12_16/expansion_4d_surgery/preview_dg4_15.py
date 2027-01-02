#!/usr/bin/env python3
"""Isolated DG4-15 preview, not production resolver or CI.

Run from repository root:
  python sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/preview_dg4_15.py \
    --root . --out /tmp/dg4-15-preview
Uses the current DG preamble and the literal atlasref print fallback from LA.
The local target check checks exact catalog chapter + label, not Atlas indexing.
"""
import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--root", required=True, type=Path)
parser.add_argument("--out", required=True, type=Path)
args = parser.parse_args()
root, out = args.root.resolve(), args.out.resolve()
out.mkdir(parents=True, exist_ok=True)
chapter = "sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/DG4-15-geometria-symplektyczna-krzywe-i-minimalnosc.tex"
dg = "books/pl/differential_geometry_and_topology.tex"
la = "books/pl/linear_algebra.tex"
catalog = "catalog/books.json"
listings = "latex/pl/code-listings.tex"

def read(path):
    return (root / path).read_text(encoding="utf-8")

def blob(path):
    data = (root / path).read_bytes()
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()

def require(condition, message):
    if not condition:
        raise SystemExit(message)

source = read(chapter)
labels = re.findall(r"\\label\{([^}]+)\}", source)
refs = re.findall(r"\\ref\{([^}]+)\}", source)
require(len(set(labels)) == len(labels), "duplicate local labels")
require(set(refs) <= set(labels), "unresolved local reference")
atlasrefs = re.findall(r"\\atlasref\{([^}]+)\}", source)
books = {book["id"]: book for book in json.loads(read(catalog))["books"]}
prefixes = {"TOP": "algebraic_topology", "DG": "differential_geometry_and_topology", "GW": "graph_and_knot_theory", "ALG": "algebraic_geometry"}
plan_path = str(Path(chapter).parent / "expansion.json")
plan = json.loads(read(plan_path))
pinned = plan["draft_dg4_15"]["dependency_blobs"]
require(blob(chapter) == plan["draft_dg4_15"]["source_blob"], "chapter differs from S3/R3 blob")
for path, expected in pinned.items():
    require(blob(path) == expected, f"changed pinned dependency: {path}")
provisionals = {
    "DG4-13": str(Path(chapter).parent / "DG4-13-nierownosci-adjunkcji-i-klasy-podstawowe.tex"),
    "TD4-16": str(Path(chapter).parent / "TD4-16-sumy-wzdluz-powierzchni-i-chirurgia-luttingera.tex"),
    "TD4-17": str(Path(chapter).parent / "TD4-17-rozwloknienia-lefschetza-monodromia-i-powierzchnie-eliptyczne.tex"),
}
targets = []
for key in atlasrefs:
    qualified, label = key.split("::", 1)
    prefix, number = qualified.rsplit("-", 1)
    # DG4/TD4 provisional targets are explicitly pinned, not yet catalog entries.
    # Never claim the production resolver recognizes them.
    if qualified in provisionals:
        path = provisionals[qualified]
        require(path in pinned, f"{qualified} not pinned")
        target_scope = "provisional"
    else:
        book = books[prefixes[prefix]]
        paths = [p for p in book["chapters"] if Path(p).name.startswith(f"{number}-")]
        require(len(paths) == 1, f"ambiguous catalog chapter for {key}")
        path = paths[0]
        target_scope = "catalog"
    require(path in pinned, f"unaccounted target: {key}")
    target_labels = re.findall(r"\\label\{([^}]+)\}", read(path))
    require(target_labels.count(label) == 1, f"missing/ambiguous label: {key}")
    targets.append({"key": key, "path": path, "blob": blob(path), "scope": target_scope})

master = read(dg)
require(master.count(r"\begin{document}") == 1, "unexpected DG master structure")
preamble = master.split(r"\begin{document}", 1)[0]
def listings_block(source_text):
    body = source_text.split("% BEGIN GLOBAL CODE LISTINGS", 1)[1]
    return body.split("\n", 1)[1].split("% END GLOBAL CODE LISTINGS", 1)[0].strip()

canonical = listings_block(read(listings))
generated = listings_block(preamble)
require(generated == canonical, "DG listings block differs from canonical file")
fallback = r"\providecommand{\atlasref}[2]{#2}"
require(fallback in read(la).split(r"\begin{document}", 1)[0], "LA fallback not found")
# Use the actual chapter without textual rewriting. Chapter number is for preview only.
require(not any(c in str(root / chapter) for c in "{}%#\n"), "unsafe TeX path")
tex = (preamble + fallback + "\n" + r"\begin{document}" + "\n"
       + r"\setcounter{chapter}{14}" + "\n"
       + r"\input{" + (root / chapter).as_posix() + "}\n"
       + r"\end{document}" + "\n")
(out / "DG4-15-preview.tex").write_text(tex, encoding="utf-8")
result = subprocess.run(
    ["latexmk", "-pdf", "-halt-on-error", "-interaction=nonstopmode",
     "-file-line-error", "-recorder", "DG4-15-preview.tex"],
    cwd=out, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
)
(out / "latexmk-output.txt").write_text(result.stdout, encoding="utf-8")
require(result.returncode == 0, "latexmk failed: see latexmk-output.txt")
log = (out / "DG4-15-preview.log").read_text(encoding="utf-8", errors="replace")
bad = [line for line in log.splitlines() if re.search(
    r"undefined references|Reference .* undefined|multiply defined|Label\(s\) may have changed|^!|Overfull|Missing character|LaTeX Error|Package .* Error", line, re.I)]
require(not bad, "unresolved final log diagnostics: " + "\n".join(bad))
pdf = out / "DG4-15-preview.pdf"
require(pdf.is_file() and pdf.stat().st_size > 0, "no preview PDF")
info = subprocess.check_output(["pdfinfo", str(pdf)], text=True)
pages = int(re.search(r"^Pages:\s+(\d+)", info, re.M).group(1))
aux = (out / "DG4-15-preview.aux").read_text(encoding="utf-8")
for label in labels:
    require(aux.count(r"\newlabel{" + label + "}") == 1, f"missing/duplicate AUX label: {label}")
pdftext = subprocess.check_output(["pdftotext", "-layout", str(pdf), "-"], text=True)
page_texts = pdftext.split("\f")
if not page_texts[-1].strip():
    page_texts.pop()
require(len(page_texts) == pages and all(p.strip() for p in page_texts), "empty/missing PDF page")
require("??" not in pdftext and "\ufffd" not in pdftext, "replacement/unresolved marker in PDF")
receipt = {
    "scope": "isolated preview; no production CI/resolver or formal acceptance",
    "inputs": {path: blob(path) for path in (chapter, dg, la, catalog, listings)},
    "label_count": len(labels),
    "local_ref_occurrences": len(refs),
    "atlasref_targets": targets,
    "distinct_atlasref_target_count": len({t["key"] for t in targets}),
    "pinned_dependencies": pinned,
    "aux_labels_resolved": len(labels),
    "nonempty_extractable_pages": len(page_texts),
    "latexmk": "pass",
    "final_log_blocking_diagnostics": bad,
    "pages": pages,
    "pdf_sha256": hashlib.sha256(pdf.read_bytes()).hexdigest(),
    "log_sha256": hashlib.sha256((out / "DG4-15-preview.log").read_bytes()).hexdigest(),
    "aux_sha256": hashlib.sha256((out / "DG4-15-preview.aux").read_bytes()).hexdigest(),
    "fls_sha256": hashlib.sha256((out / "DG4-15-preview.fls").read_bytes()).hexdigest(),
}
(out / "preview-receipt.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
print(json.dumps(receipt, indent=2))

