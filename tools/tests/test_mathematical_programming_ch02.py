"""Exact rational tests supporting PRMO-02 examples and certificates."""
from fractions import Fraction as F
import unittest

class OptimalityCertificates(unittest.TestCase):
    def test_quadratic_gap_decomposition(self):
        cases=0
        for a in range(-10,21):
            x=F(a,5)
            for b in range(-10,21):
                y=F(b,5)
                if x+2*y<3:
                    continue
                f=(x*x+2*y*y)/2
                for c in range(16):
                    lam=F(c,5)
                    g=3*lam-F(3,2)*lam*lam
                    comp=lam*(x+2*y-3)
                    station=((x-lam)**2+2*(y-lam)**2)/2
                    self.assertGreaterEqual(comp,0)
                    self.assertGreaterEqual(station,0)
                    self.assertEqual(f-g,comp+station)
                    self.assertLessEqual(g,F(3,2))
                    self.assertGreaterEqual(f,F(3,2))
                    cases+=1
        self.assertGreater(cases,1000)

    def test_exact_and_approximate_certificates(self):
        x,y,lam=F(1),F(1),F(1)
        self.assertEqual(x+2*y,3)
        self.assertEqual((x*x+2*y*y)/2,3*lam-F(3,2)*lam*lam)
        y=F(11,10)
        self.assertEqual((x*x+2*y*y)/2,F(171,100))
        self.assertEqual(lam*(x+2*y-3),F(1,5))
        self.assertEqual(((x-lam)**2+2*(y-lam)**2)/2,F(1,100))
        self.assertEqual((x*x+2*y*y)/2-F(3,2),F(21,100))

    def test_slater_failure_dual_nonattainment(self):
        for i in range(1,101):
            lam=F(i,3)
            x=-1/(2*lam)
            self.assertEqual(x+lam*x*x,-1/(4*lam))
            self.assertLess(x+lam*x*x,0)
            self.assertNotEqual(1+2*lam*0,0)
        for i in range(1,101):
            eps=F(1,i)
            lam=1/(4*eps)
            self.assertEqual(0-(-1/(4*lam)),eps)
            self.assertEqual(abs(1+2*lam*0),1)

    def test_infeasibility_and_ray(self):
        for i in range(-100,101):
            x=F(i,7)
            y=F(2*i+1,11)
            self.assertEqual((5-2*x-y)+2*(x-1)+(y-2),1)
        for i in range(101):
            t=F(i,7)
            x,y=1+t,F(0)
            self.assertGreaterEqual(x-y,1)
            self.assertGreaterEqual(x,0)
            self.assertGreaterEqual(y,0)
            self.assertEqual(-x+y,-1-t)
            self.assertGreaterEqual(x+y,1)

    def test_variational_stationarity_not_sufficient(self):
        for i in range(1,101):
            t=F(1,i)
            self.assertLess((-t)**3,0)
            self.assertGreater(t**3,0)

    def test_level_ellipse_tangency(self):
        # Gradient at (1,1) equals the constraint normal (1,2).
        x,y=F(1),F(1)
        self.assertEqual((x,2*y),(1,2))
        self.assertEqual(1**2+2*1**2,3)
        # Equality at a unique point on x+2y=3.
        for i in range(-50,51):
            y=F(i,10); x=3-2*y
            self.assertEqual((x*x+2*y*y)/2-F(3,2),3*(y-1)**2)
            self.assertEqual((x*x+2*y*y)/2==F(3,2),y==1)

if __name__ == '__main__':
    unittest.main()
