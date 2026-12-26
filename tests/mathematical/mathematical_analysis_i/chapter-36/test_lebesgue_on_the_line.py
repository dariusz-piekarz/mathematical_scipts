"""Finite regression witnesses for AM1-36 (not general proofs)."""
from fractions import Fraction as Q
from pathlib import Path
import math
import unittest

ROOT = Path(__file__).resolve().parents[4]
SOURCE = ROOT / "chapters/pl/mathematical_analysis_i/36-calka-lebesguea.tex"


class LebesgueOnTheLine(unittest.TestCase):
    def test_canonical_simple_approximation(self):
        for f in (Q(0), Q(1, 3), Q(9, 2), Q(101, 7)):
            vals = [Q(int(2**n * min(f, n)), 2**n) for n in range(1, 16)]
            self.assertEqual(vals, sorted(vals))
            for n, value in enumerate(vals, 1):
                self.assertLessEqual(value, f)
                if n > f:
                    self.assertLess(f - value, Q(1, 2**n))

    def test_concentrating_mass(self):
        for m in (1, 2, 4, 8, 32, 128):
            self.assertEqual(m * Q(1, m), 1)
        for x in (Q(1, 3), Q(1, 9), Q(99, 100)):
            m = x.denominator // x.numerator + 1
            self.assertLess(Q(1, m), x)

    def test_geometric_series_integral_bounds(self):
        for k in range(100):
            self.assertGreaterEqual(Q(1, 2*k+1), Q(1, 2*(k+1)))
            self.assertLessEqual(Q(1, (k+1)*(2*k+1)), Q(1, (k+1)**2))

    def test_layer_cake_simple_function(self):
        heights = (Q(1), Q(3), Q(4))
        lengths = (Q(1, 4), Q(1, 2), Q(1, 4))
        cuts = (Q(0),) + heights
        direct = sum(h*w for h, w in zip(heights, lengths))
        layers = sum((b-a)*sum(w for h, w in zip(heights, lengths) if h > a)
                     for a, b in zip(cuts, cuts[1:]))
        self.assertEqual(direct, layers)

    def test_conditional_improper_partial_integrals(self):
        for n in (2, 4, 8, 16, 32):
            even = sum(Q(1, 2*j) for j in range(1, n+1))
            odd = sum(Q(1, 2*j-1) for j in range(1, n+1))
            self.assertGreater(odd, even)
            self.assertLess(odd-even, 1)
            self.assertEqual(even, sum(Q(1, j) for j in range(1, n+1))/2)

    def test_laplace_moment_finite_truncation(self):
        for t in (0.5, 1.0, 2.0):
            r = 30/t
            partial = (1-math.exp(-t*r)*(1+t*r))/t**2
            self.assertAlmostEqual(partial, 1/t**2, places=9)

    def test_active_chapter_labels_and_external_owners(self):
        source = SOURCE.read_text(encoding="utf-8-sig")
        labels = ("ma1:thm:lebesgue-measure", "ma1:thm:lebesgue-monotone",
                  "ma1:thm:lebesgue-fatou", "ma1:thm:lebesgue-dominated",
                  "ma1:ex:lebesgue-concentration", "ma1:thm:lebesgue-layer-cake",
                  "ma1:thm:lebesgue-riemann", "ma1:thm:lebesgue-ftc",
                  "ma1:thm:lebesgue-substitution", "ma1:thm:lebesgue-parameter-derivative")
        for label in labels:
            self.assertEqual(source.count(r"\label{" + label + "}"), 1, label)
        for target in ("ME-04::thm:lebesgue-exists", "ME-08::thm:riemann-criterion",
                       "GMT-02::thm:FTC-lebesgue-25", "AM2-29::ma2:ch:lebesgue-euclidean"):
            self.assertIn(r"\atlasref{" + target + "}", source)
        self.assertIn(r"\atlasref{RTPC-03::rtpc:thm:ac-lebesgue}", source)
        self.assertIn(r"\atlasref{ME-13::thm:change-variables-13}", source)
        self.assertNotIn(r"\ref{rtpc:thm:ac-lebesgue}", source)


if __name__ == "__main__":
    unittest.main()
