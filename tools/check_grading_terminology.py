#!/usr/bin/env python3
"""Check Polish grading and highest-weight terminology in mathematical TeX."""
import argparse
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
ROOTS = ("chapters/pl", "books/pl", "sources/pl", "drafts/pl", "shared/pl", "latex/pl")
MASK = re.compile(
    r"(?<!\\)%[^\n]*|\\(?:label|ref|eqref|pageref|autoref|cref|Cref|input|include|cite|index|url|path)\*?\{[^{}]*\}"
    r"|\\atlasref\{[^{}]*\}\{[^{}]*\}"
    r"|\\(?:textbf|textit|emph|textnormal|textrm)\s*(?=\{)|[{}~]|\\ "
)
PATTERNS = (
    (re.compile(r"\bgradowan\w*\b", re.I), "use z gradacją / zgodny z gradacją"),
    (re.compile(r"\b(?:waga|wagi|wagę|wagą|wadze|wag|wagach|wagom|wagami)\s+najwyższ\w*\b", re.I),
     "use najwyższa waga with appropriate inflection"),
    (re.compile(r"\b(?:moduł(?:u|em|owi|y|ów|om|ami|ach)?|module|moduły|reprezentacj\w*)\s+najwyższej\s+wagi\b", re.I),
     "use moduł / reprezentacja o najwyższej wadze"),
)

def violations(source):
    prose = MASK.sub(lambda m: re.sub(r"[^\n]", " ", m.group()), source)
    return sorted(((m.start(), msg) for pattern, msg in PATTERNS
                   for m in pattern.finditer(prose)))

def self_test():
    bad = ("gradowana algebra", "gradowaną przez M", "Gradowane moduły",
           "waga najwyższa", "wagę najwyższą", "wag najwyższych", "wadze najwyższej",
           "Wagi~najwyższe", "waga\nnajwyższa", r"waga \emph{najwyższa}",
           "moduł najwyższej wagi", "modułów najwyższej wagi",
           "reprezentacją najwyższej wagi")
    good = ("algebra z gradacją", "najwyższa waga", "wektor najwyższej wagi",
            "reprezentacja o najwyższej wadze", "moduł o najwyższej wadze",
            "prezentacja Serre’a", r"\label{gradowana}", r"\ref{waga najwyższa}",
            "% algebra gradowana", r"\input{gradowane-algebry.tex}",
            r"\atlasref{lie}{gradowana}")
    for source in bad:
        assert len(violations(source)) == 1, source
    for source in good:
        assert not violations(source), source
    print(f"Self-test: {len(bad) + len(good)} cases PASS")

def eligible(path):
    return path.suffix == ".tex" and any(
        path.is_relative_to(ROOT / root) for root in ROOTS)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    scope = parser.add_mutually_exclusive_group()
    scope.add_argument("--paths", nargs="+")
    scope.add_argument("--changed", metavar="BASE")
    args = parser.parse_args()
    if args.self_test:
        self_test()
        return 0
    if args.changed:
        raw = subprocess.check_output(
            ["git", "diff", "--name-only", "-z", "--diff-filter=ACMR", args.changed, "HEAD", "--"],
            cwd=ROOT)
        paths = [ROOT / p.decode("utf-8") for p in raw.split(b"\0") if p]
        paths = [p for p in paths if eligible(p)]
    elif args.paths:
        paths = [ROOT / p for p in args.paths]
    else:
        paths = [p for root in ROOTS for p in (ROOT / root).rglob("*.tex")]
    errors = 0
    for path in sorted(set(paths)):
        source = path.read_text(encoding="utf-8")
        for offset, msg in violations(source):
            line = source.count("\n", 0, offset) + 1
            print(f"TERM ERROR: {path.relative_to(ROOT)}:{line}: {msg}")
            errors += 1
    print(f"Grading/highest-weight audit: files={len(set(paths))}; violations={errors}")
    return int(errors != 0)

if __name__ == "__main__":
    raise SystemExit(main())
