#!/usr/bin/env python3
"""Enforce the existing Polish chart=mapa convention in mathematical TeX."""
from __future__ import annotations

import argparse
import os
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
SOURCE_DIRS = ("chapters/pl", "books/pl", "drafts/pl", "sources/pl",
               "shared/pl", "latex/pl")
# Exact inflected words, not kartesian, kartka, etc.
CARD = re.compile(r"\b(?:karta|karty|karcie|kartę|kartą|kart|kartom|kartami|kartach)\b", re.I)
GEOMETRY_PATH = re.compile(
    r"geometry|topology|complex_analysis|lie_algebra|mathematical_analysis_ii"
    r"|geometria|topologia|analiza_zespolona|algebry_liego|analiza_matematyczna_ii", re.I)
GEOMETRY_CONTEXT = re.compile(
    r"współrzędn\w*|rozmaitoś\w*|atlas\w*|homeomorf\w*|dyfeomorf\w*"
    r"|sfer\w*\s+Riemanna|map\w*\s+lokaln\w*|parametryzacj\w*"
    r"|(?:lokaln\w*|standardow\w*|holomorficzn\w*|gładk\w*|zgodn\w*)\s*$"
    r"|^\s*(?:lokaln\w*|standardow\w*|holomorficzn\w*|gładk\w*|dziedzin\w*|celu)"
    r"|\b(?:zmian\w*|dziedzin\w*|par\w*|przecięci\w*)\s*$", re.I)
ORDINARY = re.compile(
    r"\b(?:karta|karty|karcie|kartę|kartą|kart|kartom|kartami|kartach)\s+"
    r"(?:do\s+gry|kredytow\w*|płatnicz\w*|biblioteczn\w*|pamięci|"
    r"graficzn\w*|SIM\b|tarota\b|perforowan\w*)"
    r"|\b(?:talia|talii|talię|talią|tasowanie|tasowania)\s+kart\b", re.I)
# Do not change historic identifiers or file paths. Keep visible atlasref descriptions.
IDENTIFIER = re.compile(
    r"\\(?:label|ref|eqref|pageref|autoref|cref|Cref|atlasref|input|include)\s*\{[^{}\n]*\}")


def mask_identifiers(source: str) -> str:
    return IDENTIFIER.sub(lambda m: " " * len(m.group()), source)


def violations(path: str, source: str) -> list[tuple[int, str]]:
    clean = mask_identifiers(source)
    in_geometry = bool(GEOMETRY_PATH.search(path))
    ordinary = [m.span() for m in ORDINARY.finditer(clean)]
    errors = []
    for m in CARD.finditer(clean):
        if any(a <= m.start() and m.end() <= b for a, b in ordinary):
            continue
        # The context window spans line breaks, including theorem titles
        # and the continuation of an inflected phrase.
        left = clean[max(0, m.start()-100):m.start()]
        right = clean[m.end():m.end()+100]
        if in_geometry or GEOMETRY_CONTEXT.search(left) or GEOMETRY_CONTEXT.search(right):
            line = source.count("\n", 0, m.start()) + 1
            errors.append((line, m.group()))
    return errors


def self_test() -> None:
    dg = "chapters/pl/differential_geometry_and_topology/01.tex"
    az = "drafts/pl/complex_analysis_i/15.tex"
    for word in ("karta", "karty", "karcie", "kartę", "kartą", "kart",
                 "kartom", "kartami", "kartach", "KARTY"):
        for path in (dg, az):
            assert violations(path, word), (path, word)
    generic = "chapters/pl/functional_analysis/01.tex"
    for source in ("karty współrzędnych", "rozmaitość z\nkartą",
                   "zmiana\nkart", "karta lokalna",
                   r"\atlasref{X::karta}{karta współrzędnych}"):
        assert violations(generic, source), source
    for source in ("mapa", "mapa współrzędnych", "odwzorowanie",
                   "iloczyn kartezjański", "kartka", "karty do gry",
                   "talia kart", r"\label{karta}", r"\ref{kart}",
                   r"\atlasref{DG::karta}{mapa lokalna}"):
        assert not violations(dg, source), source
    assert violations(az, "Pierwsza mapa.\nWybieramy kartę celu.") == [(2, "kartę")]
    assert not violations("chapters/pl/probability_volume_i/01.tex", "Losujemy dwie karty.")
    print("Chart terminology self-test: PASS")


def git(*args: str) -> list[str]:
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).splitlines()


def is_source(path: Path) -> bool:
    try:
        relative = path.relative_to(ROOT).as_posix()
    except ValueError:
        return False
    return (path.is_file() and path.suffix.lower() == ".tex"
            and any(relative.startswith(d + "/") for d in SOURCE_DIRS))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--self-test", action="store_true")
    mode.add_argument("--all", action="store_true")
    mode.add_argument("--changed-from")
    mode.add_argument("--paths", nargs="+")
    args = parser.parse_args()
    if args.self_test:
        self_test()
        return 0
    if args.all:
        paths = [p for d in SOURCE_DIRS for p in (ROOT / d).rglob("*.tex")]
    elif args.paths:
        paths = [(ROOT / p).resolve() for p in args.paths]
    else:
        base = args.changed_from
        head = os.environ.get("GITHUB_SHA", "HEAD")
        if not base or base == "0" * 40:
            paths = [ROOT / p for p in git("ls-files", "--", *SOURCE_DIRS)]
        else:
            paths = [ROOT / p for p in git("diff", "--name-only",
                     "--diff-filter=ACMRT", base, head, "--", *SOURCE_DIRS)]
    count = errors = 0
    for path in sorted(set(paths)):
        if not is_source(path):
            continue
        count += 1
        rel = path.relative_to(ROOT).as_posix()
        for line, word in violations(rel, path.read_text(encoding="utf-8")):
            print(f"TERM ERROR: {rel}:{line}: {word!r}; chart = mapa")
            errors += 1
    print(f"Chart terminology: files={count}; violations={errors}")
    return int(bool(errors))


if __name__ == "__main__":
    sys.exit(main())
