"""Conservative source regression for explicit RTPC integration notation.

Detect mathematical blocks with integral signs but no differential or
integrator. Nested integrals and forms must be reviewed separately:
this check is not a TeX parser or a proof of complete notation coverage.
"""
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[2]
MATH = re.compile(r"(?<!\\)\$([^$]+)(?<!\\)\$|\\\[([\s\S]*?)\\\]")
INTEGRAL = re.compile(r"\\(?:int|iint|iiint|oint)(?![A-Za-z])")
DIFFERENTIAL = re.compile(r"\\mathrm\s*d|\\mathrm\{d\}|\\dd\b|\\,d[a-z]|\\differential")
FORMS = {
    r"\int_{\partial^* A}\omega",
    r"\int_{\partial[a,b]}G",
}


def missing_differentials(source):
    for match in MATH.finditer(source):
        expression = match.group(1) if match.group(1) is not None else match.group(2)
        if INTEGRAL.search(expression) and not DIFFERENTIAL.search(expression):
            if expression.strip() not in FORMS:
                yield source.count("\n", 0, match.start()) + 1, expression.strip()


class IntegralNotation(unittest.TestCase):
    def test_detects_bare_integrals(self):
        for expression in (r"$\int_a^b f$", r"$\int_A h+2\eta$",
                           "$" + r"\int_a^{a+h}|v|" + "\n" + r"\to0$"):
            self.assertTrue(list(missing_differentials(expression)))

    def test_explicit_differentials_and_iterated_integrals(self):
        for expression in (r"$\int_a^b f(t)\,\mathrm dt$",
                           r"$\int_A f(x)\,\mathrm d\mu(x)$",
                           r"$\int_a^b f(t)\,\mathrm dg(t)$",
                           r"$\int_a^b\int_c^d f(s,t)\,\mathrm dt\,\mathrm ds$",
                           r"$\int_{\partial^* A}\omega$"):
            self.assertEqual(list(missing_differentials(expression)), [])

    def test_all_catalogued_rtpc_and_ru_chapters(self):
        catalog = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))
        books = [b for b in catalog["books"]
                 if b["id"] in {"extended_differentiation_integration", "fractional_calculus"} and b["language"] == "pl"]
        self.assertEqual(len(books), 2)
        self.assertTrue(all(b["chapters"] for b in books))
        failures = []
        for path in (p for book in books for p in book["chapters"]):
            source = (ROOT / path).read_text(encoding="utf-8")
            failures.extend(f"{path}:{line}: {expr}" for line, expr in missing_differentials(source))
        self.assertFalse(failures, "\n".join(failures))


if __name__ == "__main__":
    unittest.main()
