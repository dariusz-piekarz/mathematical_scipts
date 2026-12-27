"""Finite witness checks of cutoff, tail, and exceptional sets."""
import unittest
from itertools import product
class AMM11(unittest.TestCase):
    def test_spatial_cutoff(self):
        for R in (1,2,7):
            phi=lambda x:max(0,min(1,2-abs(x)/R))
            for x,y in product((-20,-5,0,.5,1,2,3,7,20),repeat=2):
                self.assertLessEqual(abs(phi(x)-phi(y)),abs(x-y)/R+1e-12)
    def test_value_clipping(self):
        for M in (1,2,5):
            T=lambda x:max(-M,min(M,x))
            for x in range(-10,11):
                self.assertLessEqual(abs(x-T(x)),abs(x)*int(abs(x)>M))
    def test_exception_energy(self):
        for m in range(1,10):
            self.assertLessEqual(sum(2**j*2**(-2*j) for j in range(m,60)),2**(1-m))
    def test_maximal_tail_bound_finite(self):
        f=[1,4,0,9,2,10];X=range(len(f))
        M=lambda z:[max(sum(z[y] for y in X if abs(x-y)<=r)/sum(abs(x-y)<=r for y in X) for r in X)for x in X]
        for t in (1,2,6,12,25):
            tail=[v if v>t/2 else 0 for v in f]
            self.assertLessEqual(t*sum(v>t for v in M(f)),54*sum(tail))
if __name__=='__main__':unittest.main()
