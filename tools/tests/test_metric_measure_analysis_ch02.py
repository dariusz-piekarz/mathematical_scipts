"""Finite witness checks for doubling, scaling and Ahlfors examples."""
import math
from itertools import product
import unittest
def mass(x,r):
    s=abs(x)
    return 2*s*r if s>=r else s*s+r*r
class AMM02(unittest.TestCase):
    def test_weighted_line(self):
        for x,r in product((-10,-2,-1,-.5,0,.2,1,2,10),(.1,.2,1,3,7)):
            self.assertLessEqual(mass(x,2*r)/mass(x,r),4+1e-12)
        for r in (.1,.5,2,10):
            self.assertAlmostEqual(mass(0,2*r)/mass(0,r),4)
    def test_scale_iteration(self):
        for c,r,R in product((1,2,3,4,8),(.1,.5,1),(1,3,10)):
            self.assertLessEqual(c**math.ceil(math.log2(R/r)),c*(R/r)**math.log2(c)+1e-10)
    def test_exponential_ratio(self):
        for x,r in product((-2,0,1),(.1,.5,1,2,4)):
            self.assertAlmostEqual((2*math.exp(x)*math.sinh(2*r))/(2*math.exp(x)*math.sinh(r)),2*math.cosh(r))
    def test_packing_witness(self):
        # finite uniform grid with counting measure; compare disjoint ball masses
        grid=tuple(range(-40,41));R=8;y=(-7,-3,1,5)
        disj=[{z for z in grid if abs(z-t)<R/4} for t in y]
        V={z for z in grid if abs(z)<2*R}
        self.assertTrue(all(B<=V for B in disj))
        self.assertEqual(sum(map(len,disj)),len(set.union(*disj)))
        self.assertLessEqual(sum(map(len,disj)),len(V))
if __name__=='__main__':unittest.main()
