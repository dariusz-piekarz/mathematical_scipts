"""Finite atomic regressions for relative differentiation; not a general proof."""
from fractions import Fraction
from itertools import product
from pathlib import Path
import re
import unittest

SOURCE = Path(__file__).resolve().parents[2] / "chapters/pl/geometric_measure_theory/02-rozniczkowanie-calek-i-miar.tex"

SOURCE03 = SOURCE.with_name("03-rozniczkowanie-miar-radona-i-gestosci.tex")

class TestDifferentiationChapter25(unittest.TestCase):
    def test_atomic_derivative(self):
        for mu in product(range(3), repeat=3):
            for nu in product(range(3), repeat=3):
                for i in range(3):
                    if mu[i]:
                        for r in (Fraction(1,4), Fraction(1,2), Fraction(1)):
                            B = [j for j in range(3) if abs(i-j)<r]
                            self.assertEqual(Fraction(sum(nu[j] for j in B),sum(mu[j] for j in B)),Fraction(nu[i],mu[i]))

    def test_atomic_maximal(self):
        for mu in product(range(3), repeat=3):
            for nu in product(range(3), repeat=3):
                values = []
                for i in range(3):
                    ratios = [Fraction(0)]
                    for r in (1,2,3):
                        B = [j for j in range(3) if abs(j-i)<r]
                        mass = sum(mu[j] for j in B)
                        if mass:
                            ratios.append(Fraction(sum(nu[j] for j in B),mass))
                    values.append(max(ratios))
                for t in (Fraction(1,2), Fraction(1), Fraction(2), Fraction(3)):
                    self.assertLessEqual(t*sum(mu[i] for i in range(3) if values[i]>t),15*sum(nu))

    def test_step_cdf(self):
        for a,m in product(range(5),repeat=2):
            def F(x):
                return a*x+(m if x>=1 else 0)
            for x in (-1,0,2):
                for h in (Fraction(-1,4),Fraction(1,4)):
                    self.assertEqual((F(x+h)-F(x))/h,a)

    def test_open_balls_approach_boundary_from_below(self):
        # An atom on the sphere is excluded, not included.
        for weights in product(range(3), repeat=3):
            for r in (1,2,3):
                target = sum(weights[j] for j in range(3) if j<r)
                for n in range(1,9):
                    q = r-Fraction(1,2**n)
                    self.assertEqual(sum(weights[j] for j in range(3) if j<q),target)

    def test_signed_atomic_derivative(self):
        for mu in product(range(3), repeat=3):
            for nu in product(range(-2,3), repeat=3):
                for i in range(3):
                    if mu[i]:
                        # Singular atoms occur precisely at zero denominator atoms.
                        ac = [nu[j] if mu[j] else 0 for j in range(3)]
                        singular = [nu[j]-ac[j] for j in range(3)]
                        self.assertEqual(singular[i],0)
                        self.assertEqual(Fraction(nu[i],mu[i]),Fraction(ac[i],mu[i]))

    def test_non_doubling_example(self):
        for n in range(1,25):
            a,b = Fraction(1,2**(2*n)),Fraction(1,2**n)
            self.assertEqual((a+b)/a,1+2**n)

    def test_maximal_interval_example(self):
        # On x>1 the maximum average of the indicator of (0,1)
        # is attained at radius x. All quantities here are exact.
        for n in range(2, 20):
            x = Fraction(n, 2) + 1
            for r in (x-1, x-Fraction(1,2), x, x+1, 2*x):
                length = max(Fraction(0), min(x+r, 1)-max(x-r, 0))
                self.assertLessEqual(length/(2*r), 1/(2*x))
            self.assertEqual(Fraction(1)/(2*x), (min(2*x, 1)-0)/(2*x))
        for p in (2, 3, 4):
            exact_lp_power = 1 + Fraction(2, 2**p*(p-1))
            self.assertLessEqual(exact_lp_power, Fraction(p*2**p*5,p-1))

    def test_relative_density_and_migration(self):
        import json
        root = SOURCE.parents[3]
        for n in range(1, 25):
            r = Fraction(1, 2**n)
            density = Fraction(2)/(2*r+2)
            self.assertEqual(1-density, r/(1+r))
            self.assertEqual((2*r+2)/(2*r), 1+1/r)
        self.assertIn(r"\label{cor:gmt03-relative-density}", SOURCE03.read_text())
        migration=json.loads((root/"catalog/gmt_expansion_migration.json").read_text())
        aliases=json.loads((root/"application/config/ALIASY_PO_SCALENIACH.json").read_text())["qualified_label_aliases"]
        lookup={(r["old_document"]+"::"+r["old_label"]):r["target_document"]+"::"+r["target_label"] for r in aliases}
        for move in migration["label_moves"]:
            self.assertEqual(lookup[move["from"]],move["to"])
            code,label=move["to"].split("::",1)
            owner=list(SOURCE.parent.glob(code[4:]+"-*.tex"))
            self.assertEqual(len(owner),1)
            self.assertIn(r"\label{"+label+"}",owner[0].read_text())
        self.assertEqual(lookup["GMT-02::thm:relative-radon-25"],"GMT-03::thm:relative-radon-25")

    def test_source(self):
        s02 = SOURCE.read_text(encoding="utf8")
        s03 = SOURCE03.read_text(encoding="utf8")
        self.assertIn(r"\label{thm:lebesgue-diff-25}", s02)
        self.assertIn(r"\label{thm:relative-radon-25}", s03)
        self.assertNotIn(r"\label{thm:relative-radon-25}", s02)
        s = s02 + "\n" + s03
        labels = re.findall(r"\\label\{([^}]+)\}",s)
        self.assertEqual(len(labels),len(set(labels)))
        for token in (r"cor:lebesgue-density-25",r"thm:gmt02-maximal-strong",r"ex:gmt02-maximal-not-l1",r"lem:relative-maximal-25",
                      r"thm:relative-lebesgue-25",r"thm:relative-radon-25",r"cor:relative-signed-25",
                      r"r_n\uparrow r",r"\mu(S^c)=0",r"\nu_s(K^c)<\varepsilon"):
            self.assertIn(token,s)
        stack = []
        for m in re.finditer(r"\\(begin|end)\{([^}]+)\}",s):
            if m[1]=="begin":
                stack.append(m[2])
            else:
                self.assertEqual(stack.pop(),m[2])
        self.assertFalse(stack)

if __name__ == "__main__":
    unittest.main()
