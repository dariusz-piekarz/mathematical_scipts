"""Finite models for projections, centers, and barycenters."""
from fractions import Fraction as Q
from itertools import product
import math
import unittest

class MetricGeometryCh06(unittest.TestCase):
    def test_projection_max_norm(self):
        for i in range(-20,21):
            x=Q(i,10)
            self.assertEqual(max(abs(x),1)==1, -1<=x<=1)

    def test_projection_nonattainment_model(self):
        norms=[1+Q(1,n) for n in range(1,101)]
        self.assertTrue(all(x>1 for x in norms))
        self.assertEqual(min(norms),Q(101,100))
        self.assertTrue(all(a*a+b*b>2 for i,a in enumerate(norms) for b in norms[i+1:]))

    def test_radius_lipschitz_and_bounds(self):
        data=[Q(-2),Q(1),Q(5)]
        r=lambda x:max(abs(x-a) for a in data)
        grid=[Q(k,4) for k in range(-16,29)]
        d=max(data)-min(data)
        self.assertEqual(min(map(r,grid)),d/2)
        for x,y in product(grid,repeat=2):
            self.assertLessEqual(abs(r(x)-r(y)),abs(x-y))

    def test_two_point_energy_identity(self):
        for i,j,k in product(range(11),repeat=3):
            p,q,t=Q(i,4),Q(j,4),Q(k,10)
            self.assertEqual((1-t)*p*p+t*q*q,t*(1-t)*(p+q)**2+((1-t)*p-t*q)**2)
        for k in range(1,10):
            t=Q(k,10)
            self.assertEqual((1-t)*(2*t)**2+t*(2-2*t)**2,4*t*(1-t))

    def test_hilbert_variance(self):
        pts=[(Q(0),Q(1)),(Q(2),Q(-1)),(Q(7),Q(3))]
        weights=[Q(1,6),Q(1,2),Q(1,3)]
        b=tuple(sum(w*p[j] for w,p in zip(weights,pts)) for j in range(2))
        d2=lambda x,y:sum((u-v)**2 for u,v in zip(x,y))
        for x in product(range(-4,7),repeat=2):
            lhs=sum(w*d2(x,a) for w,a in zip(weights,pts))
            rhs=d2(x,b)+sum(w*d2(b,a) for w,a in zip(weights,pts))
            self.assertEqual(lhs,rhs)

    def test_barycenter_linf_set(self):
        for i,j in product(range(-6,7),repeat=2):
            x,y=Q(i,3),Q(j,3)
            f=(max(abs(x+1),abs(y))**2+max(abs(x-1),abs(y))**2)/2
            self.assertGreaterEqual(f,1)
            self.assertEqual(f==1,x==0 and abs(y)<=1)

    def test_three_centers_distinct(self):
        a=(0,2,10)
        xs=[Q(k,10) for k in range(-10,111)]
        self.assertEqual(min(xs,key=lambda x:max(abs(x-y) for y in a)),5)
        self.assertEqual(min(xs,key=lambda x:sum((x-y)**2 for y in a)),4)
        self.assertEqual(min(xs,key=lambda x:sum(abs(x-y) for y in a)),2)

if __name__=='__main__': unittest.main()
