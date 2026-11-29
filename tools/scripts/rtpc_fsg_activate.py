"""Activate the existing two FSG chapters, without expanding their content."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re

from rtpc_fsg_activation_inventory import inspect
from rtpc_migration_references import LABEL, masked_source


def replace_once(text, old, new):
    if text.count(old) != 1:
        raise ValueError(f"Unexpected occurrence: {old}")
    return text.replace(old, new, 1)


def activate(root):
    root = root.resolve()
    report = inspect(root)
    expected = {"FA-16::def:convex-fun16", "FA-16::thm:convex-derivative16",
                "FA-16::def:strong-convex16"}
    if {r["target"] for r in report["incoming"]} != expected or len(report["incoming"]) != 3 or any(r["command"] != "atlasref" for r in report["incoming"]):
        raise ValueError("Unreviewed FSG incoming references")
    manifest_path = root / "catalog/function_space_geometry_migration.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    rows = manifest["chapters"]
    old = rows[1]["source_paths"][0]
    af_source = (root / old).read_text(encoding="utf-8")
    master = root / "books/pl/function_space_geometry.tex"
    body = master.read_text(encoding="utf-8")
    for row in rows:
        stage = root / row["staged_path"]
        target = root / row["target_path"]
        if target.exists():
            raise ValueError(f"Already present: {target}")
        target.parent.mkdir(parents=True, exist_ok=True)
        text = stage.read_text(encoding="utf-8")
        if row["id"] == "FSG-04":
            text = replace_once(af_source, r"\setcounter{section}{15}" + "\n", "")
        if Counter(LABEL.findall(masked_source(text))) != Counter(row["labels"]):
            raise ValueError("Label inventory changed")
        target.write_text(text, encoding="utf-8")
        body = replace_once(body, r"\input{../../" + row["staged_path"] + "}",
                            r"\input{../../" + row["target_path"] + "}")
        stage.unlink()
    body = replace_once(body, "% Kandydacki skrypt; nie jest jeszcze zarejestrowany w Atlasie.",
                        "% Skrypt zarejestrowany w Atlasie; dalsza rozbudowa odłożona.")
    body = replace_once(body, r"\date{Wersja robocza migracji -- 28 listopada 2026}", r"\date{}")
    master.write_text(body, encoding="utf-8")

    af = root / "books/pl/functional_analysis.tex"
    body = af.read_text(encoding="utf-8")
    body = replace_once(body, r"\input{../../" + old + "}" + "\n", "")
    for label in ("ex:positive-hessian15", "thm:chain14"):
        body = replace_once(body, r"\afimportRTPC{" + label + "}" + "\n", "")
    # No RTPC numeric imports are needed by surviving AF at this pinned base.
    if re.search(r"\\afimportRTPC\{[^}]+\}", body):
        raise ValueError("Unexpected surviving RTPC imports")
    af.write_text(body, encoding="utf-8")
    (root / old).unlink()

    # The inventory proved that no surviving RTPC chapter references
    # the retired AF16 section numerically. Remove the unused import.
    rtpc = root / "books/pl/extended_differentiation_integration.tex"
    body = rtpc.read_text(encoding="utf-8")
    body = replace_once(body, r"\rtpcimport{sec:wariacyjny16}" + "\n", "")
    rtpc.write_text(body, encoding="utf-8")


    for row in report["incoming"]:
        path = root / row["path"]
        text = path.read_text(encoding="utf-8")
        text = replace_once(text, r"\atlasref{" + row["target"] + "}",
                            r"\atlasref{" + row["successor"] + "}")
        path.write_text(text, encoding="utf-8")
    for path in {r["path"] for r in report["incoming"]}:
        p = root / path
        text = p.read_text(encoding="utf-8")
        text = re.sub(r"(\\atlasref\{FSG-04::[^}]+\}\{)FA-16:", r"\g<1>FSG-04:", text)
        p.write_text(text, encoding="utf-8")

    cat_path = root / "catalog/books.json"
    cat = json.loads(cat_path.read_text(encoding="utf-8"))
    af_book = next(b for b in cat["books"] if b["id"] == "functional_analysis")
    af_book["chapters"].remove(old)
    af_book["scope"] = "Topological vector spaces, Banach and Hilbert spaces, and Banach space geometry"
    if any(b["id"] == "function_space_geometry" for b in cat["books"]):
        raise ValueError("FSG already registered")
    cat["books"].append({"id": "function_space_geometry", "language": "pl",
                         "entrypoint": "books/pl/function_space_geometry.tex",
                         "chapters": [r["target_path"] for r in rows],
                         "scope": "Banach manifolds, tangent and cotangent bundles, vector fields, convex functionals and variational calculus"})
    cat_path.write_text(json.dumps(cat, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    parser = root / "application/backend/latex_parser.py"
    body = parser.read_text(encoding="utf-8")
    body = replace_once(body, '    "RTPC": "rozszerzona teoria pochodnej i całki",',
                        '    "RTPC": "rozszerzona teoria pochodnej i całki",\n    "FSG": "geometria różniczkowa w przestrzeniach funkcyjnych",')
    body = replace_once(body, '    "extended_differentiation_integration": "RTPC",',
                        '    "extended_differentiation_integration": "RTPC",\n    "function_space_geometry": "FSG",')
    compile(body, str(parser), "exec")
    parser.write_text(body, encoding="utf-8")
    alias_path = root / "application/config/ALIASY_PO_SCALENIACH.json"
    aliases = json.loads(alias_path.read_text(encoding="utf-8-sig"))
    entries = aliases["qualified_label_aliases"]
    keys = {(r["old_document"], r["old_label"]) for r in entries}
    for row in manifest["qualified_label_aliases"]:
        key = (row["old_document"], row["old_label"])
        if key in keys:
            raise ValueError(f"FSG alias collision: {key}")
        entries.append(row)
        keys.add(key)
    alias_path.write_text(json.dumps(aliases, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    manifest["status"] = "active"
    manifest["development"] = "deferred"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Retarget already migrated historical regressions, retaining AF foundations.
    test = root / "tools/tests/test_functional_analysis_ch16.py"
    body = test.read_text(encoding="utf-8")
    body = replace_once(body, 'SOURCE = DIR / "' + Path(old).name + '"',
                        'SOURCE = ROOT / "' + rows[1]["target_path"] + '"')
    body = replace_once(body, "        for a,b in refs:", '        context += "\\n" + source\n        for a,b in refs:')
    compile(body, str(test), "exec")
    test.write_text(body, encoding="utf-8")
    test = root / "tools/tests/test_functional_analysis_book_integrity.py"
    body = test.read_text(encoding="utf-8")
    marker = '        self.assertEqual([p.name.split("-")[0] for p in paths], expected)'
    body = replace_once(body, marker, '''        if any(b["id"] == "function_space_geometry" for b in catalog()["books"]):
            expected.remove("16")
''' + marker)
    compile(body, str(test), "exec")
    test.write_text(body, encoding="utf-8")
    report.update({"status": "isolated_activation", "active_af_chapters": len(af_book["chapters"]),
                   "active_fsg_chapters": 2, "added_fsg_aliases": 19})
    return report


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source-root", required=True, type=Path)
    p.add_argument("--output", required=True, type=Path)
    a = p.parse_args()
    result = activate(a.source_root)
    a.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False))
