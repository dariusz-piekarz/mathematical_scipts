"""Exact finite witness checks of the energy and norm estimates."""
import unittest
from itertools import product
from fractions import Fraction as Q
class AMM20(unittest.TestCase):
    def test_convex_energy(self):
        for a,b in product(range(-4,5),repeat=2):
            for t in (Q(1,4),Q(1,2),Q(3,4)):
                for p in (2,3,4):
                    self.assertLessEqual(abs(t*a+(1-t)*b)**p,t*abs(a)**p+(1-t)*abs(b)**p)
    def test_dirichlet_interval(self):
        for n in (2,3,4):
            for v in product(range(-2,3),repeat=n):
                q=sum(v)
                self.assertGreaterEqual(n*sum(x*x for x in v),q*q)
    def test_zero_boundary_poincare(self):
        for v in product(range(-2,3),repeat=4):
            a=tuple(v)+(0,0)
            m=Q(sum(a),len(a))
            self.assertLessEqual(2*m*m,sum((x-m)**2 for x in a))
    def test_truncation_gradient(self):
        T=lambda x:max(-1,min(2,x))
        for a,b in product(range(-4,5),repeat=2):
            self.assertLessEqual(abs(T(a)-T(b)),abs(a-b))
if __name__ == '__main__': unittest.main()
