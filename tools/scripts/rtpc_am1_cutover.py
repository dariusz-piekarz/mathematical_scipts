"""Materialize the first RTPC cutover in an isolated integration checkout.

Retire AM1 36–43, preserve the classical Lebesgue chapter, and produce the
canonical RTPC book plus AM1 cross-book imports. This is a trial checkout,
not a mutation of the integration branch. Other owners are not retired yet.
"""
from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

from rtpc_migration_references import ROOT, inventory, masked_source, LABEL
from rtpc_registration_payload import build

AM1 = "chapters/pl/mathematical_analysis_i/"
MASTER = "books/pl/mathematical_analysis_i.tex"
RTPC = "books/pl/extended_differentiation_integration.tex"
CAT = "catalog/books.json"
APPROVED_BLOBS = {
    "42-calka-kurzweila-stieltjesa.tex": "f90fe2357c598a4bcb4577d7622a3884a3cc2df2",
    "43-rachunek-calek-cechowanych.tex": "59fe2a436ffd56d9ff0ae7022dbd3addcaaeb75e",
}


def replace_exact(s, old, new, n=1):
    if s.count(old) != n:
        raise ValueError(f"Expected {n} occurrences of {old!r}, found {s.count(old)}")
    return s.replace(old, new)


def save(path, s):
    path.write_text(s, encoding="utf-8")


