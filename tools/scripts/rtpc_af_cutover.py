"""Trial retirement of AF-14/15/15A/15B after AM1 and AM2 cutover.

Keep historical numbering in retained AF sections. Rewrite qualified
references by exact old occurrence; preserve numeric references with
selective RTPC auxiliary imports. FSG and global application aliases
remain a separate reconciliation step.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import re
import subprocess

from rtpc_migration_references import ROOT, LABEL, masked_source, revision
from rtpc_am1_cutover import replace_exact, save, CAT
from backend.latex_parser import read_argument, skip_space

AF = "chapters/pl/functional_analysis/"
MASTER = "books/pl/functional_analysis.tex"
FSG = "shared/pl/function_space_geometry/candidate/"
RTPC = "chapters/pl/extended_differentiation_integration/"
NUMERIC = {"thm:chain14", "ex:positive-hessian15", "lem:neumann15"}


def cutover(source, data):
    if source == ROOT or ROOT not in source.parents:
        raise ValueError("Use the nested isolated checkout")
    if revision(source) != data["source_revision"]:
        raise ValueError("Inventory source revision changed")
    if data["bad_destinations"] or data["missing_origin_assignments"] or data["missing_source_definitions"]:
        raise ValueError("Unresolved inventory")
    manifest = json.loads((ROOT / "catalog/extended_differentiation_integration_migration.json").read_text(encoding="utf-8"))
    retiring = {r["source_path"]: r for r in manifest["staged"] if r["source_path"].startswith(AF)}
    if len(retiring) != 4:
        raise ValueError("Unexpected AF migration scope")
    for path, row in retiring.items():
        sha = subprocess.check_output(["git", "-C", str(source), "hash-object", path], text=True).strip()
        if sha != row["source_blob"]:
            raise ValueError(f"Unreconciled AF source: {path} {sha}")
    labels = {r["label"]: r for r in data["mapping"] if set(r["old_sources"]) & retiring.keys()}
    if len(labels) != 197:
        raise ValueError("Unexpected AF label count")
    rows = [r for r in data["incoming"] if r["label"] in labels and not r["source_itself_migrating"]]
    qualified = [r for r in rows if r["status"] == "qualified_old_owner" and r["command"] == "atlasref"]
    ordinary = [r for r in rows if r["status"] == "ordinary_old_owner" and r["command"] in {"ref", "hyperref"}]
    review = [r for r in rows if r not in qualified and r not in ordinary]
    if len(qualified) != 38 or len(ordinary) not in {2, 5, 7}:
        raise ValueError("AF incoming references changed")
    if len(review) != 30 or any(not r["path"].startswith(FSG) for r in review):
        raise ValueError("Unexpected ambiguous AF references")
    if not {r["label"] for r in ordinary} <= NUMERIC or any(not r["path"].startswith(AF) for r in ordinary):
        raise ValueError("Unexpected AF numeric references")
    # AF-30 and AF-31 may already have migrated to OP in the current integration
    # revision. Do not recreate it or assume its old catalogue membership.
    expected = Counter({"thm:chain14": 1, "ex:positive-hessian15": 1})
    if len(ordinary) > 2:
        expected["lem:neumann15"] = len(ordinary) - 2
    expected_commands = Counter({("thm:chain14", "ref"): 1, ("ex:positive-hessian15", "hyperref"): 1})
    if len(ordinary) > 2:
        expected_commands[("lem:neumann15", "ref")] = len(ordinary) - 2
    if Counter(r["label"] for r in ordinary) != expected or Counter((r["label"], r["command"]) for r in ordinary) != expected_commands:
        raise ValueError("Unexpected AF numeric reference multiplicities")
    grouped = defaultdict(list)
    for row in qualified:
        grouped[row["path"]].append(row)
    changes = []
    for path, refs in sorted(grouped.items()):
        p = source / path
        original = p.read_text(encoding="utf-8")
        masked = masked_source(original)
        expected = Counter(r["target"] for r in refs)
        matched = Counter()
        edits = []
        for match in re.finditer(r"\\atlasref\s*\{([^{}]+)\}", masked):
            old = match.group(1).strip()
            if old not in expected:
                continue
            matched[old] += 1
            module, label = old.split("::", 1)
            dest = labels[label]["destination"][0]["module"]
            edits.append((match.start(1), match.end(1), dest + "::" + label))
            arg_start = skip_space(masked, match.end())
            arg = read_argument(masked, arg_start)
            if arg is None:
                raise ValueError(f"Missing display text: {path}")
            display = original[arg_start + 1:arg[1] - 1]
            number = module.split("-", 1)[1]
            pattern = r"(?<![A-Z0-9])(?:AF|FA)[- ]" + re.escape(number) + r"(?![A-Z0-9])"
            new_display = re.sub(pattern, dest, display)
            if display != new_display:
                edits.append((arg_start + 1, arg[1] - 1, new_display))
            changes.append({"path": path, "old": old, "new": dest + "::" + label,
                            "old_display": display, "new_display": new_display})
        if matched != expected:
            raise ValueError(f"Qualified reference drift in {path}")
        s = original
        for start, end, value in sorted(edits, reverse=True):
            s = s[:start] + value + s[end:]
        save(p, s)
    # Verify actual references in retained AF, not just the old inventory.
    by_file = defaultdict(Counter)
    for row in ordinary:
        by_file[row["path"]][(row["command"], row["label"])] += 1
    for path, counts in by_file.items():
        content = masked_source((source / path).read_text(encoding="utf-8"))
        actual = Counter(("ref", name.strip()) for name in re.findall(r"\\ref\s*\{([^{}]+)\}", content))
        actual.update(("hyperref", name.strip()) for name in re.findall(r"\\hyperref\s*\[([^\[\]]+)\]", content))
        if any(actual[k] != n for k, n in counts.items()):
            raise ValueError(f"Numeric reference drift in {path}")
    p = source / MASTER
    master = p.read_text(encoding="utf-8")
    for path in retiring:
        master = replace_exact(master, r"\input{../../" + path + "}" + "\n", "")
    if r"\usepackage{xr-hyper}" not in master:
        master = replace_exact(master, r"\usepackage[unicode]{hyperref}", r"\usepackage{xr-hyper}" + "\n" + r"\usepackage[unicode]{hyperref}")
    # Import only targets that are referenced by surviving AF chapters.
    numeric_imports = {row["label"] for row in ordinary}
    if not numeric_imports <= NUMERIC or any("::" in x for x in numeric_imports):
        raise ValueError("Nonlocal label in AF numeric imports")
    imports = r"""
