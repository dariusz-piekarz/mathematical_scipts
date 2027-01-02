"""Source regressions and exact finite-dimensional models for chapter 28."""
from fractions import Fraction as Q
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[2]
SOURCES = tuple(sorted((ROOT / "chapters/pl/geometric_measure_theory").glob("0[89]-*.tex"))) + tuple(sorted((ROOT / "chapters/pl/geometric_measure_theory").glob("1[01]-*.tex")))
NEW_LABELS = {
    "ch:gmt08-rademacher", "ch:gmt09-whitney", "thm:gmt08-mcshane",
    "thm:gmt08-kirszbraun", "ex:gmt08-mcshane", "cor:gmt08-borel-derivative",
    "thm:gmt08-bilipschitz-pieces", "cor:gmt08-bilipschitz-chain",
    "lem:gmt09-ap-limit-density-one",
    "thm:gmt10-linear-area", "thm:gmt10-area-lipschitz",
    "cor:gmt10-area-injective", "thm:gmt10-manifold-area", "cor:gmt10-integrable-area", "ch:gmt11-coarea", "thm:gmt11-coarea-lipschitz", "cor:gmt11-local-coarea",
    "thm:gmt11-pushforward-regular", "thm:gmt11-manifold-lipschitz",
    "cor:gmt11-slicing-bound", "cor:gmt11-fibre-induced-hausdorff",
}
def combined_source():
    return "\n".join(p.read_text(encoding="utf-8") for p in SOURCES)


def transpose(a):
    return list(map(list, zip(*a)))

def mul(a, b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]

def det(a):
    if not a:
        return Q(1)
    return sum((-1)**j * a[0][j] * det([row[:j]+row[j+1:] for row in a[1:]]) for j in range(len(a)))

def inverse(a):
    n = len(a)
    d = det(a)
    return [[Q((-1)**(i+j)*det([row[:i]+row[i+1:] for k,row in enumerate(a) if k!=j]), d) for j in range(n)] for i in range(n)]

EXPECTED_LABELS = ["ch:area-coarea-28","def:k-jacobian-28","def:multiplicity-28","lem:graph-hausdorff-28","thm:graph-area-28","thm:immersion-area-28","eq:area-immersion-28","def:normal-jacobian-28","lem:linear-coarea-28","thm:coarea-submersion-28","eq:coarea-smooth-28","cor:coarea-level-28","thm:pushforward-coarea-28","sec:rademacher-28","def:frechet-rademacher-28","lem:rademacher-line-28","lem:rademacher-direction-28","thm:rademacher-28","lem:whitney-c1-28","eq:whitney-condition-28","lem:lusin-whitney-28","lem:critical-area-null-28","lem:null-fibres-lipschitz-28","lem:critical-coarea-null-28","thm:lipschitz-area-coarea-28","lem:c1-general-area-28","thm:coarea-manifolds-28","eq:coarea-manifolds-28","cor:riemann-hausdorff-28"]

