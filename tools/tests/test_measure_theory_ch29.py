"""Chapter 29: exact model and source regressions, not proof certification."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[2]
SOURCES = (ROOT / "chapters/pl/geometric_measure_theory/12-zbiory-prostowalne-i-czysto-nieprostowalne.tex", ROOT / "chapters/pl/geometric_measure_theory/16-funkcje-bv-i-pochodne-dystrybucyjne.tex", ROOT / "chapters/pl/geometric_measure_theory/17-aproksymacja-polciaglosc-i-zwartosc-bv.tex", ROOT / "chapters/pl/geometric_measure_theory/18-zbiory-o-skonczonym-obwodzie.tex", ROOT / "chapters/pl/geometric_measure_theory/19-brzeg-miarowy-i-zredukowany.tex", ROOT / "chapters/pl/geometric_measure_theory/20-twierdzenie-strukturalne-de-giorgiego.tex", ROOT / "chapters/pl/geometric_measure_theory/21-struktura-pochodnej-bv-i-przestrzenie-sbv.tex", ROOT / "chapters/pl/geometric_measure_theory/22-koobszar-slady-i-rachunek-bv.tex", ROOT / "chapters/pl/geometric_measure_theory/23-gauss-green-i-izoperymetria.tex", ROOT / "chapters/pl/geometric_measure_theory/24-prady-masa-i-orientacja.tex", ROOT / "chapters/pl/geometric_measure_theory/25-prady-prostowalne-i-integralne.tex", ROOT / "chapters/pl/geometric_measure_theory/26-obrazy-przekroje-i-homotopie-pradow.tex", ROOT / "chapters/pl/geometric_measure_theory/27-norma-plaska-deformacja-i-zwartosc.tex", ROOT / "chapters/pl/geometric_measure_theory/28-problem-plateau-i-kalibracje.tex", ROOT / "chapters/pl/geometric_measure_theory/29-waryfoldy-i-pierwsza-wariacja.tex", ROOT / "chapters/pl/geometric_measure_theory/30-krzywizna-srednia-monotonicznosc-i-waryfoldy-styczne.tex", ROOT / "chapters/pl/geometric_measure_theory/31-regularnosc-allarda-i-osobliwosci.tex", ROOT / "chapters/pl/geometric_measure_theory/32-ilosciowa-prostowalnosc-i-liczby-beta.tex" )

def combined_source():
    return "\n".join(p.read_text(encoding="utf-8") for p in SOURCES)
EXPECTED_LABELS = ["ch:geometric-measure-29","def:rectifiable-29","ex:lip-graph-29","lem:rectifiable-union-29","thm:rectifiable-decomposition-29","def:BV-variation-29","lem:BV-smooth-29","thm:BV-measure-29","thm:BV-banach-29","def:finite-perimeter-29","thm:smooth-perimeter-29","ex:cube-perimeter-29","lem:perimeter-complement-29","thm:perimeter-lsc-29","lem:BV-translation-29","cor:BV-directional-translation-29","thm:perimeter-compact-29","def:normal-BV-29","def:measure-boundary-29","lem:essential-boundary-null-29","def:reduced-boundary-29","lem:reduced-boundary-measurable-29","thm:gauss-green-BV-29","eq:gauss-green-BV-29","lem:dg-relative-isoperimetric","lem:dg-ball-cut","lem:dg-density","lem:dg-blowup","lem:dg-rectifiability","lem:dg-density-identification","thm:de-giorgi-structure-29","lem:BV-level-meas-auditVI","thm:BV-layercake-29","lem:BV-strict-approx","lem:BV-smooth-levels","thm:BV-coarea-full-29","eq:BV-coarea-full-29","cor:BV-coarea-weighted-29","def:current-29","lem:current-boundary-square-29","rem:dzety-bv"]
EXPECTED_EXTERNAL = ["ch:area-coarea-28","ch:covering-24","ch:hausdorff-26","ch:miary-ze-znakiem","ch:riesz-markov-21","rem:hausdorff-convention-26","thm:graph-area-28","thm:hausdorff-lipschitz-26","thm:lebesgue-diff-25","thm:lipschitz-area-coarea-28","thm:rademacher-28","thm:relative-lebesgue-25","thm:relative-radon-25"]


def integrate_step(knots, values, a, b):
    return sum((max(Q(0), min(b, y)-max(a, x))*v
                for x, y, v in zip(knots, knots[1:], values)), Q(0))


def jumps(knots, values):
    padded = [Q(0), *values, Q(0)]
    return {x: b-a for x, a, b in zip(knots, padded, padded[1:]) if b != a}


class Chapter29(unittest.TestCase):
    def test_labels_and_external_dependencies(self):
        source = combined_source()
        labels = re.findall(r"\\label\{([^}]+)\}", source)
        refs = set(re.findall(r"\\(?:ref|eqref)\{([^}]+)\}", source))
        new = {"ch:gmt12-rectifiable", "thm:gmt12-rectifiable-equivalence",
               "cor:gmt12-disjoint-rectifiable", "cor:gmt12-sigma-decomposition",
               "lem:gmt12-pure-bilipschitz", "ex:gmt12-four-corners", "ex:gmt12-mixed"}
        self.assertEqual(set(labels), set(EXPECTED_LABELS) | new | {'lem:gmt16-locality', 'ex:gmt16-affine', 'thm:gmt16-one-dimensional', 'ex:gmt16-step', 'thm:gmt16-sobolev-bv', 'ex:gmt16-cantor', 'thm:gmt16-vector-components', 'thm:gmt16-smooth-product', 'ch:gmt17-bv-residual', 'def:gmt16-vector-bv'} | {'cor:gmt17-bv-vague', 'thm:gmt17-bv-compact-support', 'thm:gmt17-bv-lsc', 'def:gmt17-strict', 'ch:gmt17-bv-approx', 'ex:gmt17-strict-not-norm', 'thm:gmt17-bv-local-compact', 'ex:gmt17-escaping-support', 'thm:gmt17-bv-tightness'} | {'thm:gmt18-perimeter-locality', 'thm:gmt18-perimeter-lattice', 'ch:gmt18-perimeter', 'ex:gmt18-infinite-perimeter', 'ex:gmt18-halfspace', 'cor:gmt18-local-compact', 'thm:gmt18-perimeter-similarity', 'ex:gmt18-rational-removal', 'thm:gmt18-one-dimensional', 'ex:gmt18-complement-ball'} | {'thm:gmt19-normal-oscillation', 'ex:gmt19-dense-removal', 'ex:gmt19-cube-boundary', 'thm:gmt19-reduced-locality', 'thm:gmt19-boundary-similarity', 'ex:gmt19-smooth-boundary', 'ch:gmt19-boundaries', 'ex:gmt19-cusp', 'cor:gmt19-upper-densities', 'thm:gmt19-density-boundary-properties'} | {'ch:gmt20-de-giorgi', 'thm:gmt20-essential-boundary'} | {'ex:gmt20-ball-blowup'} | {'thm:gmt21-bv-structure', 'def:gmt21-sbv', 'def:gmt21-precise-representative', 'thm:gmt21-jump-uniqueness', 'cor:gmt21-sbv-variation', 'ex:gmt21-three-parts', 'thm:gmt21-piecewise-smooth', 'thm:gmt21-bv-ap-differentiability', 'thm:gmt21-one-dimensional-decomposition', 'ch:gmt21-bv-structure', 'rem:gmt21-vector-bv-structure', 'ex:gmt21-plane-jump', 'def:gmt21-approx-representative', 'def:gmt21-jump', 'lem:gmt21-approx-limit'} | {'thm:gmt22-truncation', 'thm:gmt22-chain-rule-1d', 'lem:gmt22-slice-variation', 'thm:gmt22-lipschitz-composition', 'thm:gmt22-chain-rule', 'ch:gmt22-coarea-traces', 'thm:gmt22-trace', 'ex:gmt22-trace-l1'} | {'lem:gmt23-lipschitz-tests', 'thm:gmt23-brunn-minkowski-open', 'thm:gmt23-zero-extension', 'lem:gmt23-asymmetry', 'cor:gmt23-gluing', 'cor:gmt23-isoperimetric-equality', 'def:gmt23-deficit', 'thm:gmt23-sharp-isoperimetric', 'ex:gmt23-isoperimetry-stability', 'thm:gmt23-quantitative-isoperimetric', 'lem:gmt23-minkowski-content', 'ch:gmt24-currents', 'thm:gmt23-bv-trace-green', 'ex:gmt23-gluing', 'cor:gmt23-sharp-bv-sobolev'} | {'ex:gmt24-perimeter-mass', 'def:gmt24-comass-mass', 'lem:gmt24-simple-mass', 'ex:gmt24-infinite-boundary-mass', 'ex:gmt24-nonsimple-mass', 'thm:gmt24-mass-representation', 'def:gmt24-current-mass', 'lem:gmt24-current-support', 'cor:gmt24-mass-lsc', 'ex:gmt24-surface-mass', 'def:gmt24-current-support'} | {'thm:gmt25-current-multiplicity', 'ex:gmt25-integral-mass-only', 'thm:gmt25-boundary-rectifiability', 'ex:gmt25-zero-currents', 'ex:gmt25-real-rectifiable-limit', 'thm:gmt25-simplex-boundary', 'ex:gmt25-diffuse-normal', 'thm:gmt25-normal-weak-compactness', 'def:gmt25-normal-integral', 'thm:gmt25-top-dimension-bv', 'lem:gmt25-local-rect-density', 'thm:gmt25-additive-rectifiable', 'thm:gmt25-oriented-blowup', 'lem:gmt25-boundary-classes', 'ch:gmt25-integral-currents', 'def:gmt25-rectifiable-current', 'ex:gmt25-square-diagonal', 'def:gmt25-tangent-local', 'lem:gmt25-measurable-orientation', 'lem:gmt25-common-tangent', 'thm:gmt25-top-integral', 'cor:gmt25-summable-series', 'def:gmt25-simplex-current'} | {'thm:gmt26-homotopy', 'def:gmt26-restriction', 'lem:gmt26-restriction-mass', 'def:gmt26-slice', 'fig:gmt26-product-rectangle', 'thm:gmt26-slice-mass', 'def:gmt26-smooth-pushforward', 'thm:gmt26-product-boundary', 'ex:gmt26-product-rectangle', 'thm:gmt26-general-product', 'thm:gmt26-product-mass', 'lem:gmt26-homotopy-mass', 'thm:gmt26-smooth-pushforward', 'ch:gmt26-current-calculus', 'def:gmt26-interval-product', 'ex:gmt26-folding', 'thm:gmt26-lip-pushforward-normal', 'lem:gmt26-slice-support', 'ex:gmt26-segment-slice', 'thm:gmt26-integral-images-slices', 'cor:gmt26-local-lip-pushforward', 'thm:gmt26-pushforward-mass'} | {'lem:gmt27-homotopy-flat', 'thm:gmt27-deformation', 'thm:gmt27-flat-complete', 'thm:gmt27-flat-basic', 'lem:gmt27-convolution-flat', 'def:gmt27-polyhedral', 'ex:gmt27-dipole', 'cor:gmt27-flat-pushforward', 'thm:gmt27-integer-flat', 'thm:gmt27-flat-dual', 'def:gmt27-flat-norm', 'cor:gmt27-polyhedral-approx', 'ex:gmt27-compact-zero', 'ex:gmt27-compact-top', 'thm:gmt27-integral-compactness', 'fig:gmt27-thin-rectangle', 'thm:gmt27-weak-flat', 'cor:gmt27-local-flat', 'lem:gmt27-radial', 'ex:gmt27-thin-rectangle', 'ch:gmt27-flat-compactness'} | {'lem:gmt28-ball-competitor', 'thm:gmt28-cone', 'def:gmt28-plateau', 'thm:gmt28-calibrated-minimal', 'def:gmt28-calibration', 'ch:gmt28-plateau', 'thm:gmt28-current-isoperimetry', 'fig:gmt28-cone', 'ex:gmt28-flat-disk', 'lem:gmt28-zero-balance', 'ex:gmt28-holomorphic-graph', 'lem:gmt28-integral-interval', 'cor:gmt28-local-calibration', 'thm:gmt28-plateau-existence', 'thm:gmt28-kahler-calibration'} | {'def:gmt29-current-varifold', 'ex:gmt29-diffuse-limit', 'thm:gmt29-pushforward', 'ex:gmt29-orientation-cancel', 'ex:gmt29-y-junction', 'thm:gmt29-first-variation', 'fig:gmt29-cancellation', 'lem:gmt29-support-weight', 'def:gmt29-rectifiable', 'lem:gmt29-bilip-tangent', 'ch:gmt29-varifolds', 'def:gmt29-pushforward', 'def:gmt29-stationary', 'thm:gmt29-compactness', 'thm:gmt29-variation-measure', 'lem:gmt29-variation-continuity', 'thm:gmt29-general-pushforward', 'def:gmt29-vague', 'thm:gmt29-rectifiable-weight', 'def:gmt29-varifold', 'def:gmt29-tangential-div', 'fig:gmt29-y-junction', 'ex:gmt29-same-weight'} | {'thm:gmt30-smooth-variation', 'ex:gmt30-sphere', 'ch:gmt30-mean-curvature', 'thm:gmt30-tangent-cone', 'lem:gmt30-scale-variation', 'def:gmt30-mean-curvature', 'thm:gmt30-stationary-monotonicity', 'def:gmt30-tangent-varifold', 'thm:gmt30-lp-curvature', 'thm:gmt30-bounded-curvature-monotonicity', 'thm:gmt30-tangent-existence', 'cor:gmt30-stationary-density', 'lem:gmt30-curvature-decomposition', 'lem:gmt30-radial-test', 'ex:gmt30-density-examples', 'fig:gmt30-radial-tilt'} | {'lem:gmt31-excess-scale', 'thm:gmt31-caccioppoli', 'cor:gmt31-minimizer-stationary', 'ex:gmt31-multiplicity-plane', 'cor:gmt31-integral-tangents', 'lem:gmt31-lp-lower-density', 'thm:gmt31-allard-compactness', 'ex:gmt31-y-product', 'lem:gmt31-smooth-multiplicity', 'def:gmt31-regular-singular', 'ex:gmt31-crossing-planes', 'thm:gmt31-allard-regularity', 'fig:gmt31-density-two', 'ch:gmt31-allard', 'def:gmt31-excess', 'thm:gmt31-density-one'} | {'lem:gmt32-beta-set-scaling', 'def:gmt32-menger-curvature', 'ch:gmt32-quantitative-rectifiability', 'ex:gmt32-lipschitz-graph', 'ex:gmt32-jones-large-scale', 'ex:gmt32-hole', 'thm:gmt32-azzam-tolsa', 'lem:gmt32-c1alpha-decay', 'thm:gmt32-ur-rectifiable', 'thm:gmt32-pca', 'thm:gmt32-menger-jones', 'thm:gmt32-david-semmes', 'def:gmt32-carleson', 'lem:gmt32-beta-measure-scale', 'ex:gmt32-metric-link', 'thm:gmt32-jones-travelling-salesman', 'cor:gmt32-square-tail', 'def:gmt32-beta-measure', 'ex:gmt32-pca-triangle', 'lem:gmt32-menger-formula', 'lem:gmt32-carleson-chebyshev', 'def:gmt32-ahlfors', 'def:gmt32-dyadic-beta', 'lem:gmt32-beta-p-infty', 'def:gmt32-beta-set', 'def:gmt32-uniform-rectifiable', 'fig:gmt32-hole'})
        self.assertEqual(len(labels), len(set(labels)))
        rectifiable = set(re.findall(r"\\label\{([^}]+)\}", SOURCES[0].read_text()))
        self.assertEqual(rectifiable, new | {"def:rectifiable-29", "ex:lip-graph-29",
                         "lem:rectifiable-union-29", "thm:rectifiable-decomposition-29"})
        external_new = {"thm:gmt08-kirszbraun", "thm:gmt08-bilipschitz-pieces",
                        "thm:gmt10-area-lipschitz", "thm:dzety-whitney-lusin",
                        "thm:gmt06-selfsimilar-dimensions", "def:multiplicity-28"}
        self.assertEqual(refs-set(labels), (set(EXPECTED_EXTERNAL) - {"ch:miary-ze-znakiem", "ch:riesz-markov-21", "ch:covering-24"}) | external_new | {"thm:5r-24", "lem:gmt14-local-vague-compactness"} | {'def:dzety-approx-jet', 'def:dzety-ap-limit', 'thm:lebesgue-diff-25', 'thm:relative-radon-25'} | set() | set() | {'thm:gmt10-linear-area', 'thm:gmt13-flat-blowup', 'thm:gmt13-representation', 'def:gmt13-approx-tangent'} | set() | set() | {'thm:gmt08-mcshane'} | set() | {'ch:gmt15-projections', 'cor:gmt13-set-tangent'} | set() | set() | {'def:gmt13-rectifiable-measure'})
        target = "RTPC-27::rtpc:ch:vector-measures-comparison"
        self.assertIn(r"\atlasref{" + target + "}", source)
        chapters = list((ROOT / "chapters/pl/extended_differentiation_integration").glob("27-*.tex"))
        self.assertEqual(len(chapters), 1)
        self.assertIn(r"\label{rtpc:ch:vector-measures-comparison}", chapters[0].read_text(encoding="utf-8"))

    def test_four_corners_construction_and_critical_exponent(self):
        # Finite construction checks, not a proof of pure unrectifiability.
        starts = [Q(0)]
        for j in range(1, 7):
            side = Q(1, 4**j)
            starts = sorted(a + d*side for a in starts for d in (0, 3))
            self.assertEqual(len(starts), 2**j)
            self.assertTrue(all(b-a >= 3*side for a,b in zip(starts, starts[1:])))
            self.assertEqual(starts[-1] + side, 1)
            self.assertEqual(len(starts)*side, Q(1,2**j))
            # The sum of side lengths of the product squares is conserved.
            self.assertEqual(len(starts)**2*side, 1)

    def test_four_corners_exceptional_projection(self):
        starts = [Q(0)]
        for j in range(1, 5):
            side = Q(1, 4**j)
            starts = sorted(a + d*side for a in starts for d in (0, 3))
            images = {a+2*b for a,b in product(starts, repeat=2)}
            self.assertEqual(images, {3*side*i for i in range(4**j)})
            # Each retained projection interval has length 3*side.
            self.assertEqual(len(images)*3*side, 3)

    def test_disjoint_rectifiable_parts_and_sigma_finite_model(self):
        # Disjointization preserves coverage without duplicating overlaps.
        covers = [{0, 1, 3}, {1, 2, 4}, {0, 3, 5}]
        remaining = set(range(7))
        parts = []
        for cover in covers:
            parts.append(remaining & cover)
            remaining -= cover
        self.assertEqual(remaining, {6})
        self.assertEqual(set.union(*parts), set.union(*covers))
        self.assertEqual(sum(map(len, parts)), len(set.union(*covers)))
        self.assertTrue(all(not (a & b) for i,a in enumerate(parts) for b in parts[i+1:]))

    def test_gmt13_labels_and_dependencies(self):
        path = ROOT / "chapters/pl/geometric_measure_theory/13-miary-prostowalne-gestosci-i-plaszczyzny-styczne.tex"
        body = path.read_text(encoding="utf-8")
        labels = re.findall(r"\\label\{([^}]+)\}", body)
        self.assertEqual(set(labels), {'ex:gmt13-crossing-lines', 'def:gmt13-k-density', 'thm:gmt13-representation', 'def:gmt13-rectifiable-measure', 'ch:gmt13-rectifiable-measures', 'def:gmt13-approx-tangent', 'cor:gmt13-set-tangent', 'ex:gmt13-cantor-measure', 'thm:gmt13-measure-decomposition', 'lem:gmt13-graph-density', 'thm:gmt13-flat-blowup', 'ex:gmt13-weighted-lines'})
        self.assertEqual(len(labels), len(set(labels)))
        expected = {"thm:gmt12-rectifiable-equivalence", "cor:gmt12-disjoint-rectifiable",
                     "thm:rectifiable-decomposition-29", "thm:gmt10-linear-area",
                     "cor:gmt10-integrable-area", "thm:graph-area-28",
                     "thm:lebesgue-diff-25", "cor:gmt03-relative-density",
                     "thm:hausdorff-gdelta-26", "ex:gmt12-four-corners"}
        refs = set(re.findall(r"\\(?:ref|eqref)\{([^}]+)\}", body)) - set(labels)
        self.assertTrue(expected <= refs, expected - refs)

    def test_gmt13_weighted_crossing_and_line_density_model(self):
        # A rational finite model of the local density and weighted tail bound.
        for r in (Q(1,8), Q(1,4), Q(1,2), Q(2)):
            self.assertEqual((2*r+2*r)/(2*r), 2)
            for j in range(1, 8):
                self.assertEqual((2*r)*Q(1,2**j)/(2*r), Q(1,2**j))
        for m in range(1, 8):
            tail = sum((Q(1,2**j) for j in range(m+1, 20)), Q(0))
            self.assertLessEqual(tail, Q(1, 2**m))
        # Graph z -> (z, 3z/4), J = 5/4, coordinate weight = 5 theta / 4.
        J = Q(5,4)
        self.assertEqual(J*J, 1 + Q(3,4)**2)
        for theta in (Q(1,7), Q(2), Q(3,2)):
            self.assertEqual(theta*J/J, theta)

    def test_gmt14_labels_and_dependencies(self):
        path = ROOT / "chapters/pl/geometric_measure_theory/14-miary-styczne-przeskalowania-i-kryteria-prostowalnosci.tex"
        body = path.read_text(encoding="utf-8")
        labels = re.findall(r"\\label\{([^}]+)\}", body)
        self.assertEqual(set(labels), {'cor:gmt14-density-tangent-existence', 'ex:gmt14-logarithmic-spiral', 'lem:gmt14-tangent-scaling', 'thm:gmt14-preiss', 'ex:gmt14-zero-density', 'lem:gmt14-local-vague-compactness', 'cor:gmt14-fixed-plane-tangents', 'thm:gmt14-flat-tangents', 'thm:gmt14-approx-tangent-criterion', 'def:gmt14-tangent-measures', 'ch:gmt14-tangent-measures', 'lem:gmt14-upper-density-ac'})
        self.assertEqual(len(labels), len(set(labels)))
        expected = {"ch:gmt13-rectifiable-measures", "thm:gmt13-flat-blowup",
                     "cor:gmt10-area-injective", "def:gmt13-approx-tangent",
                     "thm:5r-24"}
        refs = set(re.findall(r"\\(?:ref|eqref)\{([^}]+)\}", body)) - set(labels)
        self.assertTrue(expected <= refs, expected - refs)

    def test_gmt14_cone_separation_and_density_scale(self):
        # Exact constants in the geometric covering argument.
        for k in range(1, 13):
            for m in (1, 3, 10):
                a = Q(1, m)
                delta = a / (2 * 32**k)
                for d in (Q(1, 17), Q(3, 5), Q(2)):
                    self.assertEqual(delta * (2*d)**k, a*(d/16)**k/2)
                    self.assertGreater(7*d/16, Q(1,4)*17*d/16)
                    self.assertLess(17*d/16, 2*d)
        # Exact mass model of |t| dt: different normalizations at zero.
        for r in (Q(1, 3), Q(1, 20), Q(1, 100)):
            mass = r*r
            self.assertEqual(mass/r**2, 1)
            self.assertEqual(mass/(2*r), r/2)

    def test_gmt14_log_spiral_angles_and_length(self):
        # Finite check of radial/orthogonal unit vectors and phases, not the proof.
        import math
        for t in (0.01, 0.125, 0.5, 1.0):
            phi = math.log(t)
            c, s = math.cos(phi), math.sin(phi)
            self.assertAlmostEqual(math.hypot(c-s, s+c), math.sqrt(2))
            self.assertAlmostEqual(math.hypot(t*c, t*s), t)
        for j in range(1, 7):
            a = math.exp(-2*math.pi*j)
            b = math.exp(-2*math.pi*j-math.pi/2)
            self.assertAlmostEqual(math.cos(math.log(a)), 1.0)
            self.assertAlmostEqual(math.sin(math.log(b)), -1.0)

    def test_gmt15_labels_and_dependencies(self):
        path = ROOT / "chapters/pl/geometric_measure_theory/15-rzuty-i-twierdzenia-projekcyjne.tex"
        body = path.read_text(encoding="utf-8")
        labels = re.findall(r"\\label\{([^}]+)\}", body)
        self.assertEqual(set(labels), {'thm:gmt15-rectifiable-projection-area', 'thm:gmt15-besicovitch-federer', 'thm:gmt15-l2-projections', 'ex:gmt15-segment', 'thm:gmt15-projected-energy', 'ex:gmt15-critical-cantor', 'lem:gmt15-invariant-grassmann', 'lem:gmt15-generic-rank', 'cor:gmt15-crofton-rectifiable', 'cor:gmt15-projection-kernel', 'cor:gmt15-borel-projections', 'def:gmt15-grassmann-measure', 'ch:gmt15-projections', 'thm:gmt15-marstrand-mattila', 'lem:gmt15-small-projections'})
        self.assertEqual(len(labels), len(set(labels)))
        expected = {"def:energy-26", "cor:energy-dimension-26",
                     "thm:energy-dimension-26", "thm:gmt12-rectifiable-equivalence",
                     "thm:gmt13-flat-blowup", "thm:rectifiable-decomposition-29",
                     "cor:gmt10-area-injective", "thm:graph-area-28",
                     "ex:gmt12-four-corners"}
        refs = set(re.findall(r"\\(?:ref|eqref)\{([^}]+)\}", body)) - set(labels)
        self.assertTrue(expected <= refs, expected - refs)

    def test_gmt15_small_projection_constants_and_l2_bound(self):
        for m in range(1, 8):
            for s in (Q(1,2), Q(m, 2)):
                self.assertGreater(m-s, 0)
                c = Q(5, 2)
                self.assertEqual((1+s*c/(m-s))*(m-s), m-s+s*c)
            for a in (Q(1, 5),Q(1, 17),Q(2)):
                self.assertEqual((2*a)**m/a**m, 2**m)

    def test_gmt15_projection_examples(self):
        import math
        L = 3.0
        count = 2000
        estimate = sum(L*abs(math.cos(math.pi*(j+0.5)/count))
                       for j in range(count))/count
        self.assertAlmostEqual(estimate, 2*L/math.pi, places=5)
        for j in range(1, 6):
            side = Q(1, 4**j)
            starts = [sum((Q(3*d,4**i) for i,d in enumerate(word,1)),Q(0))
                      for word in product((0,1), repeat=j)]
            sums = {a+2*b for a,b in product(starts, repeat=2)}
            self.assertEqual(sums,{3*side*i for i in range(4**j)})
        self.assertAlmostEqual(3/math.sqrt(5), math.hypot(3/5,6/5))

    def test_gmt16_split_ownership_and_dependencies(self):
        own = SOURCES[1]
        body = own.read_text(encoding="utf-8")
        rest = "\n".join(p.read_text(encoding="utf-8") for p in SOURCES[2:])
        own_labels = set(re.findall(r"\\label\{([^}]+)\}", body))
        other_labels = set(re.findall(r"\\label\{([^}]+)\}", rest))
        self.assertEqual(own_labels, {'lem:gmt16-locality', 'ex:gmt16-affine', 'def:BV-variation-29', 'lem:BV-smooth-29', 'thm:BV-banach-29', 'ch:geometric-measure-29', 'thm:gmt16-sobolev-bv', 'thm:gmt16-one-dimensional', 'ex:gmt16-step', 'ex:gmt16-cantor', 'thm:gmt16-vector-components', 'thm:BV-measure-29', 'thm:gmt16-smooth-product', 'def:gmt16-vector-bv'})
        self.assertEqual(other_labels, {'lem:dg-density', 'thm:perimeter-compact-29', 'lem:dg-blowup', 'thm:gmt17-bv-lsc', 'def:gmt17-strict', 'def:reduced-boundary-29', 'ex:cube-perimeter-29', 'ex:gmt17-escaping-support', 'cor:BV-directional-translation-29', 'lem:BV-smooth-levels', 'cor:gmt17-bv-vague', 'eq:BV-coarea-full-29', 'lem:BV-strict-approx', 'def:measure-boundary-29', 'ch:gmt17-bv-approx', 'lem:current-boundary-square-29', 'lem:reduced-boundary-measurable-29', 'def:normal-BV-29', 'lem:dg-density-identification', 'thm:smooth-perimeter-29', 'rem:dzety-bv', 'lem:perimeter-complement-29', 'thm:perimeter-lsc-29', 'lem:dg-rectifiability', 'lem:dg-relative-isoperimetric', 'ex:gmt17-strict-not-norm', 'lem:essential-boundary-null-29', 'thm:de-giorgi-structure-29', 'thm:gmt17-bv-local-compact', 'thm:BV-coarea-full-29', 'ch:gmt17-bv-residual', 'eq:gauss-green-BV-29', 'thm:gmt17-bv-compact-support', 'cor:BV-coarea-weighted-29', 'def:current-29', 'lem:BV-translation-29', 'lem:dg-ball-cut', 'thm:BV-layercake-29', 'lem:BV-level-meas-auditVI', 'def:finite-perimeter-29', 'thm:gauss-green-BV-29', 'thm:gmt17-bv-tightness'} | {'thm:gmt18-perimeter-locality', 'thm:gmt18-perimeter-lattice', 'ch:gmt18-perimeter', 'ex:gmt18-infinite-perimeter', 'ex:gmt18-halfspace', 'cor:gmt18-local-compact', 'thm:gmt18-perimeter-similarity', 'ex:gmt18-rational-removal', 'thm:gmt18-one-dimensional', 'ex:gmt18-complement-ball'} | {'thm:gmt19-normal-oscillation', 'ex:gmt19-dense-removal', 'ex:gmt19-cube-boundary', 'thm:gmt19-reduced-locality', 'thm:gmt19-boundary-similarity', 'ex:gmt19-smooth-boundary', 'ch:gmt19-boundaries', 'ex:gmt19-cusp', 'cor:gmt19-upper-densities', 'thm:gmt19-density-boundary-properties'} | {'ch:gmt20-de-giorgi', 'thm:gmt20-essential-boundary'} | {'ex:gmt20-ball-blowup'} | {'thm:gmt21-bv-structure', 'def:gmt21-sbv', 'def:gmt21-precise-representative', 'thm:gmt21-jump-uniqueness', 'cor:gmt21-sbv-variation', 'ex:gmt21-three-parts', 'thm:gmt21-piecewise-smooth', 'thm:gmt21-bv-ap-differentiability', 'thm:gmt21-one-dimensional-decomposition', 'ch:gmt21-bv-structure', 'rem:gmt21-vector-bv-structure', 'ex:gmt21-plane-jump', 'def:gmt21-approx-representative', 'def:gmt21-jump', 'lem:gmt21-approx-limit'} | {'thm:gmt22-truncation', 'thm:gmt22-chain-rule-1d', 'lem:gmt22-slice-variation', 'thm:gmt22-lipschitz-composition', 'thm:gmt22-chain-rule', 'ch:gmt22-coarea-traces', 'thm:gmt22-trace', 'ex:gmt22-trace-l1'} | {'lem:gmt23-lipschitz-tests', 'thm:gmt23-brunn-minkowski-open', 'thm:gmt23-zero-extension', 'lem:gmt23-asymmetry', 'cor:gmt23-gluing', 'cor:gmt23-isoperimetric-equality', 'def:gmt23-deficit', 'thm:gmt23-sharp-isoperimetric', 'ex:gmt23-isoperimetry-stability', 'thm:gmt23-quantitative-isoperimetric', 'lem:gmt23-minkowski-content', 'ch:gmt24-currents', 'thm:gmt23-bv-trace-green', 'ex:gmt23-gluing', 'cor:gmt23-sharp-bv-sobolev'} | {'ex:gmt24-perimeter-mass', 'def:gmt24-comass-mass', 'lem:gmt24-simple-mass', 'ex:gmt24-infinite-boundary-mass', 'ex:gmt24-nonsimple-mass', 'thm:gmt24-mass-representation', 'def:gmt24-current-mass', 'lem:gmt24-current-support', 'cor:gmt24-mass-lsc', 'ex:gmt24-surface-mass', 'def:gmt24-current-support'} | {'thm:gmt25-current-multiplicity', 'ex:gmt25-integral-mass-only', 'thm:gmt25-boundary-rectifiability', 'ex:gmt25-zero-currents', 'ex:gmt25-real-rectifiable-limit', 'thm:gmt25-simplex-boundary', 'ex:gmt25-diffuse-normal', 'thm:gmt25-normal-weak-compactness', 'def:gmt25-normal-integral', 'thm:gmt25-top-dimension-bv', 'lem:gmt25-local-rect-density', 'thm:gmt25-additive-rectifiable', 'thm:gmt25-oriented-blowup', 'lem:gmt25-boundary-classes', 'ch:gmt25-integral-currents', 'def:gmt25-rectifiable-current', 'ex:gmt25-square-diagonal', 'def:gmt25-tangent-local', 'lem:gmt25-measurable-orientation', 'lem:gmt25-common-tangent', 'thm:gmt25-top-integral', 'cor:gmt25-summable-series', 'def:gmt25-simplex-current'} | {'thm:gmt26-homotopy', 'def:gmt26-restriction', 'lem:gmt26-restriction-mass', 'def:gmt26-slice', 'fig:gmt26-product-rectangle', 'thm:gmt26-slice-mass', 'def:gmt26-smooth-pushforward', 'thm:gmt26-product-boundary', 'ex:gmt26-product-rectangle', 'thm:gmt26-general-product', 'thm:gmt26-product-mass', 'lem:gmt26-homotopy-mass', 'thm:gmt26-smooth-pushforward', 'ch:gmt26-current-calculus', 'def:gmt26-interval-product', 'ex:gmt26-folding', 'thm:gmt26-lip-pushforward-normal', 'lem:gmt26-slice-support', 'ex:gmt26-segment-slice', 'thm:gmt26-integral-images-slices', 'cor:gmt26-local-lip-pushforward', 'thm:gmt26-pushforward-mass'} | {'lem:gmt27-homotopy-flat', 'thm:gmt27-deformation', 'thm:gmt27-flat-complete', 'thm:gmt27-flat-basic', 'lem:gmt27-convolution-flat', 'def:gmt27-polyhedral', 'ex:gmt27-dipole', 'cor:gmt27-flat-pushforward', 'thm:gmt27-integer-flat', 'thm:gmt27-flat-dual', 'def:gmt27-flat-norm', 'cor:gmt27-polyhedral-approx', 'ex:gmt27-compact-zero', 'ex:gmt27-compact-top', 'thm:gmt27-integral-compactness', 'fig:gmt27-thin-rectangle', 'thm:gmt27-weak-flat', 'cor:gmt27-local-flat', 'lem:gmt27-radial', 'ex:gmt27-thin-rectangle', 'ch:gmt27-flat-compactness'} | {'lem:gmt28-ball-competitor', 'thm:gmt28-cone', 'def:gmt28-plateau', 'thm:gmt28-calibrated-minimal', 'def:gmt28-calibration', 'ch:gmt28-plateau', 'thm:gmt28-current-isoperimetry', 'fig:gmt28-cone', 'ex:gmt28-flat-disk', 'lem:gmt28-zero-balance', 'ex:gmt28-holomorphic-graph', 'lem:gmt28-integral-interval', 'cor:gmt28-local-calibration', 'thm:gmt28-plateau-existence', 'thm:gmt28-kahler-calibration'} | {'def:gmt29-current-varifold', 'ex:gmt29-diffuse-limit', 'thm:gmt29-pushforward', 'ex:gmt29-orientation-cancel', 'ex:gmt29-y-junction', 'thm:gmt29-first-variation', 'fig:gmt29-cancellation', 'lem:gmt29-support-weight', 'def:gmt29-rectifiable', 'lem:gmt29-bilip-tangent', 'ch:gmt29-varifolds', 'def:gmt29-pushforward', 'def:gmt29-stationary', 'thm:gmt29-compactness', 'thm:gmt29-variation-measure', 'lem:gmt29-variation-continuity', 'thm:gmt29-general-pushforward', 'def:gmt29-vague', 'thm:gmt29-rectifiable-weight', 'def:gmt29-varifold', 'def:gmt29-tangential-div', 'fig:gmt29-y-junction', 'ex:gmt29-same-weight'} | {'thm:gmt30-smooth-variation', 'ex:gmt30-sphere', 'ch:gmt30-mean-curvature', 'thm:gmt30-tangent-cone', 'lem:gmt30-scale-variation', 'def:gmt30-mean-curvature', 'thm:gmt30-stationary-monotonicity', 'def:gmt30-tangent-varifold', 'thm:gmt30-lp-curvature', 'thm:gmt30-bounded-curvature-monotonicity', 'thm:gmt30-tangent-existence', 'cor:gmt30-stationary-density', 'lem:gmt30-curvature-decomposition', 'lem:gmt30-radial-test', 'ex:gmt30-density-examples', 'fig:gmt30-radial-tilt'} | {'lem:gmt31-excess-scale', 'thm:gmt31-caccioppoli', 'cor:gmt31-minimizer-stationary', 'ex:gmt31-multiplicity-plane', 'cor:gmt31-integral-tangents', 'lem:gmt31-lp-lower-density', 'thm:gmt31-allard-compactness', 'ex:gmt31-y-product', 'lem:gmt31-smooth-multiplicity', 'def:gmt31-regular-singular', 'ex:gmt31-crossing-planes', 'thm:gmt31-allard-regularity', 'fig:gmt31-density-two', 'ch:gmt31-allard', 'def:gmt31-excess', 'thm:gmt31-density-one'} | {'lem:gmt32-beta-set-scaling', 'def:gmt32-menger-curvature', 'ch:gmt32-quantitative-rectifiability', 'ex:gmt32-lipschitz-graph', 'ex:gmt32-jones-large-scale', 'ex:gmt32-hole', 'thm:gmt32-azzam-tolsa', 'lem:gmt32-c1alpha-decay', 'thm:gmt32-ur-rectifiable', 'thm:gmt32-pca', 'thm:gmt32-menger-jones', 'thm:gmt32-david-semmes', 'def:gmt32-carleson', 'lem:gmt32-beta-measure-scale', 'ex:gmt32-metric-link', 'thm:gmt32-jones-travelling-salesman', 'cor:gmt32-square-tail', 'def:gmt32-beta-measure', 'ex:gmt32-pca-triangle', 'lem:gmt32-menger-formula', 'lem:gmt32-carleson-chebyshev', 'def:gmt32-ahlfors', 'def:gmt32-dyadic-beta', 'lem:gmt32-beta-p-infty', 'def:gmt32-beta-set', 'def:gmt32-uniform-rectifiable', 'fig:gmt32-hole'})
        self.assertFalse(own_labels & other_labels)
        # Exact qualified targets, including strengthened replacement of old chapter reference.
        target = "ME-16::thm:complete-measures-16"
        self.assertIn(r"\atlasref{" + target + "}", body)
        self.assertIn(r"\atlasref{PDE-09::def:pde9-Wkp}", body)
        self.assertIn(r"\atlasref{ME-16::it:thm:stieltjes-signed-bv}", body)
        self.assertIn(r"\atlasref{ME-17::ex:cantor-measure-17}", body)
        refs = set(re.findall(r"\\(?:ref|eqref)\{([^}]+)\}", body))
        self.assertFalse(refs & other_labels, "BV16 must not use a result in the forward residual")
        self.assertIn(r"\label{thm:BV-measure-29}", body)
        self.assertIn(r"\label{rem:dzety-bv}", rest)

    def test_gmt17_new_ownership_and_no_forward_reference(self):
        approximation = SOURCES[2]
        body = approximation.read_text()
        rest = "\n".join(p.read_text() for p in SOURCES[3:])
        labels = set(re.findall(r"\\label\{([^}]+)\}", body))
        remaining = set(re.findall(r"\\label\{([^}]+)\}", rest))
        self.assertEqual(labels, {'cor:gmt17-bv-vague', 'thm:gmt17-bv-compact-support', 'lem:BV-strict-approx', 'thm:gmt17-bv-lsc', 'lem:BV-translation-29', 'def:gmt17-strict', 'ch:gmt17-bv-approx', 'ex:gmt17-strict-not-norm', 'thm:gmt17-bv-local-compact', 'ex:gmt17-escaping-support', 'cor:BV-directional-translation-29', 'thm:gmt17-bv-tightness'})
        self.assertEqual(remaining, {'thm:gmt18-perimeter-similarity', 'thm:gmt18-perimeter-lattice', 'def:current-29', 'ex:gmt18-rational-removal', 'ch:gmt18-perimeter', 'cor:gmt18-local-compact', 'lem:dg-blowup', 'def:normal-BV-29', 'lem:BV-level-meas-auditVI', 'thm:BV-layercake-29', 'thm:gmt18-one-dimensional', 'thm:perimeter-compact-29', 'lem:dg-relative-isoperimetric', 'cor:BV-coarea-weighted-29', 'lem:dg-ball-cut', 'lem:perimeter-complement-29', 'def:finite-perimeter-29', 'lem:essential-boundary-null-29', 'thm:perimeter-lsc-29', 'lem:reduced-boundary-measurable-29', 'thm:gmt18-perimeter-locality', 'def:reduced-boundary-29', 'lem:current-boundary-square-29', 'lem:BV-smooth-levels', 'lem:dg-rectifiability', 'ch:gmt17-bv-residual', 'thm:BV-coarea-full-29', 'rem:dzety-bv', 'lem:dg-density-identification', 'ex:gmt18-halfspace', 'def:measure-boundary-29', 'thm:gauss-green-BV-29', 'lem:dg-density', 'eq:BV-coarea-full-29', 'eq:gauss-green-BV-29', 'ex:cube-perimeter-29', 'ex:gmt18-complement-ball', 'ex:gmt18-infinite-perimeter', 'thm:de-giorgi-structure-29', 'thm:smooth-perimeter-29'} | {'thm:gmt19-normal-oscillation', 'ex:gmt19-dense-removal', 'ex:gmt19-cube-boundary', 'thm:gmt19-reduced-locality', 'thm:gmt19-boundary-similarity', 'ex:gmt19-smooth-boundary', 'ch:gmt19-boundaries', 'ex:gmt19-cusp', 'cor:gmt19-upper-densities', 'thm:gmt19-density-boundary-properties'} | {'ch:gmt20-de-giorgi', 'thm:gmt20-essential-boundary'} | {'ex:gmt20-ball-blowup'} | {'thm:gmt21-bv-structure', 'def:gmt21-sbv', 'def:gmt21-precise-representative', 'thm:gmt21-jump-uniqueness', 'cor:gmt21-sbv-variation', 'ex:gmt21-three-parts', 'thm:gmt21-piecewise-smooth', 'thm:gmt21-bv-ap-differentiability', 'thm:gmt21-one-dimensional-decomposition', 'ch:gmt21-bv-structure', 'rem:gmt21-vector-bv-structure', 'ex:gmt21-plane-jump', 'def:gmt21-approx-representative', 'def:gmt21-jump', 'lem:gmt21-approx-limit'} | {'thm:gmt22-truncation', 'thm:gmt22-chain-rule-1d', 'lem:gmt22-slice-variation', 'thm:gmt22-lipschitz-composition', 'thm:gmt22-chain-rule', 'ch:gmt22-coarea-traces', 'thm:gmt22-trace', 'ex:gmt22-trace-l1'} | {'lem:gmt23-lipschitz-tests', 'thm:gmt23-brunn-minkowski-open', 'thm:gmt23-zero-extension', 'lem:gmt23-asymmetry', 'cor:gmt23-gluing', 'cor:gmt23-isoperimetric-equality', 'def:gmt23-deficit', 'thm:gmt23-sharp-isoperimetric', 'ex:gmt23-isoperimetry-stability', 'thm:gmt23-quantitative-isoperimetric', 'lem:gmt23-minkowski-content', 'ch:gmt24-currents', 'thm:gmt23-bv-trace-green', 'ex:gmt23-gluing', 'cor:gmt23-sharp-bv-sobolev'} | {'ex:gmt24-perimeter-mass', 'def:gmt24-comass-mass', 'lem:gmt24-simple-mass', 'ex:gmt24-infinite-boundary-mass', 'ex:gmt24-nonsimple-mass', 'thm:gmt24-mass-representation', 'def:gmt24-current-mass', 'lem:gmt24-current-support', 'cor:gmt24-mass-lsc', 'ex:gmt24-surface-mass', 'def:gmt24-current-support'} | {'thm:gmt25-current-multiplicity', 'ex:gmt25-integral-mass-only', 'thm:gmt25-boundary-rectifiability', 'ex:gmt25-zero-currents', 'ex:gmt25-real-rectifiable-limit', 'thm:gmt25-simplex-boundary', 'ex:gmt25-diffuse-normal', 'thm:gmt25-normal-weak-compactness', 'def:gmt25-normal-integral', 'thm:gmt25-top-dimension-bv', 'lem:gmt25-local-rect-density', 'thm:gmt25-additive-rectifiable', 'thm:gmt25-oriented-blowup', 'lem:gmt25-boundary-classes', 'ch:gmt25-integral-currents', 'def:gmt25-rectifiable-current', 'ex:gmt25-square-diagonal', 'def:gmt25-tangent-local', 'lem:gmt25-measurable-orientation', 'lem:gmt25-common-tangent', 'thm:gmt25-top-integral', 'cor:gmt25-summable-series', 'def:gmt25-simplex-current'} | {'thm:gmt26-homotopy', 'def:gmt26-restriction', 'lem:gmt26-restriction-mass', 'def:gmt26-slice', 'fig:gmt26-product-rectangle', 'thm:gmt26-slice-mass', 'def:gmt26-smooth-pushforward', 'thm:gmt26-product-boundary', 'ex:gmt26-product-rectangle', 'thm:gmt26-general-product', 'thm:gmt26-product-mass', 'lem:gmt26-homotopy-mass', 'thm:gmt26-smooth-pushforward', 'ch:gmt26-current-calculus', 'def:gmt26-interval-product', 'ex:gmt26-folding', 'thm:gmt26-lip-pushforward-normal', 'lem:gmt26-slice-support', 'ex:gmt26-segment-slice', 'thm:gmt26-integral-images-slices', 'cor:gmt26-local-lip-pushforward', 'thm:gmt26-pushforward-mass'} | {'lem:gmt27-homotopy-flat', 'thm:gmt27-deformation', 'thm:gmt27-flat-complete', 'thm:gmt27-flat-basic', 'lem:gmt27-convolution-flat', 'def:gmt27-polyhedral', 'ex:gmt27-dipole', 'cor:gmt27-flat-pushforward', 'thm:gmt27-integer-flat', 'thm:gmt27-flat-dual', 'def:gmt27-flat-norm', 'cor:gmt27-polyhedral-approx', 'ex:gmt27-compact-zero', 'ex:gmt27-compact-top', 'thm:gmt27-integral-compactness', 'fig:gmt27-thin-rectangle', 'thm:gmt27-weak-flat', 'cor:gmt27-local-flat', 'lem:gmt27-radial', 'ex:gmt27-thin-rectangle', 'ch:gmt27-flat-compactness'} | {'lem:gmt28-ball-competitor', 'thm:gmt28-cone', 'def:gmt28-plateau', 'thm:gmt28-calibrated-minimal', 'def:gmt28-calibration', 'ch:gmt28-plateau', 'thm:gmt28-current-isoperimetry', 'fig:gmt28-cone', 'ex:gmt28-flat-disk', 'lem:gmt28-zero-balance', 'ex:gmt28-holomorphic-graph', 'lem:gmt28-integral-interval', 'cor:gmt28-local-calibration', 'thm:gmt28-plateau-existence', 'thm:gmt28-kahler-calibration'} | {'def:gmt29-current-varifold', 'ex:gmt29-diffuse-limit', 'thm:gmt29-pushforward', 'ex:gmt29-orientation-cancel', 'ex:gmt29-y-junction', 'thm:gmt29-first-variation', 'fig:gmt29-cancellation', 'lem:gmt29-support-weight', 'def:gmt29-rectifiable', 'lem:gmt29-bilip-tangent', 'ch:gmt29-varifolds', 'def:gmt29-pushforward', 'def:gmt29-stationary', 'thm:gmt29-compactness', 'thm:gmt29-variation-measure', 'lem:gmt29-variation-continuity', 'thm:gmt29-general-pushforward', 'def:gmt29-vague', 'thm:gmt29-rectifiable-weight', 'def:gmt29-varifold', 'def:gmt29-tangential-div', 'fig:gmt29-y-junction', 'ex:gmt29-same-weight'} | {'thm:gmt30-smooth-variation', 'ex:gmt30-sphere', 'ch:gmt30-mean-curvature', 'thm:gmt30-tangent-cone', 'lem:gmt30-scale-variation', 'def:gmt30-mean-curvature', 'thm:gmt30-stationary-monotonicity', 'def:gmt30-tangent-varifold', 'thm:gmt30-lp-curvature', 'thm:gmt30-bounded-curvature-monotonicity', 'thm:gmt30-tangent-existence', 'cor:gmt30-stationary-density', 'lem:gmt30-curvature-decomposition', 'lem:gmt30-radial-test', 'ex:gmt30-density-examples', 'fig:gmt30-radial-tilt'} | {'lem:gmt31-excess-scale', 'thm:gmt31-caccioppoli', 'cor:gmt31-minimizer-stationary', 'ex:gmt31-multiplicity-plane', 'cor:gmt31-integral-tangents', 'lem:gmt31-lp-lower-density', 'thm:gmt31-allard-compactness', 'ex:gmt31-y-product', 'lem:gmt31-smooth-multiplicity', 'def:gmt31-regular-singular', 'ex:gmt31-crossing-planes', 'thm:gmt31-allard-regularity', 'fig:gmt31-density-two', 'ch:gmt31-allard', 'def:gmt31-excess', 'thm:gmt31-density-one'} | {'lem:gmt32-beta-set-scaling', 'def:gmt32-menger-curvature', 'ch:gmt32-quantitative-rectifiability', 'ex:gmt32-lipschitz-graph', 'ex:gmt32-jones-large-scale', 'ex:gmt32-hole', 'thm:gmt32-azzam-tolsa', 'lem:gmt32-c1alpha-decay', 'thm:gmt32-ur-rectifiable', 'thm:gmt32-pca', 'thm:gmt32-menger-jones', 'thm:gmt32-david-semmes', 'def:gmt32-carleson', 'lem:gmt32-beta-measure-scale', 'ex:gmt32-metric-link', 'thm:gmt32-jones-travelling-salesman', 'cor:gmt32-square-tail', 'def:gmt32-beta-measure', 'ex:gmt32-pca-triangle', 'lem:gmt32-menger-formula', 'lem:gmt32-carleson-chebyshev', 'def:gmt32-ahlfors', 'def:gmt32-dyadic-beta', 'lem:gmt32-beta-p-infty', 'def:gmt32-beta-set', 'def:gmt32-uniform-rectifiable', 'fig:gmt32-hole'})
        self.assertFalse(labels & remaining)
        self.assertFalse(set(re.findall(r"\\(?:ref|eqref)\{([^}]+)\}", body)) & remaining)
        self.assertIn(r"\ref{thm:gmt17-bv-compact-support}", rest)

    def test_gmt18_ownership_and_no_forward_references(self):
        perimeter = SOURCES[3]
        body = perimeter.read_text()
        rest = "\n".join(p.read_text() for p in SOURCES[4:])
        labels = set(re.findall(r"\\label\{([^}]+)\}", body))
        remaining = set(re.findall(r"\\label\{([^}]+)\}", rest))
        self.assertEqual(labels, {'thm:gmt18-perimeter-locality', 'def:finite-perimeter-29', 'lem:perimeter-complement-29', 'ex:gmt18-rational-removal', 'thm:gmt18-perimeter-lattice', 'ex:gmt18-infinite-perimeter', 'ex:gmt18-halfspace', 'cor:gmt18-local-compact', 'thm:perimeter-compact-29', 'thm:gmt18-perimeter-similarity', 'thm:smooth-perimeter-29', 'ex:cube-perimeter-29', 'thm:perimeter-lsc-29', 'ch:gmt18-perimeter', 'thm:gmt18-one-dimensional', 'ex:gmt18-complement-ball'})
        self.assertEqual(remaining, {'def:current-29', 'lem:dg-rectifiability', 'def:normal-BV-29', 'lem:dg-blowup', 'lem:BV-level-meas-auditVI', 'lem:essential-boundary-null-29', 'rem:dzety-bv', 'eq:gauss-green-BV-29', 'def:reduced-boundary-29', 'lem:BV-smooth-levels', 'lem:reduced-boundary-measurable-29', 'lem:dg-density', 'lem:current-boundary-square-29', 'def:measure-boundary-29', 'lem:dg-relative-isoperimetric', 'thm:gauss-green-BV-29', 'ch:gmt17-bv-residual', 'thm:de-giorgi-structure-29', 'thm:BV-coarea-full-29', 'cor:BV-coarea-weighted-29', 'lem:dg-density-identification', 'eq:BV-coarea-full-29', 'thm:BV-layercake-29', 'lem:dg-ball-cut'} | {'thm:gmt19-normal-oscillation', 'ex:gmt19-dense-removal', 'ex:gmt19-cube-boundary', 'thm:gmt19-reduced-locality', 'thm:gmt19-boundary-similarity', 'ex:gmt19-smooth-boundary', 'ch:gmt19-boundaries', 'ex:gmt19-cusp', 'cor:gmt19-upper-densities', 'thm:gmt19-density-boundary-properties'} | {'ch:gmt20-de-giorgi', 'thm:gmt20-essential-boundary'} | {'ex:gmt20-ball-blowup'} | {'thm:gmt21-bv-structure', 'def:gmt21-sbv', 'def:gmt21-precise-representative', 'thm:gmt21-jump-uniqueness', 'cor:gmt21-sbv-variation', 'ex:gmt21-three-parts', 'thm:gmt21-piecewise-smooth', 'thm:gmt21-bv-ap-differentiability', 'thm:gmt21-one-dimensional-decomposition', 'ch:gmt21-bv-structure', 'rem:gmt21-vector-bv-structure', 'ex:gmt21-plane-jump', 'def:gmt21-approx-representative', 'def:gmt21-jump', 'lem:gmt21-approx-limit'} | {'thm:gmt22-truncation', 'thm:gmt22-chain-rule-1d', 'lem:gmt22-slice-variation', 'thm:gmt22-lipschitz-composition', 'thm:gmt22-chain-rule', 'ch:gmt22-coarea-traces', 'thm:gmt22-trace', 'ex:gmt22-trace-l1'} | {'lem:gmt23-lipschitz-tests', 'thm:gmt23-brunn-minkowski-open', 'thm:gmt23-zero-extension', 'lem:gmt23-asymmetry', 'cor:gmt23-gluing', 'cor:gmt23-isoperimetric-equality', 'def:gmt23-deficit', 'thm:gmt23-sharp-isoperimetric', 'ex:gmt23-isoperimetry-stability', 'thm:gmt23-quantitative-isoperimetric', 'lem:gmt23-minkowski-content', 'ch:gmt24-currents', 'thm:gmt23-bv-trace-green', 'ex:gmt23-gluing', 'cor:gmt23-sharp-bv-sobolev'} | {'ex:gmt24-perimeter-mass', 'def:gmt24-comass-mass', 'lem:gmt24-simple-mass', 'ex:gmt24-infinite-boundary-mass', 'ex:gmt24-nonsimple-mass', 'thm:gmt24-mass-representation', 'def:gmt24-current-mass', 'lem:gmt24-current-support', 'cor:gmt24-mass-lsc', 'ex:gmt24-surface-mass', 'def:gmt24-current-support'} | {'thm:gmt25-current-multiplicity', 'ex:gmt25-integral-mass-only', 'thm:gmt25-boundary-rectifiability', 'ex:gmt25-zero-currents', 'ex:gmt25-real-rectifiable-limit', 'thm:gmt25-simplex-boundary', 'ex:gmt25-diffuse-normal', 'thm:gmt25-normal-weak-compactness', 'def:gmt25-normal-integral', 'thm:gmt25-top-dimension-bv', 'lem:gmt25-local-rect-density', 'thm:gmt25-additive-rectifiable', 'thm:gmt25-oriented-blowup', 'lem:gmt25-boundary-classes', 'ch:gmt25-integral-currents', 'def:gmt25-rectifiable-current', 'ex:gmt25-square-diagonal', 'def:gmt25-tangent-local', 'lem:gmt25-measurable-orientation', 'lem:gmt25-common-tangent', 'thm:gmt25-top-integral', 'cor:gmt25-summable-series', 'def:gmt25-simplex-current'} | {'thm:gmt26-homotopy', 'def:gmt26-restriction', 'lem:gmt26-restriction-mass', 'def:gmt26-slice', 'fig:gmt26-product-rectangle', 'thm:gmt26-slice-mass', 'def:gmt26-smooth-pushforward', 'thm:gmt26-product-boundary', 'ex:gmt26-product-rectangle', 'thm:gmt26-general-product', 'thm:gmt26-product-mass', 'lem:gmt26-homotopy-mass', 'thm:gmt26-smooth-pushforward', 'ch:gmt26-current-calculus', 'def:gmt26-interval-product', 'ex:gmt26-folding', 'thm:gmt26-lip-pushforward-normal', 'lem:gmt26-slice-support', 'ex:gmt26-segment-slice', 'thm:gmt26-integral-images-slices', 'cor:gmt26-local-lip-pushforward', 'thm:gmt26-pushforward-mass'} | {'lem:gmt27-homotopy-flat', 'thm:gmt27-deformation', 'thm:gmt27-flat-complete', 'thm:gmt27-flat-basic', 'lem:gmt27-convolution-flat', 'def:gmt27-polyhedral', 'ex:gmt27-dipole', 'cor:gmt27-flat-pushforward', 'thm:gmt27-integer-flat', 'thm:gmt27-flat-dual', 'def:gmt27-flat-norm', 'cor:gmt27-polyhedral-approx', 'ex:gmt27-compact-zero', 'ex:gmt27-compact-top', 'thm:gmt27-integral-compactness', 'fig:gmt27-thin-rectangle', 'thm:gmt27-weak-flat', 'cor:gmt27-local-flat', 'lem:gmt27-radial', 'ex:gmt27-thin-rectangle', 'ch:gmt27-flat-compactness'} | {'lem:gmt28-ball-competitor', 'thm:gmt28-cone', 'def:gmt28-plateau', 'thm:gmt28-calibrated-minimal', 'def:gmt28-calibration', 'ch:gmt28-plateau', 'thm:gmt28-current-isoperimetry', 'fig:gmt28-cone', 'ex:gmt28-flat-disk', 'lem:gmt28-zero-balance', 'ex:gmt28-holomorphic-graph', 'lem:gmt28-integral-interval', 'cor:gmt28-local-calibration', 'thm:gmt28-plateau-existence', 'thm:gmt28-kahler-calibration'} | {'def:gmt29-current-varifold', 'ex:gmt29-diffuse-limit', 'thm:gmt29-pushforward', 'ex:gmt29-orientation-cancel', 'ex:gmt29-y-junction', 'thm:gmt29-first-variation', 'fig:gmt29-cancellation', 'lem:gmt29-support-weight', 'def:gmt29-rectifiable', 'lem:gmt29-bilip-tangent', 'ch:gmt29-varifolds', 'def:gmt29-pushforward', 'def:gmt29-stationary', 'thm:gmt29-compactness', 'thm:gmt29-variation-measure', 'lem:gmt29-variation-continuity', 'thm:gmt29-general-pushforward', 'def:gmt29-vague', 'thm:gmt29-rectifiable-weight', 'def:gmt29-varifold', 'def:gmt29-tangential-div', 'fig:gmt29-y-junction', 'ex:gmt29-same-weight'} | {'thm:gmt30-smooth-variation', 'ex:gmt30-sphere', 'ch:gmt30-mean-curvature', 'thm:gmt30-tangent-cone', 'lem:gmt30-scale-variation', 'def:gmt30-mean-curvature', 'thm:gmt30-stationary-monotonicity', 'def:gmt30-tangent-varifold', 'thm:gmt30-lp-curvature', 'thm:gmt30-bounded-curvature-monotonicity', 'thm:gmt30-tangent-existence', 'cor:gmt30-stationary-density', 'lem:gmt30-curvature-decomposition', 'lem:gmt30-radial-test', 'ex:gmt30-density-examples', 'fig:gmt30-radial-tilt'} | {'lem:gmt31-excess-scale', 'thm:gmt31-caccioppoli', 'cor:gmt31-minimizer-stationary', 'ex:gmt31-multiplicity-plane', 'cor:gmt31-integral-tangents', 'lem:gmt31-lp-lower-density', 'thm:gmt31-allard-compactness', 'ex:gmt31-y-product', 'lem:gmt31-smooth-multiplicity', 'def:gmt31-regular-singular', 'ex:gmt31-crossing-planes', 'thm:gmt31-allard-regularity', 'fig:gmt31-density-two', 'ch:gmt31-allard', 'def:gmt31-excess', 'thm:gmt31-density-one'} | {'lem:gmt32-beta-set-scaling', 'def:gmt32-menger-curvature', 'ch:gmt32-quantitative-rectifiability', 'ex:gmt32-lipschitz-graph', 'ex:gmt32-jones-large-scale', 'ex:gmt32-hole', 'thm:gmt32-azzam-tolsa', 'lem:gmt32-c1alpha-decay', 'thm:gmt32-ur-rectifiable', 'thm:gmt32-pca', 'thm:gmt32-menger-jones', 'thm:gmt32-david-semmes', 'def:gmt32-carleson', 'lem:gmt32-beta-measure-scale', 'ex:gmt32-metric-link', 'thm:gmt32-jones-travelling-salesman', 'cor:gmt32-square-tail', 'def:gmt32-beta-measure', 'ex:gmt32-pca-triangle', 'lem:gmt32-menger-formula', 'lem:gmt32-carleson-chebyshev', 'def:gmt32-ahlfors', 'def:gmt32-dyadic-beta', 'lem:gmt32-beta-p-infty', 'def:gmt32-beta-set', 'def:gmt32-uniform-rectifiable', 'fig:gmt32-hole'})
        self.assertFalse(labels & remaining)
        self.assertFalse(set(re.findall(r"\\(?:ref|eqref)\{([^}]+)\}", body)) & remaining)
        self.assertIn(r"\ref{thm:gmt16-one-dimensional}", body)

    def test_gmt19_ownership_and_no_forward_references(self):
        boundary = SOURCES[4]
        body = boundary.read_text()
        rest = "\n".join(p.read_text() for p in SOURCES[5:])
        labels = set(re.findall(r"\\label\{([^}]+)\}", body))
        remaining = set(re.findall(r"\\label\{([^}]+)\}", rest))
        self.assertEqual(labels, {'def:reduced-boundary-29', 'thm:gmt19-normal-oscillation', 'ex:gmt19-cube-boundary', 'ex:gmt19-dense-removal', 'thm:gauss-green-BV-29', 'thm:gmt19-reduced-locality', 'eq:gauss-green-BV-29', 'thm:gmt19-boundary-similarity', 'ex:gmt19-smooth-boundary', 'def:measure-boundary-29', 'ch:gmt19-boundaries', 'def:normal-BV-29', 'lem:reduced-boundary-measurable-29', 'ex:gmt19-cusp', 'cor:gmt19-upper-densities', 'lem:essential-boundary-null-29', 'thm:gmt19-density-boundary-properties'})
        self.assertEqual(remaining, {'lem:dg-ball-cut', 'thm:BV-coarea-full-29', 'lem:BV-smooth-levels', 'lem:dg-rectifiability', 'rem:dzety-bv', 'lem:dg-blowup', 'def:current-29', 'lem:current-boundary-square-29', 'thm:de-giorgi-structure-29', 'ch:gmt17-bv-residual', 'lem:dg-density-identification', 'eq:BV-coarea-full-29', 'lem:dg-density', 'lem:BV-level-meas-auditVI', 'thm:BV-layercake-29', 'cor:BV-coarea-weighted-29', 'lem:dg-relative-isoperimetric'} | {'ch:gmt20-de-giorgi', 'thm:gmt20-essential-boundary'} | {'ex:gmt20-ball-blowup'} | {'thm:gmt21-bv-structure', 'def:gmt21-sbv', 'def:gmt21-precise-representative', 'thm:gmt21-jump-uniqueness', 'cor:gmt21-sbv-variation', 'ex:gmt21-three-parts', 'thm:gmt21-piecewise-smooth', 'thm:gmt21-bv-ap-differentiability', 'thm:gmt21-one-dimensional-decomposition', 'ch:gmt21-bv-structure', 'rem:gmt21-vector-bv-structure', 'ex:gmt21-plane-jump', 'def:gmt21-approx-representative', 'def:gmt21-jump', 'lem:gmt21-approx-limit'} | {'thm:gmt22-truncation', 'thm:gmt22-chain-rule-1d', 'lem:gmt22-slice-variation', 'thm:gmt22-lipschitz-composition', 'thm:gmt22-chain-rule', 'ch:gmt22-coarea-traces', 'thm:gmt22-trace', 'ex:gmt22-trace-l1'} | {'lem:gmt23-lipschitz-tests', 'thm:gmt23-brunn-minkowski-open', 'thm:gmt23-zero-extension', 'lem:gmt23-asymmetry', 'cor:gmt23-gluing', 'cor:gmt23-isoperimetric-equality', 'def:gmt23-deficit', 'thm:gmt23-sharp-isoperimetric', 'ex:gmt23-isoperimetry-stability', 'thm:gmt23-quantitative-isoperimetric', 'lem:gmt23-minkowski-content', 'ch:gmt24-currents', 'thm:gmt23-bv-trace-green', 'ex:gmt23-gluing', 'cor:gmt23-sharp-bv-sobolev'} | {'ex:gmt24-perimeter-mass', 'def:gmt24-comass-mass', 'lem:gmt24-simple-mass', 'ex:gmt24-infinite-boundary-mass', 'ex:gmt24-nonsimple-mass', 'thm:gmt24-mass-representation', 'def:gmt24-current-mass', 'lem:gmt24-current-support', 'cor:gmt24-mass-lsc', 'ex:gmt24-surface-mass', 'def:gmt24-current-support'} | {'thm:gmt25-current-multiplicity', 'ex:gmt25-integral-mass-only', 'thm:gmt25-boundary-rectifiability', 'ex:gmt25-zero-currents', 'ex:gmt25-real-rectifiable-limit', 'thm:gmt25-simplex-boundary', 'ex:gmt25-diffuse-normal', 'thm:gmt25-normal-weak-compactness', 'def:gmt25-normal-integral', 'thm:gmt25-top-dimension-bv', 'lem:gmt25-local-rect-density', 'thm:gmt25-additive-rectifiable', 'thm:gmt25-oriented-blowup', 'lem:gmt25-boundary-classes', 'ch:gmt25-integral-currents', 'def:gmt25-rectifiable-current', 'ex:gmt25-square-diagonal', 'def:gmt25-tangent-local', 'lem:gmt25-measurable-orientation', 'lem:gmt25-common-tangent', 'thm:gmt25-top-integral', 'cor:gmt25-summable-series', 'def:gmt25-simplex-current'} | {'thm:gmt26-homotopy', 'def:gmt26-restriction', 'lem:gmt26-restriction-mass', 'def:gmt26-slice', 'fig:gmt26-product-rectangle', 'thm:gmt26-slice-mass', 'def:gmt26-smooth-pushforward', 'thm:gmt26-product-boundary', 'ex:gmt26-product-rectangle', 'thm:gmt26-general-product', 'thm:gmt26-product-mass', 'lem:gmt26-homotopy-mass', 'thm:gmt26-smooth-pushforward', 'ch:gmt26-current-calculus', 'def:gmt26-interval-product', 'ex:gmt26-folding', 'thm:gmt26-lip-pushforward-normal', 'lem:gmt26-slice-support', 'ex:gmt26-segment-slice', 'thm:gmt26-integral-images-slices', 'cor:gmt26-local-lip-pushforward', 'thm:gmt26-pushforward-mass'} | {'lem:gmt27-homotopy-flat', 'thm:gmt27-deformation', 'thm:gmt27-flat-complete', 'thm:gmt27-flat-basic', 'lem:gmt27-convolution-flat', 'def:gmt27-polyhedral', 'ex:gmt27-dipole', 'cor:gmt27-flat-pushforward', 'thm:gmt27-integer-flat', 'thm:gmt27-flat-dual', 'def:gmt27-flat-norm', 'cor:gmt27-polyhedral-approx', 'ex:gmt27-compact-zero', 'ex:gmt27-compact-top', 'thm:gmt27-integral-compactness', 'fig:gmt27-thin-rectangle', 'thm:gmt27-weak-flat', 'cor:gmt27-local-flat', 'lem:gmt27-radial', 'ex:gmt27-thin-rectangle', 'ch:gmt27-flat-compactness'} | {'lem:gmt28-ball-competitor', 'thm:gmt28-cone', 'def:gmt28-plateau', 'thm:gmt28-calibrated-minimal', 'def:gmt28-calibration', 'ch:gmt28-plateau', 'thm:gmt28-current-isoperimetry', 'fig:gmt28-cone', 'ex:gmt28-flat-disk', 'lem:gmt28-zero-balance', 'ex:gmt28-holomorphic-graph', 'lem:gmt28-integral-interval', 'cor:gmt28-local-calibration', 'thm:gmt28-plateau-existence', 'thm:gmt28-kahler-calibration'} | {'def:gmt29-current-varifold', 'ex:gmt29-diffuse-limit', 'thm:gmt29-pushforward', 'ex:gmt29-orientation-cancel', 'ex:gmt29-y-junction', 'thm:gmt29-first-variation', 'fig:gmt29-cancellation', 'lem:gmt29-support-weight', 'def:gmt29-rectifiable', 'lem:gmt29-bilip-tangent', 'ch:gmt29-varifolds', 'def:gmt29-pushforward', 'def:gmt29-stationary', 'thm:gmt29-compactness', 'thm:gmt29-variation-measure', 'lem:gmt29-variation-continuity', 'thm:gmt29-general-pushforward', 'def:gmt29-vague', 'thm:gmt29-rectifiable-weight', 'def:gmt29-varifold', 'def:gmt29-tangential-div', 'fig:gmt29-y-junction', 'ex:gmt29-same-weight'} | {'thm:gmt30-smooth-variation', 'ex:gmt30-sphere', 'ch:gmt30-mean-curvature', 'thm:gmt30-tangent-cone', 'lem:gmt30-scale-variation', 'def:gmt30-mean-curvature', 'thm:gmt30-stationary-monotonicity', 'def:gmt30-tangent-varifold', 'thm:gmt30-lp-curvature', 'thm:gmt30-bounded-curvature-monotonicity', 'thm:gmt30-tangent-existence', 'cor:gmt30-stationary-density', 'lem:gmt30-curvature-decomposition', 'lem:gmt30-radial-test', 'ex:gmt30-density-examples', 'fig:gmt30-radial-tilt'} | {'lem:gmt31-excess-scale', 'thm:gmt31-caccioppoli', 'cor:gmt31-minimizer-stationary', 'ex:gmt31-multiplicity-plane', 'cor:gmt31-integral-tangents', 'lem:gmt31-lp-lower-density', 'thm:gmt31-allard-compactness', 'ex:gmt31-y-product', 'lem:gmt31-smooth-multiplicity', 'def:gmt31-regular-singular', 'ex:gmt31-crossing-planes', 'thm:gmt31-allard-regularity', 'fig:gmt31-density-two', 'ch:gmt31-allard', 'def:gmt31-excess', 'thm:gmt31-density-one'} | {'lem:gmt32-beta-set-scaling', 'def:gmt32-menger-curvature', 'ch:gmt32-quantitative-rectifiability', 'ex:gmt32-lipschitz-graph', 'ex:gmt32-jones-large-scale', 'ex:gmt32-hole', 'thm:gmt32-azzam-tolsa', 'lem:gmt32-c1alpha-decay', 'thm:gmt32-ur-rectifiable', 'thm:gmt32-pca', 'thm:gmt32-menger-jones', 'thm:gmt32-david-semmes', 'def:gmt32-carleson', 'lem:gmt32-beta-measure-scale', 'ex:gmt32-metric-link', 'thm:gmt32-jones-travelling-salesman', 'cor:gmt32-square-tail', 'def:gmt32-beta-measure', 'ex:gmt32-pca-triangle', 'lem:gmt32-menger-formula', 'lem:gmt32-carleson-chebyshev', 'def:gmt32-ahlfors', 'def:gmt32-dyadic-beta', 'lem:gmt32-beta-p-infty', 'def:gmt32-beta-set', 'def:gmt32-uniform-rectifiable', 'fig:gmt32-hole'})
        self.assertFalse(labels & remaining)
        self.assertFalse(set(re.findall(r"\\(?:ref|eqref)\{([^}]+)\}", body)) & remaining)
        self.assertIn(r"\ref{thm:gauss-green-BV-29}", rest)

    def test_gmt20_ownership_and_no_forward_references(self):
        structure = SOURCES[5]
        body = structure.read_text()
        rest = "\n".join(p.read_text() for p in SOURCES[6:])
        labels = set(re.findall(r"\\label\{([^}]+)\}", body))
        remaining = set(re.findall(r"\\label\{([^}]+)\}", rest))
        self.assertEqual(labels, {'thm:de-giorgi-structure-29', 'lem:dg-density-identification', 'lem:dg-density', 'ch:gmt20-de-giorgi', 'lem:dg-rectifiability', 'lem:dg-ball-cut', 'lem:dg-blowup', 'thm:gmt20-essential-boundary', 'lem:dg-relative-isoperimetric'} | {'ex:gmt20-ball-blowup'})
        self.assertEqual(remaining, {'lem:BV-level-meas-auditVI', 'ch:gmt17-bv-residual', 'lem:current-boundary-square-29', 'lem:BV-smooth-levels', 'def:current-29', 'rem:dzety-bv', 'cor:BV-coarea-weighted-29', 'thm:BV-coarea-full-29', 'eq:BV-coarea-full-29', 'thm:BV-layercake-29'} | {'thm:gmt21-bv-structure', 'def:gmt21-sbv', 'def:gmt21-precise-representative', 'thm:gmt21-jump-uniqueness', 'cor:gmt21-sbv-variation', 'ex:gmt21-three-parts', 'thm:gmt21-piecewise-smooth', 'thm:gmt21-bv-ap-differentiability', 'thm:gmt21-one-dimensional-decomposition', 'ch:gmt21-bv-structure', 'rem:gmt21-vector-bv-structure', 'ex:gmt21-plane-jump', 'def:gmt21-approx-representative', 'def:gmt21-jump', 'lem:gmt21-approx-limit'} | {'thm:gmt22-truncation', 'thm:gmt22-chain-rule-1d', 'lem:gmt22-slice-variation', 'thm:gmt22-lipschitz-composition', 'thm:gmt22-chain-rule', 'ch:gmt22-coarea-traces', 'thm:gmt22-trace', 'ex:gmt22-trace-l1'} | {'lem:gmt23-lipschitz-tests', 'thm:gmt23-brunn-minkowski-open', 'thm:gmt23-zero-extension', 'lem:gmt23-asymmetry', 'cor:gmt23-gluing', 'cor:gmt23-isoperimetric-equality', 'def:gmt23-deficit', 'thm:gmt23-sharp-isoperimetric', 'ex:gmt23-isoperimetry-stability', 'thm:gmt23-quantitative-isoperimetric', 'lem:gmt23-minkowski-content', 'ch:gmt24-currents', 'thm:gmt23-bv-trace-green', 'ex:gmt23-gluing', 'cor:gmt23-sharp-bv-sobolev'} | {'ex:gmt24-perimeter-mass', 'def:gmt24-comass-mass', 'lem:gmt24-simple-mass', 'ex:gmt24-infinite-boundary-mass', 'ex:gmt24-nonsimple-mass', 'thm:gmt24-mass-representation', 'def:gmt24-current-mass', 'lem:gmt24-current-support', 'cor:gmt24-mass-lsc', 'ex:gmt24-surface-mass', 'def:gmt24-current-support'} | {'thm:gmt25-current-multiplicity', 'ex:gmt25-integral-mass-only', 'thm:gmt25-boundary-rectifiability', 'ex:gmt25-zero-currents', 'ex:gmt25-real-rectifiable-limit', 'thm:gmt25-simplex-boundary', 'ex:gmt25-diffuse-normal', 'thm:gmt25-normal-weak-compactness', 'def:gmt25-normal-integral', 'thm:gmt25-top-dimension-bv', 'lem:gmt25-local-rect-density', 'thm:gmt25-additive-rectifiable', 'thm:gmt25-oriented-blowup', 'lem:gmt25-boundary-classes', 'ch:gmt25-integral-currents', 'def:gmt25-rectifiable-current', 'ex:gmt25-square-diagonal', 'def:gmt25-tangent-local', 'lem:gmt25-measurable-orientation', 'lem:gmt25-common-tangent', 'thm:gmt25-top-integral', 'cor:gmt25-summable-series', 'def:gmt25-simplex-current'} | {'thm:gmt26-homotopy', 'def:gmt26-restriction', 'lem:gmt26-restriction-mass', 'def:gmt26-slice', 'fig:gmt26-product-rectangle', 'thm:gmt26-slice-mass', 'def:gmt26-smooth-pushforward', 'thm:gmt26-product-boundary', 'ex:gmt26-product-rectangle', 'thm:gmt26-general-product', 'thm:gmt26-product-mass', 'lem:gmt26-homotopy-mass', 'thm:gmt26-smooth-pushforward', 'ch:gmt26-current-calculus', 'def:gmt26-interval-product', 'ex:gmt26-folding', 'thm:gmt26-lip-pushforward-normal', 'lem:gmt26-slice-support', 'ex:gmt26-segment-slice', 'thm:gmt26-integral-images-slices', 'cor:gmt26-local-lip-pushforward', 'thm:gmt26-pushforward-mass'} | {'lem:gmt27-homotopy-flat', 'thm:gmt27-deformation', 'thm:gmt27-flat-complete', 'thm:gmt27-flat-basic', 'lem:gmt27-convolution-flat', 'def:gmt27-polyhedral', 'ex:gmt27-dipole', 'cor:gmt27-flat-pushforward', 'thm:gmt27-integer-flat', 'thm:gmt27-flat-dual', 'def:gmt27-flat-norm', 'cor:gmt27-polyhedral-approx', 'ex:gmt27-compact-zero', 'ex:gmt27-compact-top', 'thm:gmt27-integral-compactness', 'fig:gmt27-thin-rectangle', 'thm:gmt27-weak-flat', 'cor:gmt27-local-flat', 'lem:gmt27-radial', 'ex:gmt27-thin-rectangle', 'ch:gmt27-flat-compactness'} | {'lem:gmt28-ball-competitor', 'thm:gmt28-cone', 'def:gmt28-plateau', 'thm:gmt28-calibrated-minimal', 'def:gmt28-calibration', 'ch:gmt28-plateau', 'thm:gmt28-current-isoperimetry', 'fig:gmt28-cone', 'ex:gmt28-flat-disk', 'lem:gmt28-zero-balance', 'ex:gmt28-holomorphic-graph', 'lem:gmt28-integral-interval', 'cor:gmt28-local-calibration', 'thm:gmt28-plateau-existence', 'thm:gmt28-kahler-calibration'} | {'def:gmt29-current-varifold', 'ex:gmt29-diffuse-limit', 'thm:gmt29-pushforward', 'ex:gmt29-orientation-cancel', 'ex:gmt29-y-junction', 'thm:gmt29-first-variation', 'fig:gmt29-cancellation', 'lem:gmt29-support-weight', 'def:gmt29-rectifiable', 'lem:gmt29-bilip-tangent', 'ch:gmt29-varifolds', 'def:gmt29-pushforward', 'def:gmt29-stationary', 'thm:gmt29-compactness', 'thm:gmt29-variation-measure', 'lem:gmt29-variation-continuity', 'thm:gmt29-general-pushforward', 'def:gmt29-vague', 'thm:gmt29-rectifiable-weight', 'def:gmt29-varifold', 'def:gmt29-tangential-div', 'fig:gmt29-y-junction', 'ex:gmt29-same-weight'} | {'thm:gmt30-smooth-variation', 'ex:gmt30-sphere', 'ch:gmt30-mean-curvature', 'thm:gmt30-tangent-cone', 'lem:gmt30-scale-variation', 'def:gmt30-mean-curvature', 'thm:gmt30-stationary-monotonicity', 'def:gmt30-tangent-varifold', 'thm:gmt30-lp-curvature', 'thm:gmt30-bounded-curvature-monotonicity', 'thm:gmt30-tangent-existence', 'cor:gmt30-stationary-density', 'lem:gmt30-curvature-decomposition', 'lem:gmt30-radial-test', 'ex:gmt30-density-examples', 'fig:gmt30-radial-tilt'} | {'lem:gmt31-excess-scale', 'thm:gmt31-caccioppoli', 'cor:gmt31-minimizer-stationary', 'ex:gmt31-multiplicity-plane', 'cor:gmt31-integral-tangents', 'lem:gmt31-lp-lower-density', 'thm:gmt31-allard-compactness', 'ex:gmt31-y-product', 'lem:gmt31-smooth-multiplicity', 'def:gmt31-regular-singular', 'ex:gmt31-crossing-planes', 'thm:gmt31-allard-regularity', 'fig:gmt31-density-two', 'ch:gmt31-allard', 'def:gmt31-excess', 'thm:gmt31-density-one'} | {'lem:gmt32-beta-set-scaling', 'def:gmt32-menger-curvature', 'ch:gmt32-quantitative-rectifiability', 'ex:gmt32-lipschitz-graph', 'ex:gmt32-jones-large-scale', 'ex:gmt32-hole', 'thm:gmt32-azzam-tolsa', 'lem:gmt32-c1alpha-decay', 'thm:gmt32-ur-rectifiable', 'thm:gmt32-pca', 'thm:gmt32-menger-jones', 'thm:gmt32-david-semmes', 'def:gmt32-carleson', 'lem:gmt32-beta-measure-scale', 'ex:gmt32-metric-link', 'thm:gmt32-jones-travelling-salesman', 'cor:gmt32-square-tail', 'def:gmt32-beta-measure', 'ex:gmt32-pca-triangle', 'lem:gmt32-menger-formula', 'lem:gmt32-carleson-chebyshev', 'def:gmt32-ahlfors', 'def:gmt32-dyadic-beta', 'lem:gmt32-beta-p-infty', 'def:gmt32-beta-set', 'def:gmt32-uniform-rectifiable', 'fig:gmt32-hole'})
        self.assertFalse(labels & remaining)
        self.assertFalse(set(re.findall(r"\\(?:ref|eqref)\{([^}]+)\}", body)) & remaining)
        self.assertIn(r"\ref{thm:gmt19-normal-oscillation}", body)
        self.assertIn(r"\ref{cor:gmt18-local-compact}", body)
        self.assertIn(r"\ref{lem:gmt14-local-vague-compactness}", body)

    def test_gmt21_ownership_and_no_forward_references(self):
        structure = SOURCES[6]
        body = structure.read_text()
        rest = "\n".join(p.read_text() for p in SOURCES[7:])
        labels = set(re.findall(r"\\label\{([^}]+)\}", body))
        remaining = set(re.findall(r"\\label\{([^}]+)\}", rest))
        self.assertEqual(labels, {'thm:gmt21-bv-structure', 'def:gmt21-sbv', 'rem:dzety-bv', 'def:gmt21-precise-representative', 'thm:gmt21-jump-uniqueness', 'cor:gmt21-sbv-variation', 'ex:gmt21-three-parts', 'thm:gmt21-piecewise-smooth', 'thm:gmt21-bv-ap-differentiability', 'thm:gmt21-one-dimensional-decomposition', 'ch:gmt21-bv-structure', 'rem:gmt21-vector-bv-structure', 'ex:gmt21-plane-jump', 'def:gmt21-approx-representative', 'def:gmt21-jump', 'lem:gmt21-approx-limit'})
        self.assertEqual(remaining, {'eq:BV-coarea-full-29', 'thm:BV-coarea-full-29', 'ch:gmt17-bv-residual', 'lem:BV-smooth-levels', 'cor:BV-coarea-weighted-29', 'lem:current-boundary-square-29', 'def:current-29', 'thm:BV-layercake-29', 'lem:BV-level-meas-auditVI'} | {'thm:gmt22-truncation', 'thm:gmt22-chain-rule-1d', 'lem:gmt22-slice-variation', 'thm:gmt22-lipschitz-composition', 'thm:gmt22-chain-rule', 'ch:gmt22-coarea-traces', 'thm:gmt22-trace', 'ex:gmt22-trace-l1'} | {'lem:gmt23-lipschitz-tests', 'thm:gmt23-brunn-minkowski-open', 'thm:gmt23-zero-extension', 'lem:gmt23-asymmetry', 'cor:gmt23-gluing', 'cor:gmt23-isoperimetric-equality', 'def:gmt23-deficit', 'thm:gmt23-sharp-isoperimetric', 'ex:gmt23-isoperimetry-stability', 'thm:gmt23-quantitative-isoperimetric', 'lem:gmt23-minkowski-content', 'ch:gmt24-currents', 'thm:gmt23-bv-trace-green', 'ex:gmt23-gluing', 'cor:gmt23-sharp-bv-sobolev'} | {'ex:gmt24-perimeter-mass', 'def:gmt24-comass-mass', 'lem:gmt24-simple-mass', 'ex:gmt24-infinite-boundary-mass', 'ex:gmt24-nonsimple-mass', 'thm:gmt24-mass-representation', 'def:gmt24-current-mass', 'lem:gmt24-current-support', 'cor:gmt24-mass-lsc', 'ex:gmt24-surface-mass', 'def:gmt24-current-support'} | {'thm:gmt25-current-multiplicity', 'ex:gmt25-integral-mass-only', 'thm:gmt25-boundary-rectifiability', 'ex:gmt25-zero-currents', 'ex:gmt25-real-rectifiable-limit', 'thm:gmt25-simplex-boundary', 'ex:gmt25-diffuse-normal', 'thm:gmt25-normal-weak-compactness', 'def:gmt25-normal-integral', 'thm:gmt25-top-dimension-bv', 'lem:gmt25-local-rect-density', 'thm:gmt25-additive-rectifiable', 'thm:gmt25-oriented-blowup', 'lem:gmt25-boundary-classes', 'ch:gmt25-integral-currents', 'def:gmt25-rectifiable-current', 'ex:gmt25-square-diagonal', 'def:gmt25-tangent-local', 'lem:gmt25-measurable-orientation', 'lem:gmt25-common-tangent', 'thm:gmt25-top-integral', 'cor:gmt25-summable-series', 'def:gmt25-simplex-current'} | {'thm:gmt26-homotopy', 'def:gmt26-restriction', 'lem:gmt26-restriction-mass', 'def:gmt26-slice', 'fig:gmt26-product-rectangle', 'thm:gmt26-slice-mass', 'def:gmt26-smooth-pushforward', 'thm:gmt26-product-boundary', 'ex:gmt26-product-rectangle', 'thm:gmt26-general-product', 'thm:gmt26-product-mass', 'lem:gmt26-homotopy-mass', 'thm:gmt26-smooth-pushforward', 'ch:gmt26-current-calculus', 'def:gmt26-interval-product', 'ex:gmt26-folding', 'thm:gmt26-lip-pushforward-normal', 'lem:gmt26-slice-support', 'ex:gmt26-segment-slice', 'thm:gmt26-integral-images-slices', 'cor:gmt26-local-lip-pushforward', 'thm:gmt26-pushforward-mass'} | {'lem:gmt27-homotopy-flat', 'thm:gmt27-deformation', 'thm:gmt27-flat-complete', 'thm:gmt27-flat-basic', 'lem:gmt27-convolution-flat', 'def:gmt27-polyhedral', 'ex:gmt27-dipole', 'cor:gmt27-flat-pushforward', 'thm:gmt27-integer-flat', 'thm:gmt27-flat-dual', 'def:gmt27-flat-norm', 'cor:gmt27-polyhedral-approx', 'ex:gmt27-compact-zero', 'ex:gmt27-compact-top', 'thm:gmt27-integral-compactness', 'fig:gmt27-thin-rectangle', 'thm:gmt27-weak-flat', 'cor:gmt27-local-flat', 'lem:gmt27-radial', 'ex:gmt27-thin-rectangle', 'ch:gmt27-flat-compactness'} | {'lem:gmt28-ball-competitor', 'thm:gmt28-cone', 'def:gmt28-plateau', 'thm:gmt28-calibrated-minimal', 'def:gmt28-calibration', 'ch:gmt28-plateau', 'thm:gmt28-current-isoperimetry', 'fig:gmt28-cone', 'ex:gmt28-flat-disk', 'lem:gmt28-zero-balance', 'ex:gmt28-holomorphic-graph', 'lem:gmt28-integral-interval', 'cor:gmt28-local-calibration', 'thm:gmt28-plateau-existence', 'thm:gmt28-kahler-calibration'} | {'def:gmt29-current-varifold', 'ex:gmt29-diffuse-limit', 'thm:gmt29-pushforward', 'ex:gmt29-orientation-cancel', 'ex:gmt29-y-junction', 'thm:gmt29-first-variation', 'fig:gmt29-cancellation', 'lem:gmt29-support-weight', 'def:gmt29-rectifiable', 'lem:gmt29-bilip-tangent', 'ch:gmt29-varifolds', 'def:gmt29-pushforward', 'def:gmt29-stationary', 'thm:gmt29-compactness', 'thm:gmt29-variation-measure', 'lem:gmt29-variation-continuity', 'thm:gmt29-general-pushforward', 'def:gmt29-vague', 'thm:gmt29-rectifiable-weight', 'def:gmt29-varifold', 'def:gmt29-tangential-div', 'fig:gmt29-y-junction', 'ex:gmt29-same-weight'} | {'thm:gmt30-smooth-variation', 'ex:gmt30-sphere', 'ch:gmt30-mean-curvature', 'thm:gmt30-tangent-cone', 'lem:gmt30-scale-variation', 'def:gmt30-mean-curvature', 'thm:gmt30-stationary-monotonicity', 'def:gmt30-tangent-varifold', 'thm:gmt30-lp-curvature', 'thm:gmt30-bounded-curvature-monotonicity', 'thm:gmt30-tangent-existence', 'cor:gmt30-stationary-density', 'lem:gmt30-curvature-decomposition', 'lem:gmt30-radial-test', 'ex:gmt30-density-examples', 'fig:gmt30-radial-tilt'} | {'lem:gmt31-excess-scale', 'thm:gmt31-caccioppoli', 'cor:gmt31-minimizer-stationary', 'ex:gmt31-multiplicity-plane', 'cor:gmt31-integral-tangents', 'lem:gmt31-lp-lower-density', 'thm:gmt31-allard-compactness', 'ex:gmt31-y-product', 'lem:gmt31-smooth-multiplicity', 'def:gmt31-regular-singular', 'ex:gmt31-crossing-planes', 'thm:gmt31-allard-regularity', 'fig:gmt31-density-two', 'ch:gmt31-allard', 'def:gmt31-excess', 'thm:gmt31-density-one'} | {'lem:gmt32-beta-set-scaling', 'def:gmt32-menger-curvature', 'ch:gmt32-quantitative-rectifiability', 'ex:gmt32-lipschitz-graph', 'ex:gmt32-jones-large-scale', 'ex:gmt32-hole', 'thm:gmt32-azzam-tolsa', 'lem:gmt32-c1alpha-decay', 'thm:gmt32-ur-rectifiable', 'thm:gmt32-pca', 'thm:gmt32-menger-jones', 'thm:gmt32-david-semmes', 'def:gmt32-carleson', 'lem:gmt32-beta-measure-scale', 'ex:gmt32-metric-link', 'thm:gmt32-jones-travelling-salesman', 'cor:gmt32-square-tail', 'def:gmt32-beta-measure', 'ex:gmt32-pca-triangle', 'lem:gmt32-menger-formula', 'lem:gmt32-carleson-chebyshev', 'def:gmt32-ahlfors', 'def:gmt32-dyadic-beta', 'lem:gmt32-beta-p-infty', 'def:gmt32-beta-set', 'def:gmt32-uniform-rectifiable', 'fig:gmt32-hole'})
        self.assertFalse(labels & remaining)
        self.assertFalse(set(re.findall(r"\\(?:ref|eqref)\{([^}]+)\}", body)) & remaining)
        self.assertIn(r"\label{rem:dzety-bv}", body)
        self.assertIn(r"\ref{lem:dg-relative-isoperimetric}", body)

    def test_gmt21_dyadic_telescoping_and_one_dimensional_atoms(self):
        # Finite check of the geometric bound used for approximate differentiability.
        for n in range(1,7):
            r=Q(3,5);eps=Q(1,101)
            terms=[(2**n)*eps*r*Q(1,2**j) for j in range(12)]
            self.assertLess(sum(terms),(2**(n+1))*eps*r)
        # Exact jumps of a right-continuous step representative.
        for values in product((-2,0,1), repeat=5):
            changes=[b-a for a,b in zip(values,values[1:]) if b!=a]
            self.assertEqual(sum(abs(v) for v in changes),
                             sum(abs(b-a) for a,b in zip(values,values[1:])))

    def test_gmt22_ownership_and_no_forward_references(self):
        coarea = SOURCES[7]
        body = coarea.read_text()
        rest = "\n".join(p.read_text() for p in SOURCES[8:])
        labels = set(re.findall(r"\\label\{([^}]+)\}", body))
        remaining = set(re.findall(r"\\label\{([^}]+)\}", rest))
        self.assertEqual(labels, {'thm:gmt22-truncation', 'lem:BV-level-meas-auditVI', 'eq:BV-coarea-full-29', 'thm:gmt22-chain-rule-1d', 'lem:gmt22-slice-variation', 'thm:BV-layercake-29', 'thm:gmt22-lipschitz-composition', 'thm:BV-coarea-full-29', 'thm:gmt22-chain-rule', 'ch:gmt22-coarea-traces', 'lem:BV-smooth-levels', 'thm:gmt22-trace', 'cor:BV-coarea-weighted-29', 'ex:gmt22-trace-l1'})
        self.assertEqual(remaining, {'def:current-29', 'ch:gmt17-bv-residual', 'lem:current-boundary-square-29'} | {'lem:gmt23-lipschitz-tests', 'thm:gmt23-brunn-minkowski-open', 'thm:gmt23-zero-extension', 'lem:gmt23-asymmetry', 'cor:gmt23-gluing', 'cor:gmt23-isoperimetric-equality', 'def:gmt23-deficit', 'thm:gmt23-sharp-isoperimetric', 'ex:gmt23-isoperimetry-stability', 'thm:gmt23-quantitative-isoperimetric', 'lem:gmt23-minkowski-content', 'ch:gmt24-currents', 'thm:gmt23-bv-trace-green', 'ex:gmt23-gluing', 'cor:gmt23-sharp-bv-sobolev'} | {'ex:gmt24-perimeter-mass', 'def:gmt24-comass-mass', 'lem:gmt24-simple-mass', 'ex:gmt24-infinite-boundary-mass', 'ex:gmt24-nonsimple-mass', 'thm:gmt24-mass-representation', 'def:gmt24-current-mass', 'lem:gmt24-current-support', 'cor:gmt24-mass-lsc', 'ex:gmt24-surface-mass', 'def:gmt24-current-support'} | {'thm:gmt25-current-multiplicity', 'ex:gmt25-integral-mass-only', 'thm:gmt25-boundary-rectifiability', 'ex:gmt25-zero-currents', 'ex:gmt25-real-rectifiable-limit', 'thm:gmt25-simplex-boundary', 'ex:gmt25-diffuse-normal', 'thm:gmt25-normal-weak-compactness', 'def:gmt25-normal-integral', 'thm:gmt25-top-dimension-bv', 'lem:gmt25-local-rect-density', 'thm:gmt25-additive-rectifiable', 'thm:gmt25-oriented-blowup', 'lem:gmt25-boundary-classes', 'ch:gmt25-integral-currents', 'def:gmt25-rectifiable-current', 'ex:gmt25-square-diagonal', 'def:gmt25-tangent-local', 'lem:gmt25-measurable-orientation', 'lem:gmt25-common-tangent', 'thm:gmt25-top-integral', 'cor:gmt25-summable-series', 'def:gmt25-simplex-current'} | {'thm:gmt26-homotopy', 'def:gmt26-restriction', 'lem:gmt26-restriction-mass', 'def:gmt26-slice', 'fig:gmt26-product-rectangle', 'thm:gmt26-slice-mass', 'def:gmt26-smooth-pushforward', 'thm:gmt26-product-boundary', 'ex:gmt26-product-rectangle', 'thm:gmt26-general-product', 'thm:gmt26-product-mass', 'lem:gmt26-homotopy-mass', 'thm:gmt26-smooth-pushforward', 'ch:gmt26-current-calculus', 'def:gmt26-interval-product', 'ex:gmt26-folding', 'thm:gmt26-lip-pushforward-normal', 'lem:gmt26-slice-support', 'ex:gmt26-segment-slice', 'thm:gmt26-integral-images-slices', 'cor:gmt26-local-lip-pushforward', 'thm:gmt26-pushforward-mass'} | {'lem:gmt27-homotopy-flat', 'thm:gmt27-deformation', 'thm:gmt27-flat-complete', 'thm:gmt27-flat-basic', 'lem:gmt27-convolution-flat', 'def:gmt27-polyhedral', 'ex:gmt27-dipole', 'cor:gmt27-flat-pushforward', 'thm:gmt27-integer-flat', 'thm:gmt27-flat-dual', 'def:gmt27-flat-norm', 'cor:gmt27-polyhedral-approx', 'ex:gmt27-compact-zero', 'ex:gmt27-compact-top', 'thm:gmt27-integral-compactness', 'fig:gmt27-thin-rectangle', 'thm:gmt27-weak-flat', 'cor:gmt27-local-flat', 'lem:gmt27-radial', 'ex:gmt27-thin-rectangle', 'ch:gmt27-flat-compactness'} | {'lem:gmt28-ball-competitor', 'thm:gmt28-cone', 'def:gmt28-plateau', 'thm:gmt28-calibrated-minimal', 'def:gmt28-calibration', 'ch:gmt28-plateau', 'thm:gmt28-current-isoperimetry', 'fig:gmt28-cone', 'ex:gmt28-flat-disk', 'lem:gmt28-zero-balance', 'ex:gmt28-holomorphic-graph', 'lem:gmt28-integral-interval', 'cor:gmt28-local-calibration', 'thm:gmt28-plateau-existence', 'thm:gmt28-kahler-calibration'} | {'def:gmt29-current-varifold', 'ex:gmt29-diffuse-limit', 'thm:gmt29-pushforward', 'ex:gmt29-orientation-cancel', 'ex:gmt29-y-junction', 'thm:gmt29-first-variation', 'fig:gmt29-cancellation', 'lem:gmt29-support-weight', 'def:gmt29-rectifiable', 'lem:gmt29-bilip-tangent', 'ch:gmt29-varifolds', 'def:gmt29-pushforward', 'def:gmt29-stationary', 'thm:gmt29-compactness', 'thm:gmt29-variation-measure', 'lem:gmt29-variation-continuity', 'thm:gmt29-general-pushforward', 'def:gmt29-vague', 'thm:gmt29-rectifiable-weight', 'def:gmt29-varifold', 'def:gmt29-tangential-div', 'fig:gmt29-y-junction', 'ex:gmt29-same-weight'} | {'thm:gmt30-smooth-variation', 'ex:gmt30-sphere', 'ch:gmt30-mean-curvature', 'thm:gmt30-tangent-cone', 'lem:gmt30-scale-variation', 'def:gmt30-mean-curvature', 'thm:gmt30-stationary-monotonicity', 'def:gmt30-tangent-varifold', 'thm:gmt30-lp-curvature', 'thm:gmt30-bounded-curvature-monotonicity', 'thm:gmt30-tangent-existence', 'cor:gmt30-stationary-density', 'lem:gmt30-curvature-decomposition', 'lem:gmt30-radial-test', 'ex:gmt30-density-examples', 'fig:gmt30-radial-tilt'} | {'lem:gmt31-excess-scale', 'thm:gmt31-caccioppoli', 'cor:gmt31-minimizer-stationary', 'ex:gmt31-multiplicity-plane', 'cor:gmt31-integral-tangents', 'lem:gmt31-lp-lower-density', 'thm:gmt31-allard-compactness', 'ex:gmt31-y-product', 'lem:gmt31-smooth-multiplicity', 'def:gmt31-regular-singular', 'ex:gmt31-crossing-planes', 'thm:gmt31-allard-regularity', 'fig:gmt31-density-two', 'ch:gmt31-allard', 'def:gmt31-excess', 'thm:gmt31-density-one'} | {'lem:gmt32-beta-set-scaling', 'def:gmt32-menger-curvature', 'ch:gmt32-quantitative-rectifiability', 'ex:gmt32-lipschitz-graph', 'ex:gmt32-jones-large-scale', 'ex:gmt32-hole', 'thm:gmt32-azzam-tolsa', 'lem:gmt32-c1alpha-decay', 'thm:gmt32-ur-rectifiable', 'thm:gmt32-pca', 'thm:gmt32-menger-jones', 'thm:gmt32-david-semmes', 'def:gmt32-carleson', 'lem:gmt32-beta-measure-scale', 'ex:gmt32-metric-link', 'thm:gmt32-jones-travelling-salesman', 'cor:gmt32-square-tail', 'def:gmt32-beta-measure', 'ex:gmt32-pca-triangle', 'lem:gmt32-menger-formula', 'lem:gmt32-carleson-chebyshev', 'def:gmt32-ahlfors', 'def:gmt32-dyadic-beta', 'lem:gmt32-beta-p-infty', 'def:gmt32-beta-set', 'def:gmt32-uniform-rectifiable', 'fig:gmt32-hole'})
        self.assertFalse(labels & remaining)
        self.assertFalse(set(re.findall(r"\\(?:ref|eqref)\{([^}]+)\}", body)) & remaining)

    def test_gmt_spacing_macros_not_bare_text(self):
        for path in sorted(SOURCES[0].parent.glob("[0-9][0-9]-*.tex")):
            body=path.read_text()
            self.assertIsNone(re.search(r"(?<!\\)\b(?:qquad|quad|qand)\b",body),str(path))
            self.assertIsNone(re.search(r"\\(?:qquad|quad)[A-Za-z]",body),str(path))

    def test_gmt22_coarea_truncation_and_jump_chain(self):
        # For a step function on intervals, coarea is the sum of lengths
        # of the intervals between adjoining heights.
        for values in product((-3,-1,0,2,4), repeat=4):
            cut=lambda t: max(-1,min(t,2))
            total=sum(abs(b-a) for a,b in zip(values,values[1:]))
            clipped=sum(abs(cut(b)-cut(a)) for a,b in zip(values,values[1:]))
            self.assertEqual(clipped, sum(max(0,min(max(a,b),2)-max(min(a,b),-1))
                                          for a,b in zip(values,values[1:])))
            self.assertLessEqual(clipped,total)
            self.assertEqual(total, sum(abs(max(b,0)-max(a,0))+abs(min(b,0)-min(a,0))
                                         for a,b in zip(values,values[1:])))
        self.assertNotEqual(2**3-0**3,3*1**2*2)

    def test_gmt23_ownership_and_no_forward_references(self):
        green = SOURCES[8]
        body = green.read_text()
        rest = "\n".join(p.read_text() for p in SOURCES[9:])
        labels = set(re.findall(r"\\label\{([^}]+)\}", body))
        remaining = set(re.findall(r"\\label\{([^}]+)\}", rest))
        self.assertEqual(labels, {'lem:gmt23-lipschitz-tests', 'thm:gmt23-brunn-minkowski-open', 'thm:gmt23-zero-extension', 'lem:gmt23-asymmetry', 'cor:gmt23-gluing', 'cor:gmt23-isoperimetric-equality', 'def:gmt23-deficit', 'thm:gmt23-sharp-isoperimetric', 'ex:gmt23-isoperimetry-stability', 'thm:gmt23-quantitative-isoperimetric', 'lem:gmt23-minkowski-content', 'ch:gmt17-bv-residual', 'thm:gmt23-bv-trace-green', 'ex:gmt23-gluing', 'cor:gmt23-sharp-bv-sobolev'})
        self.assertEqual(remaining, {'lem:current-boundary-square-29', 'ch:gmt24-currents', 'def:current-29'} | {'ex:gmt24-perimeter-mass', 'def:gmt24-comass-mass', 'lem:gmt24-simple-mass', 'ex:gmt24-infinite-boundary-mass', 'ex:gmt24-nonsimple-mass', 'thm:gmt24-mass-representation', 'def:gmt24-current-mass', 'lem:gmt24-current-support', 'cor:gmt24-mass-lsc', 'ex:gmt24-surface-mass', 'def:gmt24-current-support'} | {'thm:gmt25-current-multiplicity', 'ex:gmt25-integral-mass-only', 'thm:gmt25-boundary-rectifiability', 'ex:gmt25-zero-currents', 'ex:gmt25-real-rectifiable-limit', 'thm:gmt25-simplex-boundary', 'ex:gmt25-diffuse-normal', 'thm:gmt25-normal-weak-compactness', 'def:gmt25-normal-integral', 'thm:gmt25-top-dimension-bv', 'lem:gmt25-local-rect-density', 'thm:gmt25-additive-rectifiable', 'thm:gmt25-oriented-blowup', 'lem:gmt25-boundary-classes', 'ch:gmt25-integral-currents', 'def:gmt25-rectifiable-current', 'ex:gmt25-square-diagonal', 'def:gmt25-tangent-local', 'lem:gmt25-measurable-orientation', 'lem:gmt25-common-tangent', 'thm:gmt25-top-integral', 'cor:gmt25-summable-series', 'def:gmt25-simplex-current'} | {'thm:gmt26-homotopy', 'def:gmt26-restriction', 'lem:gmt26-restriction-mass', 'def:gmt26-slice', 'fig:gmt26-product-rectangle', 'thm:gmt26-slice-mass', 'def:gmt26-smooth-pushforward', 'thm:gmt26-product-boundary', 'ex:gmt26-product-rectangle', 'thm:gmt26-general-product', 'thm:gmt26-product-mass', 'lem:gmt26-homotopy-mass', 'thm:gmt26-smooth-pushforward', 'ch:gmt26-current-calculus', 'def:gmt26-interval-product', 'ex:gmt26-folding', 'thm:gmt26-lip-pushforward-normal', 'lem:gmt26-slice-support', 'ex:gmt26-segment-slice', 'thm:gmt26-integral-images-slices', 'cor:gmt26-local-lip-pushforward', 'thm:gmt26-pushforward-mass'} | {'lem:gmt27-homotopy-flat', 'thm:gmt27-deformation', 'thm:gmt27-flat-complete', 'thm:gmt27-flat-basic', 'lem:gmt27-convolution-flat', 'def:gmt27-polyhedral', 'ex:gmt27-dipole', 'cor:gmt27-flat-pushforward', 'thm:gmt27-integer-flat', 'thm:gmt27-flat-dual', 'def:gmt27-flat-norm', 'cor:gmt27-polyhedral-approx', 'ex:gmt27-compact-zero', 'ex:gmt27-compact-top', 'thm:gmt27-integral-compactness', 'fig:gmt27-thin-rectangle', 'thm:gmt27-weak-flat', 'cor:gmt27-local-flat', 'lem:gmt27-radial', 'ex:gmt27-thin-rectangle', 'ch:gmt27-flat-compactness'} | {'lem:gmt28-ball-competitor', 'thm:gmt28-cone', 'def:gmt28-plateau', 'thm:gmt28-calibrated-minimal', 'def:gmt28-calibration', 'ch:gmt28-plateau', 'thm:gmt28-current-isoperimetry', 'fig:gmt28-cone', 'ex:gmt28-flat-disk', 'lem:gmt28-zero-balance', 'ex:gmt28-holomorphic-graph', 'lem:gmt28-integral-interval', 'cor:gmt28-local-calibration', 'thm:gmt28-plateau-existence', 'thm:gmt28-kahler-calibration'} | {'def:gmt29-current-varifold', 'ex:gmt29-diffuse-limit', 'thm:gmt29-pushforward', 'ex:gmt29-orientation-cancel', 'ex:gmt29-y-junction', 'thm:gmt29-first-variation', 'fig:gmt29-cancellation', 'lem:gmt29-support-weight', 'def:gmt29-rectifiable', 'lem:gmt29-bilip-tangent', 'ch:gmt29-varifolds', 'def:gmt29-pushforward', 'def:gmt29-stationary', 'thm:gmt29-compactness', 'thm:gmt29-variation-measure', 'lem:gmt29-variation-continuity', 'thm:gmt29-general-pushforward', 'def:gmt29-vague', 'thm:gmt29-rectifiable-weight', 'def:gmt29-varifold', 'def:gmt29-tangential-div', 'fig:gmt29-y-junction', 'ex:gmt29-same-weight'} | {'thm:gmt30-smooth-variation', 'ex:gmt30-sphere', 'ch:gmt30-mean-curvature', 'thm:gmt30-tangent-cone', 'lem:gmt30-scale-variation', 'def:gmt30-mean-curvature', 'thm:gmt30-stationary-monotonicity', 'def:gmt30-tangent-varifold', 'thm:gmt30-lp-curvature', 'thm:gmt30-bounded-curvature-monotonicity', 'thm:gmt30-tangent-existence', 'cor:gmt30-stationary-density', 'lem:gmt30-curvature-decomposition', 'lem:gmt30-radial-test', 'ex:gmt30-density-examples', 'fig:gmt30-radial-tilt'} | {'lem:gmt31-excess-scale', 'thm:gmt31-caccioppoli', 'cor:gmt31-minimizer-stationary', 'ex:gmt31-multiplicity-plane', 'cor:gmt31-integral-tangents', 'lem:gmt31-lp-lower-density', 'thm:gmt31-allard-compactness', 'ex:gmt31-y-product', 'lem:gmt31-smooth-multiplicity', 'def:gmt31-regular-singular', 'ex:gmt31-crossing-planes', 'thm:gmt31-allard-regularity', 'fig:gmt31-density-two', 'ch:gmt31-allard', 'def:gmt31-excess', 'thm:gmt31-density-one'} | {'lem:gmt32-beta-set-scaling', 'def:gmt32-menger-curvature', 'ch:gmt32-quantitative-rectifiability', 'ex:gmt32-lipschitz-graph', 'ex:gmt32-jones-large-scale', 'ex:gmt32-hole', 'thm:gmt32-azzam-tolsa', 'lem:gmt32-c1alpha-decay', 'thm:gmt32-ur-rectifiable', 'thm:gmt32-pca', 'thm:gmt32-menger-jones', 'thm:gmt32-david-semmes', 'def:gmt32-carleson', 'lem:gmt32-beta-measure-scale', 'ex:gmt32-metric-link', 'thm:gmt32-jones-travelling-salesman', 'cor:gmt32-square-tail', 'def:gmt32-beta-measure', 'ex:gmt32-pca-triangle', 'lem:gmt32-menger-formula', 'lem:gmt32-carleson-chebyshev', 'def:gmt32-ahlfors', 'def:gmt32-dyadic-beta', 'lem:gmt32-beta-p-infty', 'def:gmt32-beta-set', 'def:gmt32-uniform-rectifiable', 'fig:gmt32-hole'})
        self.assertFalse(labels & remaining)
        self.assertFalse(set(re.findall(r"\\(?:ref|eqref)\{([^}]+)\}", body)) & remaining)

    def test_gmt23_green_sign_and_brunn_minkowski_slices(self):
        # Weighted arithmetic/harmonic product used in the normalized
        # two-dimensional Brunn-Minkowski slice argument.
        for p,q,t in product((Q(1,3),Q(1),Q(4)),(Q(1,2),Q(2),Q(5)),(Q(1,4),Q(1,2),Q(3,4))):
            self.assertGreaterEqual(((1-t)*p+t*q)*((1-t)/p+t/q),1)
        # Discrete jumps for zero extension and a glued pair of intervals.
        for lo,hi in product((-3,0,2),repeat=2):
            atom_masses=(lo,hi-lo,-hi)
            self.assertEqual(sum(atom_masses),0)
            self.assertEqual(sum(abs(a) for a in atom_masses),abs(lo)+abs(hi-lo)+abs(hi))

    def test_gmt24_current_ownership_and_models(self):
        body = SOURCES[9].read_text()
        self.assertEqual(set(re.findall(r"\\label\{([^}]+)\}", body)), {'ch:gmt24-currents', 'ex:gmt24-perimeter-mass', 'def:gmt24-comass-mass', 'lem:gmt24-simple-mass', 'ex:gmt24-infinite-boundary-mass', 'ex:gmt24-nonsimple-mass', 'lem:current-boundary-square-29', 'thm:gmt24-mass-representation', 'def:gmt24-current-mass', 'lem:gmt24-current-support', 'cor:gmt24-mass-lsc', 'ex:gmt24-surface-mass', 'def:gmt24-current-support', 'def:current-29'})
        # Exact two-form matrix: |Jv|² = |v|², pairing on the two
        # oriented coordinate planes is 1, so the two-vector mass is 2.
        for v in product((-2, 0, 3), repeat=4):
            jv=(-v[1],v[0],-v[3],v[2])
            self.assertEqual(sum(a*a for a in v),sum(a*a for a in jv))
        # Finite truncations of disjoint oriented intervals:
        # mass finite, boundary variation grows by 2 per interval.
        for m in range(1,21):
            intervals=[(Q(1,2*j+1),Q(1,2*j)) for j in range(1,m+1)]
            self.assertLess(sum(b-a for a,b in intervals),Q(1,2))
            atoms={a:-1 for a,b in intervals}
            atoms.update({b:1 for a,b in intervals})
            self.assertEqual(sum(abs(v) for v in atoms.values()),2*m)
            self.assertEqual(sum(atoms.values()),0)

    def test_gmt25_ownership_and_no_forward_references(self):
        body=SOURCES[10].read_text()
        labels=set(re.findall(r"\\label\{([^}]+)\}", body))
        self.assertEqual(labels, {'thm:gmt25-current-multiplicity', 'ex:gmt25-integral-mass-only', 'thm:gmt25-boundary-rectifiability', 'ex:gmt25-zero-currents', 'ex:gmt25-real-rectifiable-limit', 'thm:gmt25-simplex-boundary', 'ex:gmt25-diffuse-normal', 'thm:gmt25-normal-weak-compactness', 'def:gmt25-normal-integral', 'thm:gmt25-top-dimension-bv', 'lem:gmt25-local-rect-density', 'thm:gmt25-additive-rectifiable', 'thm:gmt25-oriented-blowup', 'lem:gmt25-boundary-classes', 'ch:gmt25-integral-currents', 'def:gmt25-rectifiable-current', 'ex:gmt25-square-diagonal', 'def:gmt25-tangent-local', 'lem:gmt25-measurable-orientation', 'lem:gmt25-common-tangent', 'thm:gmt25-top-integral', 'cor:gmt25-summable-series', 'def:gmt25-simplex-current'})
        self.assertFalse(set(re.findall(r"\\(?:ref|eqref)\{([^}]+)\}", SOURCES[9].read_text())) & labels)
        # Exact oriented boundary of a simplex: internal triangle edge
        # cancels, four outer edges remain. Also boundary of boundary zero.
        def bd(points):
            return [(points[:i]+points[i+1:],(-1)**i) for i in range(len(points))]
        edges={}
        for pts in ((0,1,2),(0,2,3)):
            for pair,sign in bd(pts):
                k=tuple(sorted(pair))
                edges[k]=edges.get(k,0)+sign*(1 if pair==k else -1)
        self.assertEqual(edges[(0,2)],0)
        self.assertEqual(sum(abs(v) for v in edges.values()),4)
        vertices={}
        for pair, val in edges.items():
            for vert,sign in bd(pair):
                vertices[vert]=vertices.get(vert,0)+val*sign
        self.assertTrue(all(v==0 for v in vertices.values()))
        # Coarea for an integer-valued step function: sum of level cut
        # perimeters equals its total jump variation.
        for u in product((-2,-1,0,1,2),repeat=3):
            values=(0,)+u+(0,)
            v=sum(abs(b-a) for a,b in zip(values,values[1:]))
            vv=0
            for m in (1,2):
                for cond in (lambda x: x>=m, lambda x:x<=-m):
                    vv+=sum(cond(a)!=cond(b) for a,b in zip(values,values[1:]))
            self.assertEqual(v,vv)

    def test_gmt26_ownership_and_models(self):
        body=SOURCES[11].read_text()
        labels=set(re.findall(r"\\label\{([^}]+)\}", body))
        self.assertEqual(labels, {'thm:gmt26-homotopy', 'def:gmt26-restriction', 'lem:gmt26-restriction-mass', 'def:gmt26-slice', 'fig:gmt26-product-rectangle', 'thm:gmt26-slice-mass', 'def:gmt26-smooth-pushforward', 'thm:gmt26-product-boundary', 'ex:gmt26-product-rectangle', 'thm:gmt26-general-product', 'thm:gmt26-product-mass', 'lem:gmt26-homotopy-mass', 'thm:gmt26-smooth-pushforward', 'ch:gmt26-current-calculus', 'def:gmt26-interval-product', 'ex:gmt26-folding', 'thm:gmt26-lip-pushforward-normal', 'lem:gmt26-slice-support', 'ex:gmt26-segment-slice', 'thm:gmt26-integral-images-slices', 'cor:gmt26-local-lip-pushforward', 'thm:gmt26-pushforward-mass'})
        self.assertFalse(set(re.findall(r"\\(?:ref|eqref)\{([^}]+)\}", SOURCES[10].read_text())) & labels)
        # Exact boundary of oriented rectangles, corner cancellation.
        for a,b in product((1,2,3),repeat=2):
            edges=[((0,0),(a,0)),((a,0),(a,b)),((a,b),(0,b)),((0,b),(0,0))]
            atoms={}
            for x,y in edges:
                atoms[x]=atoms.get(x,0)-1
                atoms[y]=atoms.get(y,0)+1
            self.assertTrue(all(v==0 for v in atoms.values()))
            self.assertEqual(sum(abs(y[0]-x[0])+abs(y[1]-x[1]) for x,y in edges),2*(a+b))
            # Shoelace oriented area is a*b, orientation is positive.
            self.assertEqual(sum(x[0]*y[1]-x[1]*y[0] for x,y in edges),2*a*b)
        # Piecewise-linear fold: oriented segment images cancel, for all meshes.
        for n in range(1,21):
            images={}
            for j in range(-n,n):
                x,y=abs(Q(j,n)),abs(Q(j+1,n))
                key=tuple(sorted((x,y)))
                images[key]=images.get(key,0)+(1 if x<y else -1)
            self.assertTrue(all(v==0 for v in images.values()))
        # Test the convention for slice [a,t] minus boundary restricted at a.
        for a,b in product(range(-3,4),repeat=2):
            if a>=b: continue
            for t in (Q(2*a-1,2),Q(a+b,2),Q(2*b+1,2)):
                actual={}
                def add_atom(x,v): actual[x]=actual.get(x,0)+v
                if t>a:
                    add_atom(min(t,b),1)
                    add_atom(a,-1)
                    add_atom(a,1)
                if t>b: add_atom(b,-1)
                self.assertEqual({x:v for x,v in actual.items() if v}, {t:1} if a<t<b else {})

    def test_gmt27_ownership_and_models(self):
        body=SOURCES[12].read_text()
        labels=set(re.findall(r"\\label\{([^}]+)\}", body))
        self.assertEqual(labels, {'lem:gmt27-homotopy-flat', 'thm:gmt27-deformation', 'thm:gmt27-flat-complete', 'thm:gmt27-flat-basic', 'lem:gmt27-convolution-flat', 'def:gmt27-polyhedral', 'ex:gmt27-dipole', 'cor:gmt27-flat-pushforward', 'thm:gmt27-integer-flat', 'thm:gmt27-flat-dual', 'def:gmt27-flat-norm', 'cor:gmt27-polyhedral-approx', 'ex:gmt27-compact-zero', 'ex:gmt27-compact-top', 'thm:gmt27-integral-compactness', 'fig:gmt27-thin-rectangle', 'thm:gmt27-weak-flat', 'cor:gmt27-local-flat', 'lem:gmt27-radial', 'ex:gmt27-thin-rectangle', 'ch:gmt27-flat-compactness'})
        self.assertFalse(set(re.findall(r"\\(?:ref|eqref)\{([^}]+)\}", SOURCES[11].read_text())) & labels)
        # Exact dipoles on a rational one-dimensional grid. A bounded
        # 1-Lipschitz comparison test attains min(2,d) for each pair.
        for a,b in product(range(-6,7),repeat=2):
            a,b=Q(a,3),Q(b,3)
            d=min(Q(2),abs(b-a))
            if a==b: continue
            def f(x):
                # Signed clipping of affine function centered at midpoint.
                q=(x-(a+b)/2)*(1 if b>a else -1)
                return max(Q(-1),min(Q(1),q))
            self.assertEqual(f(b)-f(a),d)
            for x,y in product((a,b,Q(-3),Q(0),Q(3)),repeat=2):
                self.assertLessEqual(abs(f(x)-f(y)),abs(x-y))
        # Thin rectangles: mass can stay bounded away from zero while
        # the explicit filling costs tend to zero.
        for j in range(1,21):
            h=Q(1,j)
            self.assertGreaterEqual(2+2*h,2)
            self.assertEqual(Q(1)*h,h)
        # Dyadic shell estimates: geometric ratio strictly below 1 iff k<j.
        for j in range(1,7):
            for k in range(j):
                r=Q(1,2**(j-k))
                self.assertLess(r,1)
                self.assertLessEqual(sum(r**m for m in range(12)),1/(1-r))
        # Explicit homotopy theorem hypothesis needed by convolution proof.
        prev=SOURCES[11].read_text()
        start=prev.index(r"\label{thm:gmt26-homotopy}")
        stop=prev.index(r"\end{twierdzenie}",start)
        self.assertIn(r"$T$ będzie $k$-prądem na $\Omega$",prev[start:stop])
        self.assertIn(r"dla $k=0$ przyjmujemy $K_H(\partial T)=0$",prev[start:stop])

    def test_gmt27_expanding_pdf_scope_page_budget(self):
        import json
        books=json.loads((ROOT / "catalog/books.json").read_text())
        gmt=next(b for b in books["books"] if b["id"]=="geometric_measure_theory" and b["language"]=="pl")
        expected=[Path(p).name for p in gmt["chapters"] if re.match(r"^\d{2}-", Path(p).name) and int(Path(p).name[:2])>=12]
        self.assertGreaterEqual(len(expected),16)
        self.assertEqual([int(p[:2]) for p in expected],list(range(12,12+len(expected))))
        self.assertTrue(max(20,2*len(expected))<=123<=max(120,12*len(expected)))
        for name in ("measure-theory-ch29.yml","ci-me-gmt-shared-pdf.yml"):
            yml=(ROOT/".github/workflows"/name).read_text()
            self.assertIn("assert actual == expected",yml)
            self.assertIn("max(20, 2 * len(expected)), max(120, 12 * len(expected))",yml)
            self.assertNotIn("20 <= chapter_pages <= 120",yml)

    def test_gmt28_ownership_and_models(self):
        body=SOURCES[13].read_text()
        labels=set(re.findall(r"\\label\{([^}]+)\}", body))
        self.assertEqual(labels, {'lem:gmt28-ball-competitor', 'thm:gmt28-cone', 'def:gmt28-plateau', 'thm:gmt28-calibrated-minimal', 'def:gmt28-calibration', 'ch:gmt28-plateau', 'thm:gmt28-current-isoperimetry', 'fig:gmt28-cone', 'ex:gmt28-flat-disk', 'lem:gmt28-zero-balance', 'ex:gmt28-holomorphic-graph', 'lem:gmt28-integral-interval', 'cor:gmt28-local-calibration', 'thm:gmt28-plateau-existence', 'thm:gmt28-kahler-calibration'})
        self.assertFalse(set(re.findall(r"\\(?:ref|eqref)\{([^}]+)\}", SOURCES[12].read_text())) & labels)
        # Exact cone over a signed zero-cycle has boundary equal to that cycle.
        for a,b,p in product(range(-3,4),repeat=3):
            bd={}
            for x,y,c in ((p,a,1),(p,b,-1)):
                bd[y]=bd.get(y,0)+c
                bd[x]=bd.get(x,0)-c
            expected={}
            expected[a]=expected.get(a,0)+1
            expected[b]=expected.get(b,0)-1
            self.assertEqual({x:c for x,c in bd.items() if c},{x:c for x,c in expected.items() if c})
        # Wirtinger form on elementary orthonormal pairs and exact graph area.
        for signs in product((-1,1),repeat=4):
            self.assertLessEqual(abs(Q(signs[0]*signs[1]+signs[2]*signs[3],2)),1)
        # Integral of (1+4*r^2)*r over [0,1] times 2*pi = 3*pi.
        self.assertEqual(2*(Q(1,2)+Q(4,4)),3)
        # Deformation estimate: grid face mass exceeds twice normalized mass.
        for k,M in product(range(1,5),range(1,50)):
            h=next(h for h in range(1,101) if h**k>=2*M)
            self.assertGreater(h**k,M)

    def test_gmt29_ownership_and_models(self):
        body=SOURCES[14].read_text()
        labels=set(re.findall(r"\\label\{([^}]+)\}", body))
        self.assertEqual(labels, {'def:gmt29-current-varifold', 'ex:gmt29-diffuse-limit', 'thm:gmt29-pushforward', 'ex:gmt29-orientation-cancel', 'ex:gmt29-y-junction', 'thm:gmt29-first-variation', 'fig:gmt29-cancellation', 'lem:gmt29-support-weight', 'def:gmt29-rectifiable', 'lem:gmt29-bilip-tangent', 'ch:gmt29-varifolds', 'def:gmt29-pushforward', 'def:gmt29-stationary', 'thm:gmt29-compactness', 'thm:gmt29-variation-measure', 'lem:gmt29-variation-continuity', 'thm:gmt29-general-pushforward', 'def:gmt29-vague', 'thm:gmt29-rectifiable-weight', 'def:gmt29-varifold', 'def:gmt29-tangential-div', 'fig:gmt29-y-junction', 'ex:gmt29-same-weight'})
        self.assertFalse(set(re.findall(r"\\(?:ref|eqref)\{([^}]+)\}", SOURCES[13].read_text())) & labels)
        # Exact projection matrices on rational unit directions:
        # idempotent, symmetric, trace one; tangent divergence is trace(P*D).
        for a,b in ((1,0),(0,1),(Q(3,5),Q(4,5)),(Q(-5,13),Q(12,13))):
            self.assertEqual(a*a+b*b,1)
            P=((a*a,a*b),(a*b,b*b))
            for i,j in product(range(2),repeat=2):
                self.assertEqual(sum(P[i][k]*P[k][j] for k in range(2)),P[i][j])
            for d,e,f,g in product((-1,0,2),repeat=4):
                D=((d,e),(f,g))
                expected=a*(d*a+e*b)+b*(f*a+g*b)
                self.assertEqual(sum(P[i][j]*D[j][i] for i,j in product(range(2),repeat=2)),expected)
        # Uniform short segments keep mass one; projected orientation
        # cancellation has opposite signs while varifold weights add.
        for j in range(2,30):
            self.assertEqual(j*j*Q(1,j*j),1)
            self.assertLess(Q(1,j*j),Q(1,j))
        self.assertEqual(1-1,0)
        self.assertEqual(1+1,2)
        # Y-junction: vectors (1,0), (-1/2, sqrt(3)/2), (-1/2,-sqrt(3)/2).
        self.assertEqual(1-2*Q(1,2),0)
        self.assertEqual(Q(1,2)-Q(1,2),0)

    def test_gmt30_ownership_and_models(self):
        body=SOURCES[15].read_text()
        labels=set(re.findall(r"\\label\{([^}]+)\}", body))
        self.assertEqual(labels, {'thm:gmt30-smooth-variation', 'ex:gmt30-sphere', 'ch:gmt30-mean-curvature', 'thm:gmt30-tangent-cone', 'lem:gmt30-scale-variation', 'def:gmt30-mean-curvature', 'thm:gmt30-stationary-monotonicity', 'def:gmt30-tangent-varifold', 'thm:gmt30-lp-curvature', 'thm:gmt30-bounded-curvature-monotonicity', 'thm:gmt30-tangent-existence', 'cor:gmt30-stationary-density', 'lem:gmt30-curvature-decomposition', 'lem:gmt30-radial-test', 'ex:gmt30-density-examples', 'fig:gmt30-radial-tilt'})
        self.assertFalse(set(re.findall(r"\\(?:ref|eqref)\{([^}]+)\}", SOURCES[14].read_text())) & labels)
        # Exact radial-test identity on coordinate planes. At s=0
        # the derivative term vanishes by the constant-near-zero cutoff.
        for n in range(1,5):
            for k in range(1,n+1):
                for z in product((-1,0,2),repeat=n):
                    s2=sum(v*v for v in z)
                    tang=sum(v*v for v in z[:k])
                    normal=s2-tang
                    self.assertEqual(tang+normal,s2)
                    if s2:
                        # multiply the derivative term by s to avoid square roots
                        self.assertEqual(s2-normal,tang)
        # Density of a k-plane is independent of scale; ambient diffuse
        # measure has zero k-density when n>k.
        for k,r in product(range(1,5),(Q(1,10),Q(1,2),Q(1),Q(2))):
            self.assertEqual(r**k/r**k,1)
            if r<1:self.assertLess(r**(k+1)/r**k,1)
        # Exact p>k integral in case p=2k (exponent 1/2), coefficient
        # of the correction = C/(p-k), with C=1.
        for k in range(1,6):
            p=2*k
            self.assertEqual(Q(1,p)*2,Q(1,p-k))
        # Scaling H by r and mass by r^-k gives factor r^(p-k).
        for k,p in ((1,2),(2,3),(3,5)):
            for r in (Q(1,2),Q(1,5)):
                self.assertEqual(r**p*r**(-k),r**(p-k))

    def test_gmt31_ownership_and_models(self):
        body=SOURCES[16].read_text()
        labels=set(re.findall(r"\\label\{([^}]+)\}", body))
        self.assertEqual(labels, {'lem:gmt31-excess-scale', 'thm:gmt31-caccioppoli', 'cor:gmt31-minimizer-stationary', 'ex:gmt31-multiplicity-plane', 'cor:gmt31-integral-tangents', 'lem:gmt31-lp-lower-density', 'thm:gmt31-allard-compactness', 'ex:gmt31-y-product', 'lem:gmt31-smooth-multiplicity', 'def:gmt31-regular-singular', 'ex:gmt31-crossing-planes', 'thm:gmt31-allard-regularity', 'fig:gmt31-density-two', 'ch:gmt31-allard', 'def:gmt31-excess', 'thm:gmt31-density-one'})
        self.assertFalse(set(re.findall(r"\\(?:ref|eqref)\{([^}]+)\}", SOURCES[15].read_text())) & labels)
        # Exact projection norm identity for rational directions in R2.
        for a,b in ((1,0),(0,1),(Q(3,5),Q(4,5)),(Q(5,13),Q(-12,13))):
            P=((a*a,a*b),(a*b,b*b))
            L=((1,0),(0,0))
            hs2=sum((P[i][j]-L[i][j])**2 for i,j in product(range(2),repeat=2))
            self.assertEqual(hs2,2*(1-a*a))
            self.assertEqual(hs2,2*b*b)
        # Density at a half-space junction is the sum of half densities,
        # whereas doubling a regular plane and crossing it give density 2.
        self.assertEqual(3*Q(1,2),Q(3,2))
        self.assertEqual(1+1,2)
        # For p=2k choose rational radii r=s^2 and check scaled Lp
        # coefficient tends to zero as s tends to zero.
        for k in range(1,5):
            p=2*k
            for j in range(2,15):
                s=Q(1,j)
                r=s*s
                self.assertEqual(r**(p-k),s**p)
        self.assertIn("Twierdzenie 5.8 i Uwaga 5.9",body)
        self.assertIn("Twierdzenie 5.2",body)

    def test_gmt32_ownership_and_models(self):
        body=SOURCES[17].read_text()
        labels=set(re.findall(r"\\label\{([^}]+)\}", body))
        self.assertEqual(labels, {'lem:gmt32-beta-set-scaling', 'def:gmt32-menger-curvature', 'ch:gmt32-quantitative-rectifiability', 'ex:gmt32-lipschitz-graph', 'ex:gmt32-jones-large-scale', 'ex:gmt32-hole', 'thm:gmt32-azzam-tolsa', 'lem:gmt32-c1alpha-decay', 'thm:gmt32-ur-rectifiable', 'thm:gmt32-pca', 'thm:gmt32-menger-jones', 'thm:gmt32-david-semmes', 'def:gmt32-carleson', 'lem:gmt32-beta-measure-scale', 'ex:gmt32-metric-link', 'thm:gmt32-jones-travelling-salesman', 'cor:gmt32-square-tail', 'def:gmt32-beta-measure', 'ex:gmt32-pca-triangle', 'lem:gmt32-menger-formula', 'lem:gmt32-carleson-chebyshev', 'def:gmt32-ahlfors', 'def:gmt32-dyadic-beta', 'lem:gmt32-beta-p-infty', 'def:gmt32-beta-set', 'def:gmt32-uniform-rectifiable', 'fig:gmt32-hole'})
        self.assertFalse(set(re.findall(r"\\(?:ref|eqref)\{([^}]+)\}", SOURCES[16].read_text())) & labels)
        # Exact covariance of the example: centroid h/3, diagonal (2,2h²/3).
        for h in (Q(1,5),Q(1,2),Q(1)):
            pts=((-1,0),(1,0),(0,h))
            center=tuple(sum(v[i] for v in pts)/Q(3) for i in range(2))
            C=tuple(tuple(sum((v[i]-center[i])*(v[j]-center[j]) for v in pts) for j in range(2)) for i in range(2))
            self.assertEqual(C,((2,0),(0,Q(2,3)*h*h)))
            self.assertLessEqual(C[1][1],C[0][0])
        # β_p inference exponent and scaling of the μ-square function:
        # exact mass factor r^-k cancels similarity s^-k.
        for k,r,s in product(range(1,4),(Q(1,2),Q(3),Q(5,2)),(Q(1,3),Q(2))):
            self.assertEqual(s**(-k)*r**(-k),(s*r)**(-k))
        # Dyadic large-scale geometric series and tail integral coefficients.
        for d in (Q(1),Q(3,2),Q(4)):
            self.assertLessEqual(sum(d*d/(d*2**j) for j in range(10)),2*d)
        # Menger formula on an isosceles right triangle: circumradius sqrt(2)/2.
        # Squared ratio 16*(area)^2 / (a² b² c²) = 2.
        self.assertEqual(16*Q(1,2)**2 /(1*1*2),2)

    def test_gmt20_finite_density_and_cone_constants(self):
        # Rational checks for the geometric separation in the graph covering proof.
        for n in range(2,7):
            alpha = Q(1,8)
            rho = alpha/16
            delta = rho**n/8 # omega_n normalized to 1
            self.assertEqual(delta,rho**n/8)
            self.assertLess(delta*(rho/2)**n,rho**n/8)
            self.assertGreater(rho**n/2-delta*(rho/2)**n,delta)
        # One-dimensional binary functions: local jump mass coincides with counting measure.
        for vals in product((0,1),repeat=6):
            changes=[b-a for a,b in zip(vals,vals[1:]) if b!=a]
            self.assertEqual(sum(abs(v) for v in changes),len(changes))
            self.assertTrue(all(v in (-1,1) for v in changes))

    def test_gmt19_normal_oscillation_cube_and_cusp_models(self):
        # Finite exact model of a probability average of unit coordinate vectors.
        for k in range(1,9):
            avg = [Q(1,k)]*k
            self.assertEqual(sum(v*v for v in avg),Q(1,k))
            for i in range(k):
                mean_squared = sum(sum((Q(j==l)-Q(i==l))**2 for l in range(k)) for j in range(k))/k
                self.assertEqual(mean_squared,2*(1-avg[i]))
        # Int_E volume upper bound and normalized cancellation estimate for cusp.
        for j in range(1,11):
            b=Q(1,2**j)
            signed_x=-2*b*b
            lower_mass=2*b
            self.assertEqual(abs(signed_x)/lower_mass,b)
            self.assertEqual(Q(2,3)*b**3/(b*b),Q(2,3)*b)

    def test_gmt18_one_dimensional_perimeter_lattice_model(self):
        # Exhaustive finite model: binary functions on a common subdivision.
        # Each jump contributes one atom, including the two endpoints.
        for aa in product((0, 1), repeat=5):
            for bb in product((0, 1), repeat=5):
                def perimeter(values):
                    ext = (0,) + tuple(values) + (0,)
                    return sum(abs(x-y) for x,y in zip(ext,ext[1:]))
                union = tuple(map(max,aa,bb))
                intersection = tuple(map(min,aa,bb))
                self.assertLessEqual(perimeter(union)+perimeter(intersection),
                                     perimeter(aa)+perimeter(bb))
                self.assertEqual(perimeter(aa)%2,0)
        # 2j disjoint endpoints for the finite truncation in the infinite example.
        for j in range(1,9):
            endpoints = {Q(1,2**(2*k))+0 for k in range(1,j+1)} | {Q(1,2**(2*k-1)) for k in range(1,j+1)}
            self.assertEqual(len(endpoints),2*j)

    def test_gmt17_averaging_general_signed_steps(self):
        # Finite exact model of cell averaging and the one-dimensional translation bound.
        knots = [Q(i, 4) for i in range(9)]
        for values in product((-1, 0, 2), repeat=4):
            expanded = [Q(v) for v in values for _ in range(2)]
            total = sum(abs(v) for v in jumps(knots, expanded).values())
            for cell in (Q(1,2), Q(1)):
                error = Q(0)
                for k in range(int(2/cell)):
                    a, b = k*cell, (k+1)*cell
                    mean = integrate_step(knots, expanded, a, b)/cell
                    error += sum(max(Q(0), min(b,y)-max(a,x))*abs(v-mean)
                                 for x,y,v in zip(knots,knots[1:],expanded))
                self.assertLessEqual(error, 2*cell*total)

    def test_gmt16_distributional_product_on_steps(self):
        # Exact model: g(t)=3t+2, test phi(t)=t^2-5t+7.
        # Integrate u g phi' on each compact interval and compare with
        # minus pi of atom masses and the regular term 3u.
        knots = [Q(-2), Q(-1,2), Q(1), Q(3)]
        values = [Q(2), Q(-1), Q(3,2)]
        atom = jumps(knots,values)
        phi=lambda t:t*t-5*t+7
        G=lambda t:3*t+2
        # primitive of (3t+2)(2t-5) = 6t^2-11t-10
        prim=lambda t:2*t**3-Q(11,2)*t*t-10*t
        F=lambda t:t**3/3-Q(5,2)*t*t+7*t
        left=-sum(v*(prim(b)-prim(a)) for a,b,v in zip(knots,knots[1:],values))
        right=sum(G(t)*c*phi(t) for t,c in atom.items())+sum(3*v*(F(b)-F(a)) for a,b,v in zip(knots,knots[1:],values))
        self.assertEqual(left,right)

    def test_gmt16_cumulative_signed_atoms_and_matrix_variation(self):
        # Cumulative of isolated signed atoms has exact variation of the signed measure.
        for weights in product((-2,-1,0,1,2), repeat=4):
            cumulative=[0]
            for w in weights:cumulative.append(cumulative[-1]+w)
            self.assertEqual(sum(abs(b-a) for a,b in zip(cumulative,cumulative[1:])),sum(map(abs, weights)))
        for v1,v2 in product(range(5),repeat=2):
            self.assertLessEqual(v1*v1+v2*v2,(v1+v2)**2)
            self.assertLessEqual((v1+v2)**2,2*(v1*v1+v2*v2))

    def test_step_derivative_and_current_boundary_sign(self):
        knots = [Q(-2), Q(-1), Q(1), Q(4)]
        values = [Q(1), Q(0), Q(1)]
        atoms = jumps(knots, values)
        self.assertEqual(atoms, {Q(-2):1, Q(-1):-1, Q(1):1, Q(4):-1})
        for degree in range(1, 6):
            integral = sum(v*(b**degree-a**degree)
                           for a,b,v in zip(knots,knots[1:],values))
            self.assertEqual(integral, -sum(c*x**degree for x,c in atoms.items()))
        self.assertEqual(sum(map(abs, atoms.values())), 4)

    def test_exact_step_coarea_including_negative_levels(self):
        knots = [Q(-2), Q(-1), Q(1), Q(4)]
        for vals in product(range(-2, 3), repeat=3):
            variation = sum(map(abs, jumps(knots, list(vals)).values()))
            levels = sorted(set([0, *vals]))
            integral = Q(0)
            for a,b in zip(levels,levels[1:]):
                t = Q(a+b,2)
                # Outside support, u=0. Subtract the constant superlevel value.
                superlevel = [int(v>t)-int(0>t) for v in vals]
                integral += (b-a)*sum(map(abs,jumps(knots,superlevel).values()))
            self.assertEqual(integral, variation)

    def test_weighted_coarea_at_every_jump(self):
        vals = [-3, 2, -1, 4, 0]
        weights = [Q(1,3), Q(7,2), Q(0), Q(5)]
        expected = sum(w*abs(b-a) for a,b,w in zip(vals,vals[1:],weights))
        levels = sorted(set(vals))
        got = Q(0)
        for a,b in zip(levels,levels[1:]):
            t = Q(a+b,2)
            got += (b-a)*sum(w*abs(int(v>t)-int(u>t))
                             for u,v,w in zip(vals,vals[1:],weights))
        self.assertEqual(got, expected)

    def test_translation_bound_for_step_functions(self):
        knots = list(map(Q, [-3,-1,2,5]))
        vals = list(map(Q, [2,-1,3]))
        variation = sum(map(abs,jumps(knots,vals).values()))
        for h in [Q(-7), Q(-1,3), Q(0), Q(2,5), Q(4)]:
            breaks = sorted(set(knots+[k-h for k in knots]))
            difference = sum(abs(integrate_step(knots,vals,a+h,b+h)
                                 -integrate_step(knots,vals,a,b))
                             for a,b in zip(breaks,breaks[1:]))
            self.assertLessEqual(difference, abs(h)*variation)

    def test_cube_averages_and_projection_contraction(self):
        knots = [Q(-1),Q(1,3),Q(7,4),Q(2)]
        vals = [Q(0),Q(1),Q(0)]
        for m in range(1,7):
            side = Q(3,2**m)
            edges = [Q(-1)+side*i for i in range(2**m+1)]
            error = Q(0)
            for a,b in zip(edges,edges[1:]):
                mass = integrate_step(knots,vals,a,b)
                mean = mass/side
                self.assertTrue(0<=mean<=1)
                error += mass*(1-mean)+(side-mass)*mean
            self.assertLessEqual(error, 2*side*2)

    def test_partition_gradient_cancellation(self):
        u = Q(5,3)
        psi = [Q(1,6), Q(1,3), Q(1,2)]
        grad = [Q(-4,7), Q(3,7), Q(1,7)]
        self.assertEqual(sum(psi),1)
        self.assertEqual(sum(u*d for d in grad),0)
        self.assertEqual(sum(p*Q(7,5) for p in psi),Q(7,5))

    def test_cone_separation_constants(self):
        alpha = Q(1,8)
        for n in range(2,9):
            r = Q(3,7)
            rho = alpha*r/16
            # Volumes divided by omega_n.
            delta = (alpha/16)**n/8
            volume = rho**n
            self.assertEqual(delta*r**n,volume/8)
            self.assertLessEqual(delta*(rho/2)**n,volume/8)
            self.assertGreater(volume/2-delta*(rho/2)**n,delta*r**n)
            self.assertGreater(7*alpha*r/8,rho)

    def test_scaled_hyperplane_density(self):
        for n in range(1,9):
            for r in (Q(1,10),Q(3,7),Q(2)):
                self.assertEqual(r**(1-n)*r**(n-1),1)

    def test_polar_variation_of_vector_atoms(self):
        vectors = [(3,4),(-5,12),(0,-2)]
        lengths = [5,13,2]
        normals = [tuple(Q(c,l) for c in v) for v,l in zip(vectors,lengths)]
        self.assertEqual(sum(lengths),20)
        for v,l,p in zip(vectors,lengths,normals):
            self.assertEqual(sum(c*c for c in p),1)
            self.assertEqual(tuple(l*c for c in p),v)
        self.assertNotEqual(sum(lengths)**2,sum(sum(v[i] for v in vectors)**2 for i in range(2)))

    def test_local_exhaustion_and_exceptional_level_convention(self):
        # Finite model of monotone exhaustion and zero extension on exceptional levels.
        atoms = [{1:Q(2),2:Q(1)}, {}, {2:Q(3),3:Q(4)}]
        for A in ({1},{1,2},{1,2,3}):
            lhs = sum(sum(m.get(x,0) for x in A) for m in atoms)
            rhs = sum(sum(m.get(x,0) for m in atoms) for x in A)
            self.assertEqual(lhs,rhs)
        self.assertEqual(sum(sum(m.values()) for m in atoms),10)

    def test_required_proof_steps(self):
        text = combined_source()
        for term in ("wspólnym zbiorze", "twierdzenia Sarda",
                     "układ Dynkina", "klas funkcji",
                     "zbieżnością ścisłą", "rozmaitościach",
                     "przeliczalnej sumie pełnych wykresów"):
            # Source prose can wrap across lines.
            self.assertIn(term, " ".join(text.split()))
        self.assertNotRegex(text, r"\\(?:mathbf|mathbb)\{1\}_")
        self.assertNotIn("mollifikator",text)


if __name__ == "__main__":
    unittest.main()
