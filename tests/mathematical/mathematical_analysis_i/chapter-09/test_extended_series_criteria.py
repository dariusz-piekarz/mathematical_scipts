"""Exact finite algebra regressions for the new positive-series criteria."""
from fractions import Fraction as F
from pathlib import Path
import re
import unittest


class ExtendedSeriesCriteria(unittest.TestCase):
    def test_canonical_labels(self):
        root = Path(__file__).resolve().parents[4]
        chapter = root / "chapters/pl/mathematical_analysis_i/09-szeregi-liczbowe.tex"
        labels = re.findall(r"\\label\{([^}]+)\}", chapter.read_text(encoding="utf-8"))
        for label in (
            "ma1:thm:kummer-test",
            "ma1:thm:raabe-test",
            "ma1:thm:gauss-test",
            "ma1:lem:bertrand-harmonic-weights",
            "ma1:thm:bertrand-test",
            "ma1:ex:kummer-weights",
            "ma1:ex:raabe-test",
            "ma1:ex:gauss-critical",
            "ma1:ex:bertrand-refines-raabe",
            "ma1:ex:bertrand-critical",
        ):
            self.assertEqual(labels.count(label), 1, label)

    def test_kummer_telescope_and_raabe(self):
        a = {n: F(1, n*(n+1)) for n in range(1, 42)}
        for N in range(1, 10):
            terms = []
            for n in range(N, 41):
                R = n*(a[n]/a[n+1]-1)
                K = n*a[n]/a[n+1]-(n+1)
                self.assertEqual(R, 2)
                self.assertEqual(K, R-1)
                terms.append(K*a[n+1])
                self.assertEqual(sum(terms), N*a[N]-(n+1)*a[n+1])

    def test_gauss_critical_example(self):
        for n in range(1, 41):
            a, b = F(1, n+1), F(1, n+2)
            eps = a/b-1-F(1, n)
            self.assertEqual(eps, -F(1, n*(n+1)))
            self.assertLessEqual(abs(eps), F(1,n*n))
            self.assertEqual(n*a/((n+1)*b), 1+F(n,n+1)*eps)

    def test_gauss_finite_product_bound(self):
        for N in range(2, 8):
            prod, total = F(1), F(0)
            for n in range(N, 40):
                t = F(1, n*n)
                prod *= 1-t
                total += t
                self.assertGreaterEqual(prod, 1-total)
                self.assertGreaterEqual(1/(1+t), 1-t)

    def test_bertrand_exact_weights_and_boundary(self):
        H, J = {0: F(0)}, {0: F(0)}
        p = {}
        for n in range(1, 42):
            H[n] = H[n-1]+F(1,n)
            p[n] = n*H[n]
            J[n] = J[n-1]+1/p[n]
        for n in range(1, 41):
            self.assertEqual(p[n+1], (n+1)*H[n]+1)
            a, a_next = 1/(n*H[n]**2), 1/((n+1)*H[n+1]**2)
            B = H[n]*(n*(a/a_next-1)-1)
            self.assertEqual(B, 2+1/((n+1)*H[n]))
            self.assertEqual(p[n]*a/a_next-p[n+1], B-1)
            b, b_next = 1/(p[n]*J[n]**2), 1/(p[n+1]*J[n+1]**2)
            K = p[n]*b/b_next-p[n+1]
            self.assertEqual(K, 2/J[n]+1/(p[n+1]*J[n]**2))
            if n >= 2:
                self.assertLessEqual(b, 1/J[n-1]-1/J[n])
                self.assertLessEqual(a, 1/H[n-1]-1/H[n])


if __name__ == "__main__":
    unittest.main()
