"""Finite regressions of NS estimates and formulas, not proof substitutes."""
import math
import unittest

class NavierStokesChecks(unittest.TestCase):
    def test_serrin_exponents(self):
        for p in (3.1,4,6,12,100):
            q=2*p/(p-3)
            r=2*p/(p-2)
            a=3/p
            self.assertAlmostEqual(2/q+3/p,1)
            self.assertAlmostEqual(1/r,(1-a)/2+a/6)
            self.assertAlmostEqual(1/p+1/r,1/2)
    def test_serrin_time_duality(self):
        for p in (3.5,4,5,8,100):
            q=2*p/(p-3); s=2*p/3
            self.assertAlmostEqual(1/q+1/s,1/2)
    def test_fejer(self):
        for n in (1,5,20):
            def w(k):return max(0,1-abs(k)/(n+1))
            self.assertEqual(w(0),1)
            for k in range(-n-2,n+3):
                self.assertEqual(w(k),w(-k))
                self.assertTrue(0<=w(k)<=1)
    def test_h1_ode(self):
        for nu in (.1,1,2):
            c=3; y0=.4
            t=nu**3/(4*c*y0*y0)
            y=y0/(1-2*c*t*y0*y0/nu**3)**.5
            self.assertLess(y,2*y0)
    def test_small_data(self):
        for nu in (.2,1,3):
            c=2
            y=.5*nu**2/c**.5
            self.assertLessEqual(c*nu**-3*y**3,.25*nu*y+1e-12)
    def test_taylor_green(self):
        for x,y in ((0,0),(.1,.2),(1,2),(2,3)):
            u=math.sin(x)*math.cos(y);v=-math.cos(x)*math.sin(y)
            ux=math.cos(x)*math.cos(y);uy=-math.sin(x)*math.sin(y)
            vx=math.sin(x)*math.sin(y);vy=-ux
            self.assertAlmostEqual(ux+vy,0)
            self.assertAlmostEqual(u*ux+v*uy,.5*math.sin(2*x))
            self.assertAlmostEqual(u*vx+v*vy,.5*math.sin(2*y))
    def test_shinbrot_interpolation(self):
        for p in (4,5,8,16):
            a=p/(2*(p-2));q=2*p/(p-2)
            self.assertAlmostEqual((1-a)/2+a/p,1/4)
            self.assertAlmostEqual(a/q,1/4)
    def test_divergence_primitive(self):
        # f=(2x-1)*g(y), zero x integral; primitive vanishes at both ends.
        for x in (.1,.4,.9):
            h=1e-6
            F=lambda z:z*z-z
            self.assertAlmostEqual((F(x+h)-F(x-h))/(2*h),2*x-1,places=7)
            self.assertEqual(F(0),F(1))

if __name__=='__main__': unittest.main()
