"""Finite witness checks for AMM-31: not substitutes for the proofs."""
import unittest
from math import sqrt,sin,sinh,pi
from fractions import Fraction as Q

def s(k,x):
    if k>0:return sin(sqrt(k)*x)/sqrt(k)
    if k<0:return sinh(sqrt(-k)*x)/sqrt(-k)
    return x

class AMM31(unittest.TestCase):
    def test_strict_cost_hessian_euclidean(self):
        for a,b in ((Q(1,8),Q(1,2)),(Q(1,4),Q(3,4))):
            self.assertGreater(1/a,1/b)
    def test_crossed_paths(self):
        for t in (Q(1,5),Q(1,2),Q(4,5)):
            for a,b in ((Q(1),Q(3)),(Q(2),Q(2))):
                self.assertEqual((t*a+(1-t)*b)**2+(t*b+(1-t)*a)**2,a*a+b*b-2*t*(1-t)*(a-b)**2)
    def test_anisotropic_rectangle(self):
        for i in range(11):
            t=Q(i,10); J=(1+t)*(1-t/2)
            self.assertEqual(J,1+t*(1-t)/2)
            self.assertGreaterEqual(J,1)
            self.assertEqual(4*J*(1/(4*J)),1)
    def test_scalar_model_ode(self):
        for k in (-5.,0.,4.):
            for t in (.15,.45,.75):
                eps=1e-4
                b=lambda z: (s(k,1-z)+2*s(k,z))/s(k,1)
                self.assertAlmostEqual((b(t+eps)-2*b(t)+b(t-eps))/eps**2,-k*b(t),places=5)
    def test_holder_two_factor(self):
        for n in (1.5,2.,4.,10.):
            for K in (-1.,0.,1.):
                t=.3;theta=.9;kap=K/(n-1)
                sigma=lambda u:s(kap,u*theta)/s(kap,theta)
                u=1-t; a0,a1=1.,3.;b0,b1=2.,.8
                lhs=(u*a0+t*a1)**(1/n)*(sigma(u)*b0+sigma(t)*b1)**(1-1/n)
                rhs=(u*a0)**(1/n)*(sigma(u)*b0)**(1-1/n)+(t*a1)**(1/n)*(sigma(t)*b1)**(1-1/n)
                self.assertGreaterEqual(lhs+1e-12,rhs)
    def test_radial_density_model(self):
        for N in (1.5,2.,5.):
            for K in (-2.,0.,2.):
                r,R=.3,.7;t=r/R;kap=K/(N-1)
                tau=t**(1/N)*(s(kap,r)/s(kap,R))**(1-1/N)
                self.assertAlmostEqual(t*s(kap,r)**(N-1),tau**N*s(kap,R)**(N-1))
if __name__=='__main__':unittest.main()
