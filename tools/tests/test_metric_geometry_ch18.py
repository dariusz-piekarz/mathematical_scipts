"""Finite witness checks for Gromov--Hausdorff correspondence bounds."""
from itertools import product,combinations
from fractions import Fraction as Q
import unittest

def correspondences(X,Y):
    pairs=list(product(X,Y))
    for k in range(max(len(X),len(Y)),len(pairs)+1):
        for R in combinations(pairs,k):
            if {x for x,y in R}==set(X) and {y for x,y in R}==set(Y):
                yield R

def distortion(R):
    return max(abs(abs(x-a)-abs(y-b)) for (x,y),(a,b) in product(R,repeat=2))

def gh(X,Y):
    return min(map(distortion,correspondences(X,Y)))/2

class MetricGeometryCh18(unittest.TestCase):
    def test_point_and_two_points(self):
        for a,b in product((Q(1),Q(2),Q(5,2)),repeat=2):
            self.assertEqual(gh([0],[0,a]),a/2)
            self.assertEqual(gh([0,a],[0,b]),abs(a-b)/2)
    def test_finite_gh_triangle(self):
        spaces=[tuple(map(Q,x)) for x in ((0,),(0,1),(0,3),(0,1,2),(0,1,4))]
        ds={(a,b):gh(a,b) for a,b in product(spaces,repeat=2)}
        for a,b,c in product(spaces,repeat=3):
            self.assertLessEqual(ds[a,c],ds[a,b]+ds[b,c])
            self.assertGreaterEqual(ds[a,b],abs(max(a)-min(a)-max(b)+min(b))/2)
    def test_interpolated_distortion(self):
        R=((Q(0),Q(0)),(Q(1),Q(0)),(Q(2),Q(3)))
        for s,t in product((Q(0),Q(1,3),Q(2,3),Q(1)),repeat=2):
            actual=max(abs(((1-s)*abs(x-a)+s*abs(y-b))-((1-t)*abs(x-a)+t*abs(y-b)))
                       for (x,y),(a,b) in product(R,repeat=2))
            self.assertEqual(actual,abs(s-t)*distortion(R))
    def test_cross_metric_triangle(self):
        X=[Q(0),Q(2),Q(3)];Y=[Q(0),Q(5)]
        R=((X[0],Y[0]),(X[1],Y[1]),(X[2],Y[1]))
        delta=distortion(R)/2+Q(1,100)
        points=[(0,x) for x in X]+[(1,y) for y in Y]
        def d(p,q):
            i,x=p;j,y=q
            if i==j:return abs(x-y)
            if i==1:return d(q,p)
            return min(abs(x-a)+delta+abs(b-y) for a,b in R)
        for a,b,c in product(points,repeat=3):
            self.assertLessEqual(d(a,c),d(a,b)+d(b,c))

if __name__=='__main__':unittest.main()
