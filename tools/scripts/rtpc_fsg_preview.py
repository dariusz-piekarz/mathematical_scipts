"""Build a non-destructive FSG/RTPC ownership trial after RTPC cutover.

Write a preview tree to a new directory; never change the source checkout.
Review the mathematical differences of FSG-01/02 and compile before applying.
"""
from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[2]
PLAN = ROOT / "catalog/rtpc_fsg_reconciliation.json"
MASTER = "books/pl/function_space_geometry.tex"
MANIFEST = "catalog/function_space_geometry_migration.json"
LABEL = re.compile(r"\\label\s*\{([^{}]+)\}")
REF = re.compile(r"\\(ref|eqref|autoref|pageref)\s*\{([^{}]+)\}|\\(hyperref)\s*\[([^\[\]]+)\]")

GUIDES = (
    r"""\section{Różniczkowanie w przestrzeniach Banacha}
\label{sec:fsg-differentiation-prerequisites}
Rachunek różniczkowy stanowi podstawę konstrukcji rozmaitości Banacha.
Definicje pochodnych Gâteaux i Frécheta, ich porównanie, regułę łańcuchową,
twierdzenie o przyrostach i szczegółowe przykłady przedstawiono w
\atlasref{RTPC-17::sec:gateaux-frechet14}{RTPC-17}.
W dalszych rozdziałach stosujemy różniczkowalność Frécheta: pochodna
odwzorowania między otwartymi podzbiorami przestrzeni Banacha jest
ograniczonym operatorem liniowym, a reszta przybliżenia jest
$o(\|h\|)$. Własności pochodnych słabych oraz całkowania krzywych
uzupełniają \atlasref{RTPC-22::sec:integral-vector15b}{RTPC-22}
i odpowiednie dalsze rozdziały RTPC.
""",
    r"""\section{Wyższe pochodne i lokalne twierdzenia}
\label{sec:fsg-higher-differentiation-prerequisites}
W przestrzeniach Banacha klasy $C^k$, twierdzenia Taylora,
o funkcji odwrotnej i o funkcji uwikłanej rozwijamy w
\atlasref{RTPC-18::sec:wyzsze-pochodne15}{RTPC-18}.
Tutaj korzystamy z tych wyników przy konstrukcji map rozmaitości,
badaniu przestrzeni stycznych oraz funkcjonałów.
W nieskończonym wymiarze nie utożsamiamy dodatniej określoności
drugiej pochodnej z jednostajną dodatnią określonością;
kontrprzykład i warunki wystarczające zawiera
\atlasref{RTPC-18::ex:positive-hessian15}{RTPC-18}.
""",
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def blob(root, path):
    return subprocess.check_output(
        ["git", "-C", str(root), "hash-object", path], text=True
    ).strip()


def labels(content):
    return Counter(LABEL.findall(content))


def refs(content, owner, moved):
    result = []
    for m in REF.finditer(content):
        command, label = (m[1], m[2]) if m[1] else (m[3], m[4])
        if label in moved:
            result.append({"source": owner, "command": command, "label": label})
    return result


def build(source, output):
    source, output = source.resolve(), output.resolve()
    require(source != ROOT and source not in output.parents,
            "Preview must be outside source checkout")
    require(not output.exists(), "Use a new preview directory")
    plan = json.loads(PLAN.read_text(encoding="utf-8"))
    guard = plan["guards"]
    require(blob(source, MASTER) == guard["master_sha"], "FSG master changed")
    require(blob(source, MANIFEST) == guard["fsg_manifest_sha"],
            "FSG manifest changed")
    manifest = json.loads((source / MANIFEST).read_text(encoding="utf-8"))
    chapters = manifest["chapters"]
    require(len(chapters) == 4, "FSG chapter scope changed")
    content = {}
    for c, sha in zip(chapters, guard["chapter_sha"]):
        path = c["staged_path"]
        require(blob(source, path) == sha, f"FSG source changed: {path}")
        content[path] = (source / path).read_text(encoding="utf-8")
        require(labels(content[path]) == Counter(c["labels"]),
                f"FSG label inventory changed: {path}")
    moved = {}
    for pair in plan["pairs"]:
        target = (source / pair["target"]).read_text(encoding="utf-8")
        for label in pair["labels"]:
            require(labels(target)[label] == 1, f"Missing RTPC target: {label}")
            require(label not in moved, f"Duplicate ownership: {label}")
            moved[label] = pair["rtpc"]
    require(len(moved) == 61, "Unexpected migration ownership count")
    actual_refs = [r for c in chapters[2:]
                   for r in refs(content[c["staged_path"]], c["id"], moved)]
    key = lambda r: (r["source"], r["command"], r["label"])
    require(Counter(map(key, actual_refs)) ==
            Counter(map(key, plan["remaining_references"])),
            "FSG downstream references changed")
    imports = sorted({r["label"] for r in actual_refs})
    require(imports == sorted(r["label"] for r in plan["selective_numeric_imports"]),
            "FSG selective import list changed")
    vector_target = list((source / "chapters/pl/extended_differentiation_integration").glob("22-*.tex"))
    require(len(vector_target) == 1 and
            labels(vector_target[0].read_text(encoding="utf-8"))["sec:integral-vector15b"] == 1,
            "Missing vector-integration target")
    require(manifest["qualified_label_aliases"] == plan["aliases"]["remove_from_fsg"] +
            plan["aliases"]["retain"], "FSG alias inventory changed")
    manifest["qualified_label_aliases"] = plan["aliases"]["retain"]
    manifest["external_unqualified_labels"].remove("sec:integral-vector15b")
    manifest["rtpc_external_unqualified_labels"] = plan["selective_numeric_imports"]
    manifest["status"] = "candidate_not_registered"
    for c, guide in zip(chapters[:2], GUIDES):
        content[c["staged_path"]] = guide
        c["labels"] = list(labels(guide))
        c["source_paths"] = []
    local = Counter()
    for c in chapters:
        local.update(labels(content[c["staged_path"]]))
    require(not (set(local) & set(moved)), "Migrated labels still locally owned")
    require(all(v == 1 for v in local.values()), "Duplicate FSG labels")
    master = (source / MASTER).read_text(encoding="utf-8")
    old = r"\importFAreference{sec:integral-vector15b}" + "\n"
    require(master.count(old) == 1, "Unexpected old AF import")
    master = master.replace(old, "")
    snippet = r"""
% RTPC: selective imports; compile RTPC before FSG.
\externaldocument[RTPC-ext-]{extended_differentiation_integration}
\makeatletter
\newcommand{\importRTPCreference}[1]{%
  \@ifundefined{r@RTPC-ext-#1}{%
    \PackageWarningNoLine{function-space-geometry}{Missing RTPC reference #1; compile RTPC first}%
  }{\expandafter\let\csname r@#1\expandafter\endcsname\csname r@RTPC-ext-#1\endcsname}}
\makeatother
""" + "\n".join(r"\importRTPCreference{" + l + "}" for l in imports) + "\n"
    begin = r"\begin{document}"
    require(master.count(begin) == 1, "Unexpected FSG master")
    master = master.replace(begin, snippet + begin)
    content[MASTER] = master
    content[MANIFEST] = json.dumps(manifest, ensure_ascii=False, indent=2) + "\n"
    for path, body in content.items():
        dest = output / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(body, encoding="utf-8")
    report = {"status": "preview_only_pending_semantic_review_and_compile",
              "removed_duplicate_owners": len(moved),
              "retained_fsg_aliases": len(manifest["qualified_label_aliases"]),
              "numeric_occurrences": len(actual_refs),
              "numeric_imports": imports,
              "unchanged_geometry_chapters": [c["id"] for c in chapters[2:]]}
    (output / "rtpc-fsg-preview-report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return report


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source-root", required=True, type=Path)
    p.add_argument("--output", required=True, type=Path)
    args = p.parse_args()
    print(json.dumps(build(args.source_root, args.output), ensure_ascii=False))