% RTPC: selective external numeric references.
\externaldocument[rtpc-]{extended_differentiation_integration}
\makeatletter
\newcommand{\afimportRTPC}[1]{%
  \@ifundefined{r@rtpc-#1}{}{%
    \expandafter\let\expandafter\afRTPCref\csname r@rtpc-#1\endcsname
    \expandafter\let\csname r@#1\endcsname\afRTPCref}}
\makeatother
""" + "\n".join(r"\afimportRTPC{" + x + "}" for x in sorted(numeric_imports)) + "\n"
    save(p, replace_exact(master, r"\begin{document}", imports + r"\begin{document}"))
    catalog = json.loads((source / CAT).read_text(encoding="utf-8"))
    book = next(x for x in catalog["books"] if x["id"] == "functional_analysis")
    if not set(retiring) <= set(book["chapters"]):
        raise ValueError("AF catalogue differs from migration scope")
    book["chapters"] = [p for p in book["chapters"] if p not in retiring]
    for path in retiring:
        (source / path).unlink()
    save(source / CAT, json.dumps(catalog, ensure_ascii=False, indent=2) + "\n")
    local = set()
    for path in book["chapters"]:
        local.update(LABEL.findall(masked_source((source / path).read_text(encoding="utf-8"))))
    if local & labels.keys():
        raise ValueError("Migrated AF labels still present in AF")
    canonical = set()
    for path in (source / RTPC).glob("*.tex"):
        canonical.update(LABEL.findall(masked_source(path.read_text(encoding="utf-8"))))
    if not labels.keys() <= canonical:
        raise ValueError("Missing canonical RTPC labels")
    report = {"source_revision": data["source_revision"], "retired_chapters": len(retiring),
              "remaining_af_chapters": len(book["chapters"]), "moved_labels": len(labels),
              "qualified_changes": changes, "numeric_imports": sorted(numeric_imports),
              "numeric_occurrences": len(ordinary), "fsg_review": review,
              "status": "isolated_trial_not_integrated"}
    return report


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source-root", required=True, type=Path)
    p.add_argument("--inventory", required=True, type=Path)
    p.add_argument("--output", required=True, type=Path)
    a = p.parse_args()
    result = cutover(a.source_root.resolve(), json.loads(a.inventory.read_text(encoding="utf-8")))
    save(a.output, json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k not in {"qualified_changes", "fsg_review"}}, ensure_ascii=False))
