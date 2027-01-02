"""Conservative source regression for explicit integral notation in RU.

An integral sign must have an explicit lower index (domain or lower limit).
Each math block must have at least as many differential/integrator markers
as integral signs. Semantic correctness of bounds, upper limits, variables,
and nested integrals is verified by the independent R3/S3 audits, not inferred
from this lexical test.
"""
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[2]
MATH = re.compile(
    r"\\\[([\s\S]*?)\\\]|\\\(([\s\S]*?)\\\)|"
    r"(?<!\\)\$\$([\s\S]*?)(?<!\\)\$\$|(?<!\\)\$([^$]+)(?<!\\)\$"
)
INTEGRAL = re.compile(r"\\(?:int|iint|iiint|oint)(?![A-Za-z])")
DIFFERENTIAL = re.compile(
    r"\\mathrm\s*d|\\mathrm\{d\}|\\dd\b|\\,d[a-z]|\\differential"
)
LOWER = re.compile(r"\s*(?:\\limits\s*)?_")


def violations(source):
    # Source comments do not belong to mathematical expressions.
    source = re.sub(r"(?<!\\)%[^\n]*", "", source)
    for m in INTEGRAL.finditer(source):
        if not LOWER.match(source, m.end()):
            yield source.count("\n", 0, m.start()) + 1, "integral without explicit domain/lower limit"
    covered = 0
    for m in MATH.finditer(source):
        expression = next(g for g in m.groups() if g is not None)
        signs = len(INTEGRAL.findall(expression))
        covered += signs
        if signs > len(DIFFERENTIAL.findall(expression)):
            yield source.count("\n", 0, m.start()) + 1, "too few explicit differentials in math block"
    if covered != len(INTEGRAL.findall(source)):
        yield 1, "some integral signs lie outside recognized math blocks"


class FractionalIntegralNotation(unittest.TestCase):
    def test_examples(self):
        for bad in (r"$\int f(x)\,\mathrm dx$", r"$\int_0^1f(x)$",
                    r"$\int_A\int_B f(x,y)\,\mathrm d\lambda_1(x)$"):
            self.assertTrue(list(violations(bad)), bad)
        for good in (r"$\int_A f(x)\,\mathrm d\lambda_n(x)$",
                     r"\[\int_0^1\int_0^t f(r,t)\,\mathrm d\lambda_1(r)\,\mathrm d\lambda_1(t)\]",
                     r"\(\int_\Gamma f(z)\,\mathrm dz\)"):
            self.assertEqual(list(violations(good)), [], good)

    def test_all_ru_chapters(self):
        catalog = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))
        book = next(b for b in catalog["books"] if b["id"] == "fractional_calculus")
        self.assertTrue(book["chapters"])
        failures = []
        for path in book["chapters"]:
            source = (ROOT / path).read_text(encoding="utf-8")
            failures.extend(f"{path}:{line}: {why}" for line, why in violations(source))
        self.assertFalse(failures, "\n".join(failures))


if __name__ == "__main__":
    unittest.main()
