"""Continue the isolated AM1 cutover with AM2's partial/full migrations.

Preserve the three non-migrating statements in AM2-10. Remove AM2-25
only in the trial checkout. Preserve numeric references using explicit
RTPC auxiliary imports. Do not edit the integration branch.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import subprocess

from rtpc_migration_references import ROOT, LABEL, masked_source, revision
from rtpc_am1_cutover import replace_exact, save, CAT

AM2 = "chapters/pl/mathematical_analysis_ii/"
P10 = AM2 + "10-ciaglosc-rozniczkowanie-i-calkowanie-granic.tex"
P25 = AM2 + "25-funkcje-pierwotne.tex"
MASTER = "books/pl/mathematical_analysis_ii.tex"
RETAINED = {"ma2:thm:interchange-limits", "ma1:thm:riemann-uniform-limit",
            "ma1:ex:parameter-moving-spike"}


def cutover(source, data):
    if source == ROOT or ROOT not in source.parents:
        raise ValueError("Use the nested isolated checkout")
    if revision(source) != data["source_revision"]:
        raise ValueError("Inventory source revision changed")
    if data["bad_destinations"] or data["missing_origin_assignments"] or data["missing_source_definitions"]:
        raise ValueError("Unresolved inventory")
    manifest = json.loads((ROOT / "catalog/extended_differentiation_integration_migration.json").read_text(encoding="utf-8"))
    for entry in manifest["planned_sources"]:
        path = entry["path"]
        if path in {P10, P25}:
            sha = subprocess.check_output(["git", "-C", str(source), "hash-object", path], text=True).strip()
            if sha != entry["blob"]:
                raise ValueError(f"Unreconciled AM2 source: {path} {sha}")
    labels = {r["label"]: r for r in data["mapping"] if set(r["old_sources"]) & {P10, P25}}
    if len(labels) != 30 or any(r["other_owners"] for r in labels.values()):
        raise ValueError("Unexpected AM2 ownership")
    rows = [r for r in data["incoming"] if r["label"] in labels and r["path"] not in {P10, P25}]
    if len(rows) != 10 or any(r["status"] != "ordinary_old_owner" or r["command"] != "ref" for r in rows):
        raise ValueError("AM2 incoming references changed")
    s = (source / P10).read_text(encoding="utf-8")
    if set(LABEL.findall(masked_source(s))) != ({k for k,v in labels.items() if P10 in v["old_sources"]} | RETAINED):
        raise ValueError("Unexpected AM2-10 label set")
    if set(LABEL.findall(masked_source((source / P25).read_text(encoding="utf-8")))) != {k for k,v in labels.items() if P25 in v["old_sources"]}:
        raise ValueError("Unexpected AM2-25 label set")
    first = s.index(r"\section{Zamiana kolejności granic}")
    end = s.index(r"\section{Granica pod znakiem całki Riemanna}")
    general = s[first:end].rstrip()

    def block(label, env):
        pattern = re.compile(r"\\begin\{" + env + r"\}(?:\[[^\]]*\])?\s*\\label\{" + re.escape(label) + r"\}.*?\\end\{" + env + r"\}", re.S)
        found = pattern.findall(s)
        if len(found) != 1:
            raise ValueError(f"Expected unique retained block {label}")
        return found[0]

    scalar = block("ma1:thm:riemann-uniform-limit", "twierdzenie")
    spike = block("ma1:ex:parameter-moving-spike", "przyklad")
    spike = replace_exact(spike, "Weryfikację rachunków i granicy zawiera AM I,\nprzykład 32.1.3.", r"""Istotnie, dla ustalonego $t>0$ mamy $2/n<t$
od pewnego indeksu, a $f_n(0)=0$ dla każdego $n$.
Pole trójkąta pod wykresem wynosi
$(2/n)n/2=1$.""")
    retained = r"""\chapter{Zamiana granic i skalarne granice całek}
\label{ma2:ch:scalar-limits-calculus}

Kontynuujemy rozdziały \ref{ma2:ch:uniform-convergence}
i \ref{ma2:ch:function-series}. Wektorowy rachunek
granic całek i pochodnych jest rozwijany w
\atlasref{RTPC-19::ma2:ch:limits-calculus}{RTPC, rozdział 19}.
Tutaj pozostają ogólne twierdzenie o zamianie granic
oraz skalarne wyniki dotyczące całek Riemanna.

""" + general + "\n\n" + r"\section{Skalarna granica pod znakiem całki Riemanna}" + "\n\n" + scalar + "\n\n" + r"""\emph{Dowód:} zob. \atlasref{AM1-32::ma1:thm:riemann-uniform-limit}
{twierdzenie o jednostajnej granicy całek w AM I}.

