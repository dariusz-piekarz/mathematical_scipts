#!/usr/bin/env python3
"""Enforce Polish sequential compactness terminology in mathematical TeX."""
import argparse
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
ROOTS = ("chapters/pl", "books/pl", "sources/pl", "drafts/pl", "shared/pl", "latex/pl")
NOUN = r"\bzwarto(?:ść|ści|ścią|ściom|ściami|ściach)\b"
ADJ = r"\bzwart(?:y|a|e|ą|ego|ej|emu|ym|ych|ymi|i)\b"
SEQ = r"\bsekwencyjn\w*\b"
PATTERN = re.compile(
    rf"(?:{NOUN}\s+{SEQ}|{SEQ}\s+{NOUN}|{SEQ}\s+{ADJ}|{ADJ}\s+{SEQ})",
    re.IGNORECASE,
)
# Preserve offsets and line numbers when removing TeX syntax.
MASK = re.compile(
    r"(?<!\\)%[^\n]*|\\(?:label|ref|eqref|pageref|autoref|cref|Cref)\*?\{[^{}]*\}"
    r"|\\(?:textbf|textit|emph|textnormal|textrm)\s*(?=\{)|[{}~]|\\ "
)

def prose(source):
    return MASK.sub(lambda m: re.sub(r"[^\n]", " ", m.group()), source)

def violations(source):
    return list(PATTERN.finditer(prose(source)))

def self_test():
    bad = ("zwartość sekwencyjna", "zwartości sekwencyjnej",
           "zwartością sekwencyjną", "sekwencyjna zwartość",
           "sekwencyjnie zwarty", "sekwencyjnie zwartymi",
           "zwarta sekwencyjnie", "ZWARTOŚĆ SEKWENCYJNA",
           "zwartość\nsekwencyjna", r"zwartość~\emph{sekwencyjna}",
           r"\textbf{sekwencyjnie} zwarty")
    good = ("zwartość ciągowa", "ciągowo zwarty", "zwartość",
            "algorytm sekwencyjny", "sekwencyjnie wykonywany",
            r"\label{zwartość sekwencyjna}", "% zwartość sekwencyjna")
    for sample in bad:
        assert len(violations(sample)) == 1, sample
    for sample in good:
        assert not violations(sample), sample
    print(f"Self-test: {len(bad) + len(good)} cases PASS")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--paths", nargs="+")
    args = parser.parse_args()
    if args.self_test:
        self_test()
        return 0
    paths = ([ROOT / p for p in args.paths] if args.paths else
             [p for d in ROOTS for p in (ROOT / d).rglob("*.tex")])
    count = 0
    errors = 0
    for path in sorted(set(paths)):
        source = path.read_text(encoding="utf-8")
        count += 1
        for match in violations(source):
            line = source.count("\n", 0, match.start()) + 1
            print(f"TERM ERROR: {path.relative_to(ROOT)}:{line}: use zwartość ciągowa / ciągowo zwarty")
            errors += 1
    print(f"Sequential compactness audit: files={count}; violations={errors}")
    return int(errors != 0)

if __name__ == "__main__":
    raise SystemExit(main())
