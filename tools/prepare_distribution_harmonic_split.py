"""Generate independent staging masters for DT and HA without moving sources."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BOOKS = ROOT / "books/pl"
PLAN = ROOT / "catalog/distribution_harmonic_split_plan.json"
SOURCE = BOOKS / "distribution_theory.tex"

LABEL = re.compile(r"\\label\{([^}]+)\}")
REF = re.compile(r"\\(?:ref|eqref|autoref|pageref)\{([^}]+)\}|\\hyperref\[([^\]]+)\]")
PARTS = {
    "DT": [(1, "Podstawy teorii dystrybucji"),
           (9, "Transformacja Fouriera"),
           (17, "Struktura topologiczna i dalsza teoria dystrybucji"),
           (24, "Transformacja Laplace'a")],
    "HA": [(1, "Szeregi Fouriera"),
           (7, "Dyskretna analiza Fouriera"),
           (9, "Całki osobliwe i klasyczna analiza harmoniczna"),
           (20, "Zaawansowana analiza harmoniczna")],
}


def main():
    plan = json.loads(PLAN.read_text(encoding="utf-8"))
    assert plan["status"] == "staged_preflight"
    old = SOURCE.read_text(encoding="utf-8")
    pre, body = old.split(r"\begin{document}", 1)
    assert r"\end{document}" in body
    dt_pre = pre.replace("Teoria dystrybucji i analiza harmoniczna",
                         "Teoria dystrybucji")
    dt_pre = dt_pre.replace(
        r"\date{Wersja robocza po restrukturyzacji -- 28 listopada 2026}",
        r"\date{Wersja próbna podziału DT/HA}")
    marker = "% AF pozostaje odrębnym źródłem"
    assert marker in pre
    ha_pre = pre.split(marker, 1)[0].replace(
        "Teoria dystrybucji i analiza harmoniczna", "Analiza harmoniczna")
    ha_pre = ha_pre.replace(
        r"\date{Wersja robocza po restrukturyzacji -- 28 listopada 2026}",
        r"\date{Wersja próbna podziału DT/HA}")
    rows = [r for r in plan["chapters"] if r["source_path"]]
    groups = {prefix: [r for r in rows if r["new_document"].startswith(prefix + "-")]
              for prefix in ("DT", "HA")}
    sources = {r["new_document"]: (ROOT / r["source_path"]).read_text(
        encoding="utf-8") for r in rows}
    dt_labels = {label for r in groups["DT"]
                 for label in LABEL.findall(sources[r["new_document"]])}
    ha_labels = {label for r in groups["HA"]
                 for label in LABEL.findall(sources[r["new_document"]])}
    assert not dt_labels & ha_labels
    dt_refs = {m.group(1) or m.group(2) for r in groups["DT"]
               for m in REF.finditer(sources[r["new_document"]])}
    ha_refs = {m.group(1) or m.group(2) for r in groups["HA"]
               for m in REF.finditer(sources[r["new_document"]])}
    assert not dt_refs & ha_labels, "DT must not depend on HA"
    imports = sorted(ha_refs & dt_labels)
    assert imports
    assert not ha_refs - ha_labels - dt_labels, ha_refs - ha_labels - dt_labels
    ha_pre += r"""
% Import only the DT labels required by HA, not HA's own labels.
\externaldocument[DT-ext-]{distribution_theory_split_candidate}
\makeatletter
\newcommand{\importDTreference}[1]{%
  \@ifundefined{r@DT-ext-#1}{%
    \PackageWarningNoLine{harmonic-analysis}{Missing DT reference #1; compile DT first}%
  }{\expandafter\let\csname r@#1\expandafter\endcsname\csname r@DT-ext-#1\endcsname}}
"""
    ha_pre += "".join(r"\importDTreference{" + label + "}\n" for label in imports)
    ha_pre += "\\makeatother\n\\providecommand{\\atlasref}[2]{#2}\n"
    for prefix, preamble, filename in [
        ("DT", dt_pre, "distribution_theory_split_candidate.tex"),
        ("HA", ha_pre, "harmonic_analysis_split_candidate.tex"),
    ]:
        lines = [preamble.rstrip(), r"\begin{document}", r"\maketitle",
                 r"\noindent Numeracja docelowa: pominięto rozdziały, których materiał jest jeszcze w przygotowaniu.\par",
                 r"\tableofcontents", r"\clearpage"]
        current = None
        for row in groups[prefix]:
            number = int(row["new_document"].split("-")[1])
            part = max(i for i, (start, _) in enumerate(PARTS[prefix]) if start <= number)
            if part != current:
                lines += [r"\setcounter{part}{" + str(part) + "}",
                          r"\part{" + PARTS[prefix][part][1] + "}"]
                current = part
            lines += [r"\setcounter{section}{" + str(number - 1) + "}",
                      r"\input{../../" + row["source_path"] + "}"]
        lines += [r"\end{document}", ""]
        path = BOOKS / filename
        path.write_text("\n".join(lines), encoding="utf-8")
        print(prefix, len(groups[prefix]), "chapters:", path.relative_to(ROOT))
    print("Imported DT labels:", len(imports))


if __name__ == "__main__":
    main()
