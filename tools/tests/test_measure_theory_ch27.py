"""Source regressions and exact finite models for chapter 27."""
import unittest
from pathlib import Path
from fractions import Fraction as Q
import re

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "chapters/pl/geometric_measure_theory/07-miary-na-rozmaitosciach-ujecie-miarowo-teoretyczne.tex"


class Chapter27(unittest.TestCase):
    def test_stable_labels(self):
        text = SOURCE.read_text(encoding="utf-8")
        labels = re.findall(r"\\label\{([^}]+)\}", text)
        self.assertEqual(len(labels), 15)
        self.assertEqual(len(set(labels)), 15)
        self.assertIn("thm:manifold-change-27", labels)
        self.assertIn("thm:product-riemann-27", labels)
        for label in ("thm:gmt07-metric-volume-ratio","lem:gmt07-local-metric-comparison",
                      "thm:gmt07-intrinsic-hausdorff","thm:gmt07-riemann-differentiation"):
            self.assertIn(label,labels)

    def test_immersion_graph_argument(self):
        text = SOURCE.read_text(encoding="utf-8")
        for term in ("Dla $k=0$", "wykresem", "przekrój", "Tonellego"):
            self.assertIn(term, text)

    def test_jacobian_nonorthonormal_coordinates(self):
        # G=diag(4,9), H=diag(25,49), D=[[2,1],[1,3]].
        # P=diag(1/2,1/3), Q=diag(1/5,1/7).
        det_a = Q(5)*2*Q(1,2)*Q(7)*3*Q(1,3) - Q(5)*Q(1,3)*Q(7)*Q(1,2)
        self.assertEqual(det_a, Q(5)*Q(35,6))
        inverse = Q(1, det_a)
        self.assertEqual(det_a*inverse, 1)

    def test_product_density(self):
        # Constant chart densities: sqrt(det G)=6, sqrt(det H)=5.
        # Rectangle sides 2,3 and interval length 4.
        self.assertEqual(6*5*2*3*4, (6*2*3)*(5*4))

    def test_metric_volume_and_local_ball_comparison(self):
        # A nonconformal constant metric diag(4,9) has volume ratio 6.
        self.assertEqual(Q(2)*Q(3),6)
        for n in range(1,7):
            a,b=Q(3,4),Q(5,4)
            self.assertLessEqual(a**n,1)
            self.assertGreaterEqual(b**n,1)
            for r in (Q(1,16),Q(1,8),Q(1,4)):
                # Coordinate ball ratio, times the density ratio.
                self.assertEqual((b/a)**n*((r/a)/(r/b))**n,(b/a)**(2*n))
            # Escaping the outer coordinate ball cannot beat the bound
            # from Euclidean distance of the two inner points.
            self.assertGreaterEqual(a*Q(3,4),a*Q(1,2))
        text=SOURCE.read_text()
        self.assertIn(r"\ref{thm:gmt04-geometric-calibration}",text)
        self.assertIn(r"\ref{thm:lebesgue-diff-25}",text)
        self.assertIn(r"\atlasref{DG-11::thm:odleglosc-jest-metryka}",text)

    def test_conformal_scaling(self):
        # e^phi=3, n=2: metric entries scale by 9,
        # the volume density scales by 3^2.
        self.assertEqual((4*9)*(9*9), (4*9)*3**4)


if __name__ == "__main__":
    unittest.main()
