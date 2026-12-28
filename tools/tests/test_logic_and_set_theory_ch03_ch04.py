"""Finite regressions and source integrity for sets and relations."""
import itertools
import re
import unittest
from pathlib import Path
from tools.tests.logic_model_sources import logic_model_sources

ROOT = Path(__file__).resolve().parents[2]
DIR = ROOT / "chapters/pl/logic_and_set_theory"


def powerset(A):
    A = tuple(A)
    return [frozenset(x for x, bit in zip(A, bits) if bit)
            for bits in itertools.product((0, 1), repeat=len(A))]


class TestSetsRelations(unittest.TestCase):
    def test_source_integrity(self):
        labels = {label for path in logic_model_sources(DIR)
                  for label in re.findall(r"\\label\{([^}]+)\}",
                                          path.read_text("utf-8"))}
        for n in (3, 4):
            path = next(DIR.glob(f"{n:02d}-*"))
            text = path.read_text()
            stack = []
            for typ, env in re.findall(r"\\(begin|end)\{([^}]+)\}", text):
                if typ == "begin":
                    stack.append(env)
                else:
                    self.assertTrue(stack)
                    self.assertEqual(stack.pop(), env)
            self.assertFalse(stack)
            self.assertFalse(set(re.findall(r"\\ref\{([^}]+)\}", text)) - labels)

    def test_set_identities_and_empty_families(self):
        U = frozenset(range(3))
        sets = powerset(U)
        for A, B, C in itertools.product(sets, repeat=3):
            self.assertEqual((A-B)-C, A-(B|C))
            self.assertEqual(A-(B-C), (A-B)|(A&C))
            self.assertEqual((A^B)^C, A^(B^C))
            self.assertEqual(set(powerset(A&B)),
                             set(powerset(A)) & set(powerset(B)))
        for A in sets:
            for fam in [(), (sets[0],), (sets[1], sets[2])]:
                union = frozenset().union(*fam)
                inter = U.intersection(*fam)
                rel_inter = A.intersection(*(A-B for B in fam))
                rel_union = frozenset().union(*(A-B for B in fam))
                self.assertEqual(A-union, rel_inter)
                self.assertEqual(A-inter, rel_union)

    def test_kuratowski_pairs_with_equal_coordinates(self):
        X = powerset({0, 1, 2})
        enc = lambda a,b: frozenset((frozenset((a,)), frozenset((a,b))))
        pairs = [(a,b) for a,b in itertools.product(X, repeat=2)]
        codes = [enc(a,b) for a,b in pairs]
        self.assertEqual(len(set(codes)), len(pairs))
        for a,b in pairs:
            self.assertEqual(len(enc(a,b)), 1 if a == b else 2)

    def test_relation_images_indexed_intersections(self):
        A, B = frozenset(range(3)), frozenset(range(2))
        for R in powerset(itertools.product(A,B)):
            img = lambda X: frozenset(b for a,b in R if a in X)
            pre = lambda Y: frozenset(a for a,b in R if b in Y)
            left_unique = all(sum((a,b) in R for a in A) <= 1 for b in B)
            right_unique = all(sum((a,b) in R for b in B) <= 1 for a in A)
            sets_A, sets_B = powerset(A), powerset(B)
            self.assertEqual(left_unique, all(img(X&Y) == img(X)&img(Y)
                                              for X,Y in itertools.product(sets_A,repeat=2)))
            self.assertEqual(right_unique, all(pre(X&Y) == pre(X)&pre(Y)
                                               for X,Y in itertools.product(sets_B,repeat=2)))
            if left_unique:
                for X,Y,Z in itertools.product(sets_A, repeat=3):
                    self.assertEqual(img(X&Y&Z), img(X)&img(Y)&img(Z))
            if right_unique:
                for X,Y,Z in itertools.product(sets_B, repeat=3):
                    self.assertEqual(pre(X&Y&Z), pre(X)&pre(Y)&pre(Z))
            self.assertEqual(img(A) == B, all(any((a,b) in R for a in A) for b in B))
            self.assertEqual(pre(B) == A, all(any((a,b) in R for b in B) for a in A))


if __name__ == "__main__":
    unittest.main()
