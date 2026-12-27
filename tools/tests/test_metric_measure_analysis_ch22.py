"""Exact finite witness checks for Harnack oscillation and affine example."""
import unittest
from fractions import Fraction as Q
from itertools import product
class AMM22(unittest.TestCase):
    def test_harnack_contraction(self):
        for H in range(1,7):
            for m,a,b,M in product(range(7),repeat=4):
                if m<=a<=b<=M and b-m<=H*(a-m) and M-a<=H*(M-b):
                    self.assertLessEqual((H+1)*(b-a),(H-1)*(M-m))
                    self.assertLessEqual(Q(b-a),Q(H-1,H+1)*(M-m))
    def test_affine_harnack(self):
        for a,b in product(range(1,50),range(-8,9)):
            if a>=6*abs(b):
                self.assertLessEqual(Q(a+abs(b),a-abs(b)),Q(7,5))
    def test_decay_geometric(self):
        theta=Q(2,3)
        for j in range(1,10):
            self.assertLess(theta**j,theta**(j-1))
    def test_clipping(self):
        for a,b in product(range(-4,5),repeat=2):
            clip=lambda t: max(-1,min(t,2))
            self.assertLessEqual(abs(clip(a)-clip(b)),abs(a-b))
if __name__ == '__main__': unittest.main()