class Chapter28(unittest.TestCase):
    def test_stable_labels(self):
        labels = re.findall(r"\\label\{([^}]+)\}", combined_source())
        self.assertEqual(len(labels), len(set(labels)))
        jets = {'thm:dzety-affine', 'def:dzety-holonomic', 'ex:dzety-approx', 'def:dzety-klasa', 'def:dzety-bundle', 'lem:dzety-mapy', 'ch:dzety', 'thm:dzety-rademacher', 'def:dzety-symbol', 'thm:dzety-lusin-higher', 'thm:dzety-contact', 'def:dzety-algebra', 'lem:dzety-glue', 'def:dzety-kielek', 'cor:dzety-lusin-lipschitz', 'def:dzety-whitney-field', 'lem:dzety-ap-meas', 'ex:dzety-dualne', 'thm:dzety-whitney-lusin', 'thm:dzety-whitney-extension', 'lem:dzety-approx-unique', 'thm:dzety-algebra', 'def:dzety-pde', 'def:dzety-ap-limit', 'def:dzety-approx-jet', 'thm:dzety-sobolev', 'ex:dzety-taylor', 'rem:dzety-hess', 'lem:dzety-whitney-cubes'}
        self.assertEqual(set(labels), set(EXPECTED_LABELS) | NEW_LABELS | jets)
        self.assertEqual([p.name[:2] for p in SOURCES], ["08", "09", "10", "11"])
        self.assertIn(r"\label{thm:rademacher-28}", SOURCES[0].read_text())
        self.assertIn(r"\label{lem:whitney-c1-28}", SOURCES[1].read_text())
        self.assertIn(r"\label{thm:gmt10-area-lipschitz}", SOURCES[2].read_text())
        self.assertIn(r"\label{thm:lipschitz-area-coarea-28}", SOURCES[3].read_text())
        self.assertIn(r"\label{thm:gmt11-coarea-lipschitz}", SOURCES[3].read_text())

    def test_mcshane_extremal_extensions(self):
        points = [Q(-3), Q(-1), Q(2)]
        values = {a: abs(a) for a in points}
        grid = [Q(i, 8) for i in range(-48,49)]
        lo = lambda x: max(values[a]-abs(x-a) for a in points)
        hi = lambda x: min(values[a]+abs(x-a) for a in points)
        for a in points:
            self.assertEqual(lo(a), values[a])
            self.assertEqual(hi(a), values[a])
        for x in grid:
            self.assertLessEqual(lo(x), abs(x))
            self.assertLessEqual(abs(x), hi(x))
            for y in grid:
                self.assertLessEqual(abs(lo(x)-lo(y)), abs(x-y))
                self.assertLessEqual(abs(hi(x)-hi(y)), abs(x-y))

    def test_regular_piece_lower_bound(self):
        # A=(2,0)^T, residual bound b/2=1; check lower bound and injection
        # on exact rational scalar increments with a two-dimensional residual.
        for h in [Q(i,8) for i in range(-16,17) if i]:
            for u, v in [(Q(1),Q(0)),(Q(-1),Q(0)),(Q(3,5),Q(4,5)),(Q(-3,5),Q(-4,5))]:
                self.assertLessEqual(u*u+v*v, 1)
                self.assertGreaterEqual(((2+u)*h)**2+(v*h)**2,h*h)

    def test_gram_reparametrization(self):
        a = [[1,2],[2,1],[0,3]]
        p = [[2,1],[1,3]]
        ap = mul(a,p)
        self.assertEqual(det(mul(transpose(ap),ap)), det(mul(transpose(a),a))*det(p)**2)

    def test_normal_jacobian_schur(self):
        # Positive definite, non-block-diagonal metric with a two-dimensional fibre.
        a = [[2,1,0,1],[0,2,1,0],[0,0,3,1],[0,0,0,2]]
        b = mul(transpose(a),a)
        h = [[5,1],[1,3]]
        l = [[1,0,0,0],[0,1,0,0]]
        c = [row[2:] for row in b[2:]]
        adj = mul(mul(inverse(b),transpose(l)),h)
        self.assertEqual(det(mul(l,adj))*det(b),det(h)*det(c))

    def test_equal_dimension_empty_fibre_block(self):
        b = [[4,1],[1,3]]
        h = [[2,1],[1,5]]
        self.assertEqual(det(mul(inverse(b),h))*det(b),det(h)*det([]))

    def test_rank_deficient_gram(self):
        a = [[1,2],[2,4],[3,6]]
        self.assertEqual(det(mul(transpose(a),a)),0)

    def test_critical_fibre_scaling(self):
        # Number of cubes times fibre cost times target volume bound.
        for n in range(1,7):
            for m in range(1,n+1):
                r, eta = Q(1,16),Q(1,9)
                self.assertEqual(r**(-n)*r**(n-m)*eta*r**m,eta)

    def test_whitney_dyadic_intervals(self):
        # Exact one-dimensional model of the maximal-cube construction
        # for K={0}; use rational arithmetic, including grid boundaries.
        def dist(a, b):
            return Q(0) if a <= 0 <= b else min(abs(a), abs(b))

        def containing(x, side):
            k = x // side
            return k * side, (k + 1) * side

        cubes = set()
        for x in (Q(1,128), Q(-1,128), Q(1,3), Q(-3,2), Q(16), Q(-32)):
            side = Q(1, 2**18)
            a, b = containing(x, side)
            self.assertGreaterEqual(dist(a,b), 20*side)
            while True:
                aa, bb = containing(x, 2*side)
                if dist(aa,bb) < 40*side:
                    break
                a,b = aa,bb
                side *= 2
            self.assertTrue(a <= x <= b)
            self.assertLess(dist(a,b),42*side)
            centre = (a+b)/2
            left, right = centre-Q(9,16)*side, centre+Q(9,16)*side
            self.assertGreaterEqual(dist(left,right),19*side)
            self.assertLessEqual(max(abs(left),abs(right)),44*side)
            cubes.add((a,b))
        for a,b in cubes:
            for c,d in cubes:
                if (a,b) != (c,d):
                    self.assertGreaterEqual(max(a,c),min(b,d))

    def test_whitney_affine_reproduction(self):
        # Exact affine data at distinct anchors, arbitrary partition
        # values and derivatives satisfying the two partition identities.
        a, slope = Q(7,3), Q(-5,4)
        x = Q(2,7)
        anchors = [Q(-3), Q(1,2), Q(4)]
        weights = [Q(1,5), Q(3,10), Q(1,2)]
        derivatives = [Q(2,3), Q(-1,4), Q(-5,12)]
        self.assertEqual(sum(weights),1)
        self.assertEqual(sum(derivatives),0)
        p = [a+slope*t+slope*(x-t) for t in anchors]
        self.assertEqual(sum(w*v for w,v in zip(weights,p)),a+slope*x)
        self.assertEqual(sum(weights)*slope+sum(w*v for w,v in zip(derivatives,p)),slope)

    def test_fold_area_multiplicity(self):
        # F(t,z)=(t^2,z) on (-1,2)x(0,h), exact integrals by antiderivatives.
        for h in (Q(1,3),Q(1),Q(7,4)):
            total=h*(Q(1)**2+Q(2)**2)
            weighted=h*(2*(Q(1)-Q(0))+(Q(4)-Q(1)))
            self.assertEqual(total,weighted)
            self.assertEqual(total-4*h,h)
        # A rank-deficient map with positive-domain volume has zero k-Jacobian.
        self.assertEqual(det(mul(transpose([[1,2],[2,4],[0,0]]),[[1,2],[2,4],[0,0]])),0)

    def test_coarea_metric_comparison_exact(self):
        # Bounds for constant diagonal metrics are exact rational models of the localization.
        for n in range(1,6):
            for m in range(1,n+1):
                eps=Q(1,10)
                lo,hi=1-eps,1+eps
                for gs in (lo,Q(1),hi):
                    for hs in (lo,Q(1),hi):
                        j=(hs/gs)**m
                        self.assertLessEqual((lo/hi)**m,j)
                        self.assertLessEqual(j,(hi/lo)**m)
                        # normal Jacobian times domain-volume multiplier equals target times fibre volume
                        self.assertEqual(j*gs**n,hs**m*gs**(n-m))

    def test_regular_pushforward_fold(self):
        # q(y)=h/sqrt(y) on (0,1), h/(2sqrt(y)) on (1,4).
        for h in (Q(1,5),Q(1),Q(7,3)):
            self.assertEqual(h*2*(1-0)+h*(2-1),3*h)
        # max(t,0) on (-1,1): continuous part mass 1 and atom mass 1.
        self.assertEqual(Q(1)+Q(1),Q(2))

    def test_linear_coarea_nonorthogonal_fibres(self):
        # A=[2,1], G=[[1/2,-1/2],[0,1]], so AG=[1,0].
        a = [[Q(2),Q(1)]]
        g = [[Q(1,2),Q(-1,2)],[Q(0),Q(1)]]
        self.assertEqual(mul(a,g),[[1,0]])
        z = [[row[1]] for row in g]
        self.assertEqual(det(mul(a,transpose(a)))*det(g)**2,
                         det(mul(transpose(z),z)))

    def test_required_measure_theoretic_steps(self):
        source = combined_source()
        for term in ("zewnętrzną miarę zero", "Nie wymaga ono", "zupełność miary Lebesgue'a", "krzywych opuszczających", "borelowską funkcją"):
            self.assertIn(term,source)

if __name__ == "__main__":
    unittest.main()
