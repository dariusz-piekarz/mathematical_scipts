"""Finite models of quotient operations and lattice/poset laws."""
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


class TestQuotientsOrders(unittest.TestCase):
    def test_source_integrity(self):
        labels = {label for path in logic_model_sources(DIR)
                  for label in re.findall(r"\\label\{([^}]+)\}", path.read_text())}
        for n in (5,6):
            text = next(DIR.glob(f"{n:02d}-*")).read_text()
            stack = []
            for typ, env in re.findall(r"\\(begin|end)\{([^}]+)\}", text):
                if typ == "begin":
                    stack.append(env)
                else:
                    self.assertTrue(stack)
                    self.assertEqual(stack.pop(), env)
            self.assertFalse(stack)
            self.assertFalse(set(re.findall(r"\\ref\{([^}]+)\}", text)) - labels)

    def test_congruence_operations_and_quotient_factor(self):
        for m in range(1,7):
            vals = list(range(-8,9))
            for a,b in itertools.product(vals, repeat=2):
                ap,bp = a+m,b-2*m
                self.assertEqual((a+b)%m,(ap+bp)%m)
                self.assertEqual((a*b)%m,(ap*bp)%m)
                self.assertEqual(a%m,ap%m)
        # Equality classes for rational numbers (including negative denominators).
        self.assertEqual(1*4,2*2)
        self.assertEqual(1*(-4),(-2)*2)
        self.assertEqual(5*36,30*6)

    def test_saturated_sets_and_lattice_order(self):
        X = frozenset(range(4))
        cls = lambda x: frozenset(y for y in X if y%2 == x%2)
        con = lambda A: frozenset().union(*(cls(x) for x in A))
        sets = powerset(X)
        for A,B in itertools.product(sets,repeat=2):
            self.assertEqual(A <= B, A&B == A)
            self.assertEqual(A <= B, A|B == B)
            self.assertEqual(con(A|B),con(A)|con(B))
            self.assertEqual(con(con(A)),con(A))
            self.assertTrue(A <= con(A))
        for family in powerset(powerset(range(2))):
            X2 = frozenset(range(2))
            lows = [D for D in powerset(X2) if all(D <= A for A in family)]
            self.assertEqual(frozenset().union(*lows), X2.intersection(*family))

    def test_finite_poset_hasse_and_lex(self):
        P = powerset(range(3))
        covers = lambda a,b: a < b and not any(a < x < b for x in P)
        for a,b in itertools.product(P, repeat=2):
            seen, todo = {a}, [a]
            while todo:
                x = todo.pop()
                for y in P:
                    if covers(x,y) and y not in seen:
                        seen.add(y)
                        todo.append(y)
            self.assertEqual(a <= b, b in seen)
        T = list(itertools.product(range(3),repeat=2))
        for a,b,c in itertools.product(T,repeat=3):
            if a <= b <= c:
                self.assertLessEqual(a,c)


if __name__ == "__main__":
    unittest.main()
