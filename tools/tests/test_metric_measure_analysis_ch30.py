"""Finite witness checks of the tangent normalization and scaling models."""
from fractions import Fraction as Q
import math
import unittest

class AMM30(unittest.TestCase):
    def test_ray_normalization(self):
        for N in (2,3,4,7):
            for r in (Q(1,2),Q(1,3),Q(2)):
                a=r**N/N-r**N/(N+1)
                self.assertEqual(a,r**N/(N*(N+1)))
                self.assertEqual(r**N/a,N*(N+1))
    def test_euclidean_normalization(self):
        for k in range(1,8):
            w=math.pi**(k/2)/math.gamma(k/2+1)
            c=(k+1)/w
            self.assertAlmostEqual(c*w/(k+1),1)
    def test_busemann_model(self):
        for z,s in ((3,2),(4,-3),(0,5)):
            for t in (10,100,10000):
                b=t-math.hypot(z,s-t)
                bn=t-math.hypot(z,s+t)
                self.assertLessEqual(b+bn,1e-10)
            self.assertAlmostEqual(b,s,delta=.01)
    def test_energy_rescale(self):
        for b in (Q(2),Q(1,3)):
            for c in (Q(1,2),Q(3)):
                for slope in (Q(0),Q(3,4),Q(5)):
                    self.assertEqual(c*(slope/b)**2/2,c/b**2*slope**2/2)
    def test_reduced_volume_coefficient(self):
        for N in (2,3,7):
            for K in (0,-1,-4):
                for r in (.1,.8,4.0):
                    for t in (.1,.5,.9):
                        a=math.sqrt(-K/N)*r
                        sigma=t if a==0 else math.sinh(t*a)/math.sinh(a)
                        self.assertGreaterEqual(sigma+1e-12,t*math.exp(-a))
    def test_fisher_heat_tail_exponent(self):
        for T in (Q(1,2),Q(1),Q(3)):
            for gap in (Q(1),Q(3),Q(7)):
                a=gap/(4*T)
                self.assertEqual(4*a*a*T-2*a*gap,-gap*gap/(4*T))
    def test_flow_cost_identity(self):
        for x,y,t in ((Q(3),Q(1),Q(-2)),(Q(0),Q(4),Q(5))):
            horizontal=Q(7,3)
            self.assertEqual(horizontal**2+(x+t-y)**2,
                         horizontal**2+(x-y)**2+2*t*(x-y)+t*t)
    def test_dimension_reduction_optimization(self):
        for M in (2,3,5,8):
            for a,b,t in ((.5,3.,.2),(2.,.3,.7),(1.,1.,.5)):
                alpha=a**(-1/(M-1))
                beta=b**(-1/(M-1))
                mixed=(1-t)*alpha+t*beta
                rhs=(1-t)*(a/alpha)**(-1/M)+t*(b/beta)**(-1/M)
                self.assertAlmostEqual(mixed,rhs)
    def test_entropy_branching_gap(self):
        T=Q(1,3)
        for e in (Q(1,100),Q(1,1000)):
            A=Q(1)-e/(T+e)-T*e/((T+e)*(1-T))
            self.assertEqual(1-A,e/((T+e)*(1-T)))
            self.assertEqual((T/(T+e))/(1-A),T*(1-T)/e)
    def test_regular_volume_to_green_exponent(self):
        for n in (3,4,7):
            for r in (.1,.01,.001):
                # Exact integral for V(s)=s**n from r to 1.
                F=(r**(2-n)-1)/(n-2)
                self.assertAlmostEqual(F*r**(n-2),(1-r**(n-2))/(n-2))
if __name__ == '__main__': unittest.main()
