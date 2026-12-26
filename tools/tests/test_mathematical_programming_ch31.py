"""Nonlinear interior-point calculus and residual Newton checks."""
from fractions import Fraction as F
import itertools, math, unittest

class NonlinearInterior(unittest.TestCase):
    def test_barrier_derivatives(self):
        # f=x^2/2, g=x^2-4, mu>0, |x|<2.
        for x,mu in itertools.product((-.9,0.,.4,1.3),(.2,1.,2.)):
            b=lambda t:t*t/2-mu*math.log(4-t*t)
            s=4-x*x;lam=mu/s
            grad=x+2*x*lam
            hess=1+2*lam+4*x*x*lam/s
            eps=1e-4
            self.assertAlmostEqual((b(x+eps)-b(x-eps))/(2*eps),grad,places=6)
            self.assertAlmostEqual((b(x+eps)+b(x-eps)-2*b(x))/eps**2,hess,places=5)

    def test_reduced_newton(self):
        # f=(x^2+y^2)/2, g=x^2-4, h=y-x, A=(-1,1).
        for x,y,s,lam,eta,mu in itertools.product(
            (F(-1,2),F(1,2)),(F(0),F(1)),(F(1),F(2)),
            (F(1,2),F(2)),(F(0),F(1)),(F(1,3),F(1))):
            G=2*x;H=1+2*lam;rdx=x+G*lam-eta;rdy=y+eta
            rg=x*x-4+s;rh=y-x;rc=s*lam-mu
            W=H+G*G*lam/s;rhs=-rdx+G*(rc-lam*rg)/s
            dx=(rhs-rdy+rh)/(W+1);dy=dx-rh
            de=-rdy-dy;ds=-rg-G*dx;dl=(-rc-lam*ds)/s
            self.assertEqual(H*dx+G*dl-de,-rdx)
            self.assertEqual(dy+de,-rdy)
            self.assertEqual(G*dx+ds,-rg)
            self.assertEqual(-dx+dy,-rh)
            self.assertEqual(lam*ds+s*dl,-rc)

    def test_fraction_to_boundary(self):
        theta=F(9,10)
        for s,lam,ds,dl in itertools.product((F(1,3),F(2)),(F(1),F(3)),range(-3,4),range(-3,4)):
            candidates=[F(1)]
            if ds<0:candidates.append(-theta*s/ds)
            if dl<0:candidates.append(-theta*lam/dl)
            a=min(candidates)
            self.assertGreater(a,0)
            self.assertGreaterEqual(s+a*ds,(1-theta)*s)
            self.assertGreaterEqual(lam+a*dl,(1-theta)*lam)

    def test_residual_merit(self):
        # R(x)=x^2-2 on positive half-line.
        for x in (F(1,2),F(1),F(2),F(3)):
            r=x*x-2;d=-r/(2*x);a=F(1);c=F(1,4)
            while x+a*d<=0 or ((x+a*d)**2-2)**2/2>r*r/2-c*a*r*r:
                a/=2
                self.assertGreater(a,F(1,2**20))
            self.assertLessEqual(((x+a*d)**2-2)**2/2,r*r/2-c*a*r*r)

    def test_central_path_and_gap(self):
        for mu in (.0001,.01,.1,1.,10.):
            x=(1+math.sqrt(1+4*mu))/2
            s=x-1;lam=x
            self.assertAlmostEqual(s*lam,mu)
            self.assertGreater(s,0)
            self.assertLessEqual(x*x/2-.5,mu+1e-12)

    def test_nonconvex_stationarity_not_minimality(self):
        for mu in (F(1,10),F(1),F(2)):
            x=F(0);s=F(1);lam=mu
            self.assertEqual((-2*x,-1+s,s*lam-mu),(0,0,0))
            self.assertLess(-F(1,10)**2,-x*x)

if __name__=="__main__":
    unittest.main()