""" + spike + "\n"
    if set(LABEL.findall(masked_source(retained))) != RETAINED | {"ma2:ch:scalar-limits-calculus"}:
        raise ValueError("Retained label mismatch")
    save(source / P10, retained)
    # The old chapter references were reading directions, not mathematical
    # numbers essential to a statement. Name their real destination.
    for path, old, new in [
        (AM2 + "14-twierdzenia-o-wartosci-sredniej.tex",
         r"wektorowych z rozdziału \ref{ma2:ch:limits-calculus}.",
         r"wektorowych z \atlasref{RTPC-19::ma2:ch:limits-calculus}{RTPC, rozdział 19}."),
        (AM2 + "36-szeregi-potegowe.tex",
         "orientacji całki z rozdziału\n" + r"\ref{ma2:ch:limits-calculus}.",
         "orientacji całki z " + r"\atlasref{RTPC-19::ma2:ch:limits-calculus}{RTPC, rozdział 19}."),
    ]:
        p = source / path
        save(p, replace_exact(p.read_text(encoding="utf-8"), old, new))

    # AM2-36 has a pre-existing pdfTeX main-memory overflow in the
    # PGFPlots interpolated surface. Retain all four full surfaces and
    # angular resolution (especially for N=64); reduce radial mesh
    # density and use flat per-facet colours in the static PDF only.
    # The high-resolution Plotly listing remains unchanged.
    p = source / (AM2 + "36-szeregi-potegowe.tex")
    plot_source = p.read_text(encoding="utf-8")
    plot_replacements = [
        ("shader=interp,draw=none,z buffer=sort,domain=0:360,domain y=0:.97,samples=121,samples y=35",
         "shader=flat,draw=none,z buffer=sort,domain=0:360,domain y=0:.97,samples=121,samples y=13"),
        ("shader=interp,draw=none,z buffer=sort,domain=-180:180,domain y=0:.97,samples=97,samples y=13",
         "shader=flat,draw=none,z buffer=sort,domain=-180:180,domain y=0:.97,samples=97,samples y=9"),
        ("shader=interp,draw=none,z buffer=sort,domain=-180:180,domain y=0:.97,samples=145,samples y=13",
         "shader=flat,draw=none,z buffer=sort,domain=-180:180,domain y=0:.97,samples=145,samples y=9"),
        ("shader=interp,draw=none,z buffer=sort,domain=-180:180,domain y=0:.97,samples=261,samples y=13",
         "shader=flat,draw=none,z buffer=sort,domain=-180:180,domain y=0:.97,samples=261,samples y=7"),
    ]
    for old, new in plot_replacements:
        plot_source = replace_exact(plot_source, old, new)
    # Check that all axes/figures and their labels are preserved.
    if plot_source.count(r"\begin{axis}") != 4 or plot_source.count(r"\end{axis}") != 4:
        raise ValueError("Unexpected AM2-36 plot structure")
    save(p, plot_source)

    imported = sorted({r["label"] for r in rows} - {"ma2:ch:limits-calculus"})
    p = source / MASTER
    master = p.read_text(encoding="utf-8")
    master = replace_exact(master, r"\input{../../" + P25 + "}" + "\n", "")
    master = replace_exact(master, r"\usepackage[unicode,colorlinks=true,linkcolor=blue!45!black]{hyperref}", r"\usepackage{xr-hyper}" + "\n" + r"\usepackage[unicode,colorlinks=true,linkcolor=blue!45!black]{hyperref}")
    imports = r"""
% RTPC: selective external numeric references.
\externaldocument[rtpc-]{extended_differentiation_integration}
\makeatletter
\newcommand{\amtwoimportRTPC}[1]{%
  \@ifundefined{r@rtpc-#1}{}{%
    \expandafter\let\expandafter\amtwoRTPCref\csname r@rtpc-#1\endcsname
    \expandafter\let\csname r@#1\endcsname\amtwoRTPCref}}
\makeatother
""" + "\n".join(r"\amtwoimportRTPC{" + x + "}" for x in imported) + "\n"
    save(p, replace_exact(master, r"\begin{document}", imports + r"\begin{document}"))
    (source / P25).unlink()
    catalog = json.loads((source / CAT).read_text(encoding="utf-8"))
    book = next(x for x in catalog["books"] if x["id"] == "mathematical_analysis_ii")
    if P25 not in book["chapters"] or P10 not in book["chapters"]:
        raise ValueError("AM2 catalogue differs from expected scope")
    book["chapters"].remove(P25)
    save(source / CAT, json.dumps(catalog, ensure_ascii=False, indent=2) + "\n")
    local = set()
    for path in book["chapters"]:
        local.update(LABEL.findall(masked_source((source / path).read_text(encoding="utf-8"))))
    if local & labels.keys() or not RETAINED <= local:
        raise ValueError("AM2 ownership verification failed")
    print(json.dumps({"source_revision": data["source_revision"], "moved_labels": len(labels),
                      "retained_labels": sorted(RETAINED), "remaining_am2_chapters": len(book["chapters"]),
                      "numeric_imports": imported, "reading_links": 2,
                      "status": "isolated_trial_not_integrated"}, ensure_ascii=False))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source-root", required=True, type=Path)
    p.add_argument("--inventory", required=True, type=Path)
    a = p.parse_args()
    cutover(a.source_root.resolve(), json.loads(a.inventory.read_text(encoding="utf-8")))
