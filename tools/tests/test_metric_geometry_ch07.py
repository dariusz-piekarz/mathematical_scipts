"""Finite models for Kuratowski embeddings, negative type and distortion."""
from fractions import Fraction as Q
from itertools import product
import math
import unittest

class MetricGeometryCh07(unittest.TestCase):
    def test_kuratowski_on_cycle(self):
        D=lambda i,j:min((i-j)%7,(j-i)%7)
        for o in range(7):
            K=lambda i:tuple(D(i,a)-D(o,a) for a in range(7))
            for i,j in product(range(7),repeat=2):
                self.assertEqual(max(abs(x-y) for x,y in zip(K(i),K(j))),D(i,j))
            self.assertEqual(K(o),(0,)*7)

    def test_kuratowski_three_points(self):
        x=[0,1,3]
        f=[tuple(abs(a-b)-abs(1-b) for b in x) for a in x]
        self.assertEqual(f,[(-1,1,1),(0,0,0),(2,2,-2)])

    def test_centered_kernel_quadratic_form(self):
        xs=[(0,0),(1,3),(-2,1),(2,2)]
        d2=lambda x,y:sum((a-b)**2 for a,b in zip(x,y))
        for c in product(range(-2,3),repeat=3):
            c0=(-sum(c),)+c
            q=sum(c0[i]*c0[j]*d2(xs[i],xs[j]) for i,j in product(range(4),repeat=2))
            gram=sum(c[i-1]*c[j-1]*Q(d2(xs[i],xs[0])+d2(xs[j],xs[0])-d2(xs[i],xs[j]),2) for i,j in product(range(1,4),repeat=2))
            self.assertEqual(q,-2*gram)
            self.assertGreaterEqual(gram,0)

    def test_cycle_is_not_negative_type(self):
        D=lambda i,j:min((i-j)%4,(j-i)%4)
        c=(1,-1,1,-1)
        self.assertEqual(sum(c[i]*c[j]*D(i,j)**2 for i,j in product(range(4),repeat=2)),8)
        xs=[(0,0),(1,0),(1,1),(0,1)]
        ratios=[math.dist(xs[i],xs[j])/D(i,j) for i in range(4) for j in range(i)]
        self.assertAlmostEqual(max(ratios)/min(ratios),math.sqrt(2))

    def test_gaussian_kernel(self):
        xs=[(-1,0),(0,0),(1,0),(0,1)]
        for t in (0.01,0.2,1,5):
            for c in product(range(-1,2),repeat=4):
                z=sum(c[i]*c[j]*math.exp(-t*math.dist(xs[i],xs[j])**2) for i,j in product(range(4),repeat=2))
                self.assertGreaterEqual(z,-1e-12)

    def test_parallelogram_polarization(self):
        def B(x,y):
            return sum(Q((a+b)**2-(a-b)**2,4) for a,b in zip(x,y))
        pts=list(product(range(-2,3),repeat=2))
        for x,y in product(pts,repeat=2):
            self.assertEqual(B(x,y),sum(a*b for a,b in zip(x,y)))
            self.assertEqual(B(x,x),sum(a*a for a in x))

if __name__=='__main__': unittest.main()
