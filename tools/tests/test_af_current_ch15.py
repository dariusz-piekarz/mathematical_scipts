"""Regression contracts and finite numerical models for the prospective AF-15."""
from pathlib import Path
from fractions import Fraction
import re
import unittest

HERE = Path(__file__).resolve().parent
REPO = next((p for p in (HERE.parents[1], Path("/tmp/atlas-ci-repair"))
             if (p / "chapters/pl/functional_analysis").exists()), None)
SOURCE = next((p for p in (HERE / "15-zwartosc-slaba-i-osiaganie-kresu.tex",
          REPO / "chapters/pl/functional_analysis/15-zwartosc-slaba-i-osiaganie-kresu.tex")
          if p.exists()), None)

class Chapter15(unittest.TestCase):
    def setUp(self):
        self.s = SOURCE.read_text(encoding="utf-8")

    def test_structure_labels_and_references(self):
        context = "\n".join(p.read_text(encoding="utf-8")
                             for p in (REPO/"chapters/pl/functional_analysis").glob("*.tex")
                             if p != SOURCE and int(p.name[:2]) in (*range(1,14),14,26))
        labels = re.findall(r"\\label\{([^}]+)\}",self.s)
        self.assertEqual(len(labels),len(set(labels)))
        old = re.findall(r"\\label\{([^}]+)\}",context)
        self.assertFalse(set(old)&set(labels))
        self.assertTrue(set(re.findall(r"\\ref\{([^}]+)\}",self.s))<=set(old+labels))
        for env in ["twierdzenie","lemat","stwierdzenie","wniosek","definicja","proof","przyklad","uwaga"]:
            self.assertEqual(self.s.count(r"\begin{"+env+"}"),self.s.count(r"\end{"+env+"}"))
        for title in ("thm:af15-krein-smulian","thm:af15-james","thm:af15-krein-hull",
                      "prop:af15-weak-cauchy-bidual","lem:af15-weighted-increments",
                      "lem:af15-tail-hulls","lem:af15-stabilization"):
            self.assertIn(title,labels)

    def test_weighted_increments_finite_support_model(self):
        # p = max of two linear evaluations; decreasing convex sets with
        # first coordinate in [1,2], second coordinate in [0,1/n].
        p = max
        beta = [Fraction(1,1),Fraction(1,2),Fraction(1,6),Fraction(1,24)]
        s = (Fraction(0),Fraction(0))
        for n,b in enumerate(beta,1):
            prev = p(s)
            a = (Fraction(1),Fraction(1,n))
            s = tuple(u+b*v for u,v in zip(s,a))
            self.assertGreaterEqual(p(s)-prev,b*Fraction(1,2))
        self.assertIn(r"p(s_n)-p(s_{n-1})\ge\beta_n r",self.s)

    def test_factorial_tail(self):
        for n in range(1,20):
            prod = 1
            rest = Fraction(0)
            for k in range(n+1,n+20):
                prod *= k
                rest += Fraction(1,prod)
            self.assertLessEqual(rest,Fraction(1,n))

    def test_triangular_array_and_positive_bound(self):
        eps = Fraction(4,5)
        for n in range(1,10):
            # exact idealised triangle; all later f_j(x_n) vanish
            vals = [Fraction(1) if j<n else Fraction(0) for j in range(1,11)]
            for j in range(1,n):
                self.assertGreater(vals[j-1],3*eps/4)
        self.assertIn(r"g_j-g_\infty",self.s)
        self.assertIn(r"\liminf_n(g_n(c)-g_\infty(c))\le0",self.s)

    def test_norm_attainment_counterexample(self):
        for n in range(1,30):
            partial = sum(Fraction(1,2**k) for k in range(1,n+1))
            self.assertEqual(partial,1-Fraction(1,2**n))
            self.assertLess(partial,1)
        self.assertIn(r"wbrew $x_n\to0$",self.s)

    def test_nonconvex_slices(self):
        for r in range(1,10):
            candidates=[n for n in range(1,15) if n<=r]
            self.assertEqual(len(candidates),r)
        for eta in (Fraction(1,10),Fraction(1,100)):
            # Finite dual-test model: b_n=2/n^2 and n*b_n tends to zero.
            n=1+int(2/eta)
            self.assertLess(Fraction(2,n),eta)
        self.assertIn("warunek o ograniczonych przecięciach bez wypukłości",self.s)

    def test_mazur_block_averages_model(self):
        # Orthonormal unit vectors: average of m terms has squared norm 1/m.
        for j in range(1,4):
            m=4**j+1
            self.assertLess(m*Fraction(1,m)**2,Fraction(1,4**j))
        self.assertIn(r"\label{lem:af15-mazur}",self.s)

    def test_weak_cauchy_counterexample_geometric_pairing(self):
        # finite approximants to pairing with an l1 sequence.
        for n in range(1,20):
            self.assertEqual(sum(Fraction(1,2**k) for k in range(1,n+1)),1-Fraction(1,2**n))
        self.assertIn(r"f(x_{n_k}-x_{m_k})\to0",self.s)
        self.assertIn("nie jest słabo zupełna ciągowo",self.s)

if __name__ == "__main__":
    unittest.main()