def cutover(source):
    if source == ROOT or ROOT not in source.parents:
        raise ValueError("Use a separate nested CI integration checkout")
    if subprocess.check_output(["git", "-C", str(source), "status", "--porcelain"], text=True).strip():
        raise ValueError("Integration checkout must be clean")
    data = inventory(ROOT, source)
    if data["bad_destinations"] or data["missing_origin_assignments"] or data["missing_source_definitions"]:
        raise ValueError("Inventory has unresolved owners")
    manifest = json.loads((ROOT / "catalog/extended_differentiation_integration_migration.json").read_text(encoding="utf-8"))
    retiring = {r["source_path"]: r for r in manifest["staged"] if r["source_path"].startswith(AM1)}
    if len(retiring) != 8:
        raise ValueError("Expected AM1 36–43")
    for path, row in retiring.items():
        sha = subprocess.check_output(["git", "-C", str(source), "hash-object", path], text=True).strip()
        if sha not in {row["source_blob"], APPROVED_BLOBS.get(Path(path).name)}:
            raise ValueError(f"Unreconciled source revision: {path} {sha}")
    labels = {row["label"]: row for row in data["mapping"] if set(row["old_sources"]) & retiring.keys()}
    if len(labels) != 205:
        raise ValueError("Unexpected AM1 migration label count")
    rows = [r for r in data["incoming"] if r["label"] in labels and r["path"] not in retiring]
    ordinary = [r for r in rows if r["status"] == "ordinary_old_owner"]
    qualified = [r for r in rows if r["status"] == "qualified_old_owner" and r["command"] == "atlasref"]
    if len(ordinary) != 6 or len(qualified) != 12 or len(rows) != 18:
        raise ValueError("AM1 incoming reference inventory changed; inspect first")
    if {r["path"] for r in ordinary} != {AM1 + "22-pochodne-wyzsze.tex", AM1 + "44-calka-lebesguea.tex"}:
        raise ValueError("Unexpected ordinary AM1 reference sources")
    # Canonical files are materialized from the audited candidate, not the
    # historical sources. The other script retirements are separate stages.
    with tempfile.TemporaryDirectory() as temp:
        payload = Path(temp) / "payload"
        build(payload)
        for folder in ("books", "chapters", "application"):
            shutil.copytree(payload / folder, source / folder, dirs_exist_ok=True)
        proposed_book = json.loads((payload / "catalog-entry.json").read_text(encoding="utf-8"))
    # Correct all identified qualified external references and their explicit
    # printed chapter descriptions. Preserve descriptions of mathematics.
    by_file = {}
    for r in qualified:
        by_file.setdefault(r["path"], []).append(r)
    for path, refs in by_file.items():
        p = source / path
        s = p.read_text(encoding="utf-8")
        counts = Counter(r["target"] for r in refs)
        for target, n in counts.items():
            label = target.split("::", 1)[1]
            dest = labels[label]["destination"][0]["module"]
            s = replace_exact(s, r"\atlasref{" + target + "}", r"\atlasref{" + dest + "::" + label + "}", n)
        s = s.replace("AM I, rozdział 37", "RTPC, rozdział 5")
        s = s.replace("AM I-37: wzór Newtona", "RTPC-05: wzór Newtona")
        s = s.replace("AM1-37: równoważność", "RTPC-05: równoważność")
        s = s.replace("opisano w AM I 37", "opisano w RTPC, rozdział 3")
        s = s.replace(r"\atlasref{RTPC-05::ma1:kh:thm:ac-lebesgue-primitive}{AM I}", r"\atlasref{RTPC-05::ma1:kh:thm:ac-lebesgue-primitive}{RTPC, rozdział 5}")
        s = s.replace(r"\atlasref{RTPC-09::it:thm:rs-oscillation}{AM1-40}", r"\atlasref{RTPC-09::it:thm:rs-oscillation}{RTPC-09}")
        s = s.replace(r"\atlasref{RTPC-09::it:thm:rs-tools}{AM1-40}", r"\atlasref{RTPC-09::it:thm:rs-tools}{RTPC-09}")
        s = s.replace(r"\atlasref{RTPC-11::tw:ks-measure}{AM1-42}", r"\atlasref{RTPC-11::tw:ks-measure}{RTPC-11}")
        save(p, s)
    # The two original chapter references point to KH rather than the
    # migrated statements' actual chapters; correct the prose.
    p = source / (AM1 + "22-pochodne-wyzsze.tex")
    s = p.read_text(encoding="utf-8")
    s = replace_exact(s, "rozdziale " + r"\ref{ma1:ch:kurzweil-henstock}" + "\n(twierdzenie", "rozdziale 5 skryptu RTPC\n(twierdzenie")
    s = replace_exact(s, "w rozdziale " + r"\ref{ma1:ch:kurzweil-henstock}" + "\n(twierdzenia", "w rozdziale 3 skryptu RTPC\n(twierdzenia")
    save(p, s)
    # Selective xr-hyper imports preserve numeric references, without
    # importing hundreds of unrelated RTPC labels into AM1.
    imported = sorted({r["label"] for r in ordinary} - {"ma1:ch:kurzweil-henstock"})
    for label in imported:
        if labels[label]["other_owners"]:
            raise ValueError(f"Ambiguous numeric import {label}")
    p = source / MASTER
    master = p.read_text(encoding="utf-8")
    for path in retiring:
        master = replace_exact(master, r"\input{../../" + path + "}" + "\n", "")
    master = replace_exact(master, r"\usepackage[unicode,colorlinks=true,linkcolor=blue!45!black]{hyperref}", r"\usepackage{xr-hyper}" + "\n" + r"\usepackage[unicode,colorlinks=true,linkcolor=blue!45!black]{hyperref}")
    imports = r"""
% RTPC: selective external numeric references.
\externaldocument[rtpc-]{extended_differentiation_integration}
\makeatletter
\newcommand{\amoneimportRTPC}[1]{%
  \@ifundefined{r@rtpc-#1}{}{%
    \expandafter\let\expandafter\amoneRTPCref\csname r@rtpc-#1\endcsname
    \expandafter\let\csname r@#1\endcsname\amoneRTPCref}}
\makeatother
""" + "\n".join(r"\amoneimportRTPC{" + x + "}" for x in imported) + "\n"
    master = replace_exact(master, r"\begin{document}", imports + r"\begin{document}")
    save(p, master)
    # Remove the old chapters only in this isolated checkout.
    for path in retiring:
        (source / path).unlink()
    catalog = json.loads((source / CAT).read_text(encoding="utf-8"))
    book = next(x for x in catalog["books"] if x["id"] == "mathematical_analysis_i")
    if not set(retiring) <= set(book["chapters"]):
        raise ValueError("AM1 catalogue differs from migration scope")
    book["chapters"] = [p for p in book["chapters"] if p not in retiring]
    if len(book["chapters"]) != 36 or AM1 + "44-calka-lebesguea.tex" not in book["chapters"]:
        raise ValueError("AM1 must retain the classical Lebesgue chapter")
    if any(x["id"] == proposed_book["id"] for x in catalog["books"]):
        raise ValueError("RTPC already registered in source")
    catalog["books"].append(proposed_book)
    save(source / CAT, json.dumps(catalog, ensure_ascii=False, indent=2) + "\n")
    # Verify ownership within AM1 and RTPC after cutover. Other overlaps
    # (AF, AM2) are intentionally not resolved in this trial.
    local = set()
    for path in book["chapters"]:
        local.update(LABEL.findall(masked_source((source / path).read_text(encoding="utf-8"))))
    if local & labels.keys():
        raise ValueError("Migrated labels still present in AM1")
    if any(r["label"] not in labels for r in ordinary):
        raise ValueError("Missing import")
    print(json.dumps({"source_revision": data["source_revision"],
                      "retired_chapters": len(retiring), "remaining_am1_chapters": len(book["chapters"]),
                      "migrated_am1_labels": len(labels), "qualified_rewrites": len(qualified),
                      "numeric_imports": imported, "corrected_chapter_mentions": 2,
                      "status": "isolated_trial_not_integrated"}, ensure_ascii=False))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source-root", required=True, type=Path)
    cutover(p.parse_args().source_root.resolve())
