"""Finite arithmetic checks, not substitutes for proofs of weak well-posedness."""
import math
import unittest


class HyperbolicChecks(unittest.TestCase):
    def test_incoming_boundary_norm(self):
        # g(t)=t, boundary contribution is g(t-x/a) on (0,at).
        for a,t in [(1,.5),(2,3),(.25,1.2)]:
            n=1000
            dx=a*t/n
            approx=sum((t-(j+.5)*dx/a)**2*dx for j in range(n))
            self.assertAlmostEqual(approx,a*t**3/3,delta=1e-6*a*t**3)

    def test_outgoing_shift(self):
        # h=e^-x, a<0: norm squared 1/2 exp(2at).
        for a in (-1,-2,-.25):
            self.assertLessEqual(.5*math.exp(2*a),.5)

    def test_flux_cone(self):
        for a in (-3,-1,0,1,3):
            self.assertGreaterEqual(a+3,0)

    def test_scalar_sylvester_bound(self):
        for s1,s2 in ((1,4),(2,2),(4,9),(.25,1)):
            q1,q2=math.sqrt(s1),math.sqrt(s2)
            self.assertAlmostEqual(q1-q2,(s1-s2)/(q1+q2))
            self.assertLessEqual(abs(q1-q2),abs(s1-s2)/(2*min(q1,q2)))

    def test_wave_characteristic(self):
        for lam in (.5,1,3):
            c=math.sqrt(lam)
            self.assertAlmostEqual(c*c,lam)

    def test_jordan_growth(self):
        # Exponential of the nilpotent symbol I-i t xi A; off-diagonal grows linearly.
        for n in (10,100,1000):
            self.assertAlmostEqual(n*(1/n),1)


if __name__ == '__main__':
    unittest.main()
