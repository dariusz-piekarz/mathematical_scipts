"""Regression examples for bounded quantifiers and elementary proof conventions."""
import itertools
import re
import unittest
from pathlib import Path
from tools.tests.logic_model_sources import logic_model_sources

ROOT = Path(__file__).resolve().parents[2]
DIR = ROOT / "chapters/pl/logic_and_set_theory"
FILE = DIR / "02-kwantyfikatory-i-podstawowe-metody-dowodzenia.tex"
TEXT = FILE.read_text(encoding="utf-8")


class TestChapter02(unittest.TestCase):
    def test_inventory_and_references(self):
        stack = []
        for op, env in re.findall(r"\\(begin|end)\{([^}]+)\}", TEXT):
            if op == "begin":
                stack.append(env)
            else:
                self.assertTrue(stack)
                self.assertEqual(stack.pop(), env)
        self.assertFalse(stack)
        labels = re.findall(r"\\label\{([^}]+)\}", TEXT)
        self.assertEqual(len(labels), len(set(labels)))
        all_labels = {label for path in logic_model_sources(DIR)
                      for label in re.findall(r"\\label\{([^}]+)\}",
                                              path.read_text("utf-8"))}
        self.assertFalse(set(re.findall(r"\\ref\{([^}]+)\}", TEXT)) - all_labels)

    def test_bounded_quantifier_laws_including_empty_domains(self):
        for size in range(5):
            for values in itertools.product((False, True), repeat=size):
                self.assertEqual(not all(values), any(not p for p in values))
                self.assertEqual(not any(values), all(not p for p in values))
                self.assertEqual(sum(values) == 1, any(
                    values[x] and all(not values[y] or y == x for y in range(size))
                    for x in range(size)))

    def test_mixed_quantifiers_and_renaming(self):
        for a,b in itertools.product(range(4), repeat=2):
            for bits in itertools.product((False, True), repeat=a*b):
                p = lambda x,y: bits[x*b+y]
                self.assertEqual(all(all(p(x,y) for y in range(b)) for x in range(a)),
                                 all(all(p(x,y) for x in range(a)) for y in range(b)))
                lhs = any(all(p(x,y) for x in range(a)) for y in range(b))
                rhs = all(any(p(x,y) for y in range(b)) for x in range(a))
                self.assertTrue(not lhs or rhs)
        D = (0, 1)
        self.assertTrue(all(any(x != y for y in D) for x in D))
        self.assertTrue(all(any(u != v for v in D) for u in D))
        self.assertFalse(all(any(y != y for y in D) for _ in D))

    def test_parity_and_induction_examples(self):
        for n in range(-50, 51):
            self.assertEqual(n % 2, n*n % 2)
            self.assertEqual(n*(n+1) % 2, 0)
        for n in range(51):
            self.assertEqual(2*sum(range(n+1)), n*(n+1))
            self.assertEqual(sum(range(1,2*n+2,2)), (n+1)**2)
        self.assertIn("minimalności mianownika", TEXT)
        self.assertIn("nie wymaga usuwania", TEXT)


if __name__ == "__main__":
    unittest.main()
