"""Finite witness checks for metric measure constructions."""
import unittest
from itertools import product
class AMM01(unittest.TestCase):
    def test_finite_support_restriction(self):
        points=tuple(range(5));weights=(0,2,0,4,1)
        support={x for x,w in zip(points,weights) if w}
        for mask in range(1<<len(points)):
            A={x for x in points if mask>>x&1}
            self.assertEqual(sum(weights[x] for x in A),sum(weights[x] for x in A&support))
    def test_product_ball(self):
        X=range(5);Y=range(4)
        for x,y,r in product(X,Y,(.5,1.5,3.5)):
            prod=sum((u+1)*(v+1) for u,v in product(X,Y) if max(abs(x-u),abs(y-v))<r)
            a=sum(u+1 for u in X if abs(x-u)<r)
            b=sum(v+1 for v in Y if abs(y-v)<r)
            self.assertEqual(prod,a*b)
    def test_scaling(self):
        for r,a,b in product((.25,1,2),(0.5,2,3),(1,3,7)):
            self.assertAlmostEqual(b*2*(r/a),2*b*r/a)
    def test_pushforward_mass(self):
        weights=(1,3,0,2,5)
        for k in (1,2,3,4):
            bins=[sum(w for x,w in enumerate(weights) if x%k==j) for j in range(k)]
            self.assertEqual(sum(bins),sum(weights))
if __name__=='__main__':unittest.main()
