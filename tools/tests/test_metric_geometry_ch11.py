"""Finite models and structural contracts; actual proofs are in GMET-11."""
from fractions import Fraction as Q
from itertools import product
import unittest, math, re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
SOURCE=next((ROOT/"chapters/pl/metric_geometry").glob("11-*.tex"))

def circle(x,y,L):
    delta=abs(x-y)%L
    return min(delta,L-delta)

class MetricGeometryCh11(unittest.TestCase):
    def test_circle_triangle_and_invariance(self):
        L=Q(5)
        points=[Q(i,4) for i in range(-10,22)]
        for x,y,z in product(points[::3],repeat=3):
            self.assertLessEqual(circle(x,z,L),circle(x,y,L)+circle(y,z,L))
            self.assertEqual(circle(x+2*L,y-3*L,L),circle(x,y,L))

    def test_evenly_covered_cat_balls(self):
        L=Q(5);r=L/5
        xs=[Q(i,10) for i in range(-9,10)]
        for x,y in product(xs,repeat=2):
            self.assertLess(abs(x),r);self.assertLess(abs(y),r)
            self.assertEqual(circle(x,y,L),abs(x-y))

    def test_lifted_antipodal_geodesics(self):
        L=Q(2)
        for s,t in product([Q(i,20) for i in range(21)],repeat=2):
            for sign in (-1,1):
                self.assertEqual(circle(sign*s,sign*t,L),abs(s-t))
        self.assertEqual(circle(-L/2,L/2,L),0)
        self.assertEqual(abs(-L/2-L/2),L)

    def test_refined_lift_length(self):
        L=Q(2)
        for turns in range(-3,4):
            end=Q(1,3)+turns*L
            steps=64
            xs=[end*Q(i,steps) for i in range(steps+1)]
            self.assertLess(abs(end)/steps,L/2)
            self.assertEqual(sum(circle(a,b,L) for a,b in zip(xs,xs[1:])),abs(end))

    def test_weighted_midpoint_contraction(self):
        for N in range(2,80):
            w=[i*(N-i) for i in range(N+1)]
            for i in range(1,N):
                self.assertEqual(Q(w[i-1]+w[i+1],2),w[i]-1)
            q=max(Q(w[i]-1,w[i]) for i in range(1,N))
            self.assertLess(q,1)

    def test_discrete_convexity_and_length(self):
        # Endpoint deformation of evenly subdivided Euclidean geodesics.
        for N in range(2,20):
            for x,y in product(range(-4,5),repeat=2):
                a=[Q(i*x,N) for i in range(N+1)]
                b=[Q(i*y,N) for i in range(N+1)]
                for i in range(1,N):
                    self.assertEqual(a[i],(a[i-1]+a[i+1])/2)
                    self.assertLessEqual(abs(a[i]-b[i]),Q(i,N)*abs(x-y))
                self.assertLessEqual(abs(abs(x)-abs(y)),N*abs(a[1]-b[1]))

    def test_hyperbolic_squared_distance_convexity(self):
        for lam in (.25,1,2):
            for v in (.01,.1,1,2,4):
                for a in (-1,-.8,0,.8,1):
                    self.assertGreaterEqual(2*a*a+2*lam*v/math.tanh(lam*v)*(1-a*a),2-1e-12)

    def test_model_folding_circle_order(self):
        # Symmetric Euclidean model P=(0,5/2), X=(-3,0), Y=(3,0).
        # The chosen h is smaller than the original height yet satisfies SSS.
        h=1.; c=6.25-h*h
        A=2.44; B=6-2*(c/5)*1.2; C=(c/5)**2
        x=(-B+math.sqrt(B*B-4*A*C))/(2*A)
        y=c/5-1.2*x
        self.assertAlmostEqual(math.hypot(x,y-2.5),h)
        self.assertAlmostEqual(math.hypot(x+3,y),3)
        self.assertLess(x,0)
        self.assertGreater(y,0)
        self.assertLessEqual(math.atan2(y,x+3),math.atan2(2.5,3))

    def test_adjacent_angle_sign(self):
        # Equilateral sides of two Euclidean model pieces.
        for a,b,h0 in product(range(1,5),repeat=3):
            c2=a*a+h0*h0;e2=b*b+h0*h0
            for step in (Q(1,10),Q(1),Q(3)):
                h=h0+step
                cos_sum=Q(h*h+a*a-c2,2*h*a)+Q(h*h+b*b-e2,2*h*b)
                self.assertGreater(cos_sum,0)

    def test_grid_inheritance_structure(self):
        s=SOURCE.read_text()
        for label in ('gmet:lem:deform-local-geodesic',
                      'gmet:thm:local-cat0-global-geodesics',
                      'gmet:lem:model-folding',
                      'gmet:lem:thin-triangle-inheritance',
                      'gmet:lem:patchwork-globalization'):
            self.assertIn(r"\label{"+label+"}",s)
        main=re.search(re.escape(r"\label{gmet:thm:metric-cartan-hadamard}")+r".*?"+re.escape(r"\end{twierdzenie}")+r"\s*"+re.escape(r"\begin{proof}"),s,re.S)
        self.assertIsNotNone(main)
        self.assertNotIn("Zakres dowodu twierdzenia globalizacyjnego",s)
        self.assertNotIn("Do drugiej kontroli geometrycznej",s)

if __name__=='__main__':unittest.main()
