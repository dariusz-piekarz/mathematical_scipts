#!/usr/bin/env python3
"""Conservative source audit for the Atlas Lebesgue notation.

Explicit alternative declarations are errors; ambiguous uses are review
candidates, not automatic replacements. This is not a TeX semantic parser.
"""
import argparse
from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
LEB = r"Lebesgue(?:['’]a)?"
ALT = r"(?:\\mathcal\s*(?:\{L\}|L)\s*\^\s*(?:\{[^{}]+\}|[a-zA-Z0-9])|\\lambda(?![a-zA-Z_])|m(?:_\{?[a-zA-Z0-9]+\}?)?)"
DECL = re.compile(
    r"miar[ęa]\s+(?:zewnętrzną\s+|borelowską\s+)?" + LEB
    + r"\s+(?:oznaczamy\s+przez|oznaczmy\s+przez|oznacza|oznaczoną\s+przez)\s*\$\s*"
    + ALT + r"\s*\$",
    re.IGNORECASE,
)
CALL = re.compile(r"\\mathcal\s*(?:\{L\}|L)\s*\^\s*(?:\{[^{}]+\}|[a-zA-Z0-9])\s*\(")
DIFF = re.compile(r"(?:\\mathrm\s*(?:\{d\}|d)|\\dd)\s*[a-zA-Z](?![a-zA-Z_])")
CONTEXT = re.compile(LEB + r"|\\lambda\s*_", re.IGNORECASE)
COMMENT = re.compile(r"(?<!\\)%.*$")
LISTING = re.compile(r"\\begin\{(lstlisting|verbatim|minted)\}.*?\\end\{\1\}", re.S)
DG11 = "chapters/pl/differential_geometry_and_topology/11-tensor-metryczny-dlugosc-i-miara.tex"


def findings(source, path):
    lines = [COMMENT.sub("", line) for line in source.splitlines()]
    body = "\n".join(lines)
    body = LISTING.sub(lambda m: "\n" * m.group().count("\n"), body)
    lines = body.splitlines()
    result = []
    for m in DECL.finditer(body):
        result.append(("error", body.count("\n", 0, m.start()) + 1,
                       "explicit alternative Lebesgue measure declaration"))
    for i, line in enumerate(lines):
        nearby = "\n".join(lines[max(0, i-6):i+7])
        if CALL.search(line) and (CONTEXT.search(nearby) or path == DG11):
            severity = "error" if path == DG11 else "review"
            result.append((severity, i+1, "possible alternate Lebesgue measure symbol"))
        if DIFF.search(line) and CONTEXT.search(nearby) and (
            r"\int" in line or r"\int" in "\n".join(lines[max(0,i-2):i])
        ):
            result.append(("review", i+1, "check whether differential is Lebesgue, Riemann or other"))
    return result


class ScannerTests(unittest.TestCase):
    def test_canonical(self):
        self.assertEqual(findings(r"miarę Lebesgue'a oznaczamy przez $\lambda_n$." "\n"
                                  r"$\int f(x)\,\mathrm d\lambda_n(x)$", "x"), [])

    def test_alternative(self):
        self.assertEqual(findings(r"miarę Lebesgue'a oznaczamy przez $\mathcal L^n$.", "x")[0][0], "error")
        self.assertEqual(findings(r"$\mathcal L^k(A)$", DG11)[0][0], "error")

    def test_ambiguous(self):
        self.assertEqual(findings(r"$\lambda=2,\ \mathcal L^n(X)$", "x"), [])
        self.assertEqual(findings(r"Całka Lebesgue'a" "\n" r"$\int f(t)\,\dd t$", "x")[0][0], "review")
        self.assertEqual(findings(r"$\int f(t)\,\dd W_t$", "x"), [])
        self.assertEqual(findings(r"% miarę Lebesgue'a oznaczamy przez $m$.", "x"), [])

    def test_sigma_algebra(self):
        self.assertEqual(findings(r"miara Lebesgue'a $\lambda_n$ na $\mathcal L_n$.", "x"), [])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        return 0 if unittest.TextTestRunner(verbosity=2).run(
            unittest.defaultTestLoader.loadTestsFromTestCase(ScannerTests)).wasSuccessful() else 1
    paths = sorted(p for base in ("chapters/pl", "books/pl", "shared/pl", "latex/pl")
                   for p in (args.root / base).rglob("*.tex"))
    if not paths:
        print("No active LaTeX files found", file=sys.stderr)
        return 2
    counts = {"error": 0, "review": 0}
    for path in paths:
        rel = path.relative_to(args.root).as_posix()
        for severity, line, message in findings(path.read_text(encoding="utf-8"), rel):
            counts[severity] += 1
            print(f"{rel}:{line}: {severity}: {message}")
    print(f"Files: {len(paths)}; errors: {counts['error']}; review candidates: {counts['review']}")
    return int(bool(counts["error"]))


if __name__ == "__main__":
    sys.exit(main())
