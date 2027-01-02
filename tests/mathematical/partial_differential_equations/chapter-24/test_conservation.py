"""Finite checks for scalar conservation-law formulae (not proof verification)."""
import math
import unittest

class ConservationChecks(unittest.TestCase):
    def test_rankine_hugoniot(self):
        for a,b in [(1,0),(-2,3),(3,-5)]:
            speed=(a+b)/2
            self.assertAlmostEqual(speed*(b-a),(b*b-a*a)/2)
    def test_burgers_entropy(self):
        for a,b in [(1,0),(2,-3),(-1,-2)]:
            s=(a+b)/2
            e=(b**3-a**3)/3-s*(b*b-a*a)/2
            self.assertAlmostEqual(e,(b-a)**3/12)
            self.assertLess(e,0)
    def test_cubic_chord(self):
        for j in range(101):
            z=-1+2*j/100
            self.assertAlmostEqual(z**3-.75*z+.25,(z+1)*(z-.5)**2)
            self.assertGreaterEqual((z+1)*(z-.5)**2,0)
    def test_nonconvex_fan_minimum(self):
        for xi in (.8,1,1.8,2.9):
            r=math.sqrt(xi/3)
            for j in range(101):
                z=-1+2*j/100
                self.assertAlmostEqual(z**3-xi*z-(r**3-xi*r),(z-r)**2*(z+2*r))
                self.assertGreaterEqual((z-r)**2*(z+2*r),0)
    def test_cubic_jump_entropy(self):
        for i in range(101):
            k=-1+1.5*i/100
            coeff=2*(.75*k-.25-k**3)
            self.assertLessEqual(coeff,1e-12)
    def test_oleinik_rarefaction(self):
        t=1.7
        u=lambda x: min(1,max(0,x/t))
        for x,y in [(-1,.1),(.1,1.5),(1,5),(-2,3)]:
            self.assertLessEqual(u(y)-u(x),(y-x)/t+1e-12)
    def test_positive_part_contraction(self):
        for a,b,c,d in [(3,1,2,4),(-2,-3,1,0),(1,2,4,3)]:
            self.assertAlmostEqual(max(a-b,0)+max(b-a,0),abs(a-b))
            self.assertLessEqual(max(a-b+c-d,0),max(a-b,0)+max(c-d,0))

if __name__=='__main__':
    unittest.main()
