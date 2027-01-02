"""Finite regressions for p-Laplacian and monotonicity formulae."""
import math
import unittest

def a(p,x):
    return math.copysign(abs(x)**(p-1),x) if x else 0.

class MonotoneChecks(unittest.TestCase):
    def test_strong_monotonicity(self):
        for p in (2,3,4,8):
            c=2**(2-p)/(p-1)
            for x,y in ((1,-2),(.01,.02),(-1,-.8),(3,0)):
                self.assertGreaterEqual((a(p,x)-a(p,y))*(x-y)+1e-14,c*abs(x-y)**p)
    def test_subquadratic_monotonicity(self):
        for p in (1.1,1.3,1.9):
            for x,y in ((1,-2),(.01,.02),(-1,-.8),(3,0)):
                self.assertGreaterEqual((a(p,x)-a(p,y))*(x-y)+1e-14,(p-1)*(abs(x)+abs(y))**(p-2)*(x-y)**2)
    def test_flux_continuity(self):
        for p in (1.1,1.5,2.1,4,6):
            for x,y in ((1,-2),(.01,.02),(-1,-.8),(3,0)):
                c=(p-1)*(abs(x)+abs(y))**(p-2)*abs(x-y) if p>2 else 2**(2-p)/(p-1)*abs(x-y)**(p-1)
                self.assertLessEqual(abs(a(p,x)-a(p,y)),c+1e-12)
    def test_pic_one_young(self):
        for p in (1.2,2,4,8):
            for x,y in ((1,2),(.2,3),(3,.1),(1,1)):
                self.assertLessEqual(p*x**(p-1)*y-(p-1)*x**p,y**p+1e-12)
    def test_torsion(self):
        for p in (1.3,2,4):
            for d in (1,2,5):
                for x in (.1,.5,1.1):
                    grad=-d**(-1/(p-1))*x**(1/(p-1))
                    self.assertAlmostEqual(a(p,grad),-x/d)
    def test_eigen_scaling(self):
        for d in (1,2,5):
            for p in (1.5,2,4):
                for r in (.3,2):
                    self.assertAlmostEqual(r**(d-p)/r**d,r**(-p))
    def test_discrete_flux_symmetry(self):
        for p in (1.5,2,4):
            for n in (2,10,30):
                h=1/n
                slopes=[a(1+1/(p-1),.5-(j+.5)*h) for j in range(n)]
                self.assertAlmostEqual(sum(slopes)*h,0)
    def test_hidden_convexity(self):
        for p in (1.2,2,4):
            for theta,x,y in ((.1,3,-2),(.5,1,1),(.9,-2,7)):
                self.assertLessEqual(abs(theta*x+(1-theta)*y)**p,theta*abs(x)**p+(1-theta)*abs(y)**p+1e-12)
if __name__=='__main__': unittest.main()
