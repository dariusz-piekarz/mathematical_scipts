"""Build the chapter audit wrapper from the actual AF inventory."""
import argparse
import json
import os
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "books/pl/functional_analysis.tex"


def prepare(chapter):
    catalog = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))
    active = any(b["id"] == "distribution_theory" for b in catalog["books"])
    book = BOOK.read_text(encoding="utf-8")
    assert book.count(r"\begin{document}") == 1
    pre = book.split(r"\begin{document}", 1)[0]
    inputs = re.findall(r"\\input\{(\.\./\.\./chapters/pl/functional_analysis/[^}]+)\}", book)
    ids = [f"{i:02d}" for i in range(1,16)] + ["15A","15B"] + [f"{i:02d}" for i in range(16,34)]
    if active:
        ids = [i for i in ids if not (i.isdigit() and 17 <= int(i) <= 25)]
    migration = json.loads((ROOT / "catalog/operator_theory_migration.json").read_text(encoding="utf-8"))
    if migration["status"] in {"active_pending_validation", "active"}:
        ids.remove("29")
    af30 = json.loads((ROOT / "catalog/operator_theory_af30_preflight.json").read_text(encoding="utf-8"))
    if af30["status"] in {"active_pending_validation", "active"}:
        ids.remove("30")
    af31 = json.loads((ROOT / "catalog/operator_theory_af31_preflight.json").read_text(encoding="utf-8"))
    if af31["status"] in {"active_pending_validation", "active"}:
        ids.remove("31")
    spectral = json.loads((ROOT / "catalog/operator_theory_af32_af33_preflight.json").read_text(encoding="utf-8"))
    for row in spectral["migrations"]:
        if row["status"] in {"active_pending_validation", "active"}:
            ids.remove(row["source_document"].split("-")[1])
    if any(b["id"] == "extended_differentiation_integration" for b in catalog["books"]):
        ids = [i for i in ids if i not in {"14", "15", "15A", "15B"}]
    if any(b["id"] == "function_space_geometry" for b in catalog["books"]):
        ids.remove("16")
    active_book = next(b for b in catalog["books"] if b["id"] == "functional_analysis" and b["language"] == "pl")
    assert [str(Path(p).relative_to("../..")) for p in inputs] == active_book["chapters"]
    actual = [Path(p).name.split("-", 1)[0] for p in inputs]
    assert actual == ids, (actual, ids)
    # The last three historical audits deliberately use the full book.
    count = len(ids) if chapter >= 31 else ids.index(f"{chapter:02d}") + 1
    body = r"\begin{document}" + "\n"
    body += "\n".join(r"\input{" + name + "}" for name in inputs[:count])
    body += "\n" + r"\end{document}" + "\n"
    (BOOK.parent / f"functional_analysis_ch{chapter:02d}_context_ci.tex").write_text(
        pre + body, encoding="utf-8")
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as out:
            out.write(f"dt_active={'true' if active else 'false'}\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("chapter", type=int, choices=range(26,34))
    prepare(parser.parse_args().chapter)
