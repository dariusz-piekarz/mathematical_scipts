"""Finite regressions of formulas and estimates, without replacing proofs."""
import math
import unittest

class Obstacle(unittest.TestCase):
    def test_strong_monotone_contraction(self):
        for m,L in [(1,1),(1,3),(.25,2)]:
            t=m/L**2
            self.assertTrue(0 <= 1-2*t*m+t*t*L*L < 1)
    def test_explicit_contact(self):
        a=1/3; m=32/27
        self.assertAlmostEqual((1-a*a)**2,m*(1-a))
        self.assertAlmostEqual(4*a*(1-a*a),m)
        for x in (.4,.6,.8,1):
            self.assertAlmostEqual(m*(1-x)-(1-x*x)**2,(1-x)*(3*x-1)**2*(3*x+5)/27)
    def test_mass(self):
        self.assertAlmostEqual(2*(4/3-4/27),64/27)
    def test_two_obstacle_penalty(self):
        for x in (-2,-1,0,1,2):
            lo,hi=-1,1
            a=max(lo-x,0);b=max(x-hi,0)
            self.assertEqual(a*b,0)
    def test_penalty_energy(self):
        for h in (0,1,3):
            for mu in (0,.5,1,4):
                self.assertLessEqual(h*mu-mu*mu,h*h/4+1e-12)
    def test_quadratic_candidates(self):
        c=3.;q=(1.,2.,0.)
        self.assertAlmostEqual(sum(q),c)
        for x in (-2,-1,1,2):
            eps=1e-3
            f=lambda v:c*max(v,0)**2/2
            self.assertAlmostEqual((f(x+eps)-2*f(x)+f(x-eps))/eps**2,c if x>0 else 0,places=7)
    def test_hole_radius(self):
        for c,L,d in ((1,1,2),(.1,10,3),(100,1,1)):
            th=min(.25,c/(128*d*(L+1)))
            self.assertGreaterEqual(c/(64*d)-L*th,c/(128*d))
    def test_discrete_contact(self):
        for n in (3,6,12,30):
            xs=[-1+2*i/n for i in range(n+1)]
            U=[(1-x*x)**2 if abs(x)<=1/3 else 32/27*(1-abs(x)) for x in xs]
            for i in range(1,n):
                psi=(1-xs[i]**2)**2
                self.assertGreaterEqual(U[i]-psi,-1e-12)
                R=2*U[i]-U[i-1]-U[i+1]
                self.assertGreaterEqual(R,-1e-12)
                self.assertAlmostEqual(R*(U[i]-psi),0)
if __name__=='__main__': unittest.main()
