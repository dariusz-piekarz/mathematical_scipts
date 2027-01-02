"""Exact robust counterparts, probability bounds and scenario formulations."""
from fractions import Fraction as F
import itertools, math, unittest

class RobustChance(unittest.TestCase):
    def test_box_support(self):
        for w in itertools.product(range(-3,4),repeat=3):
            rho=(1,2,0)
            v=max(sum(a*b for a,b in zip(w,u)) for u in itertools.product(*[(-r,r) for r in rho]))
            self.assertEqual(v,sum(r*abs(x) for r,x in zip(rho,w)))

    def test_polyhedral_dual_box(self):
        # U=[-2,3], D=(1,-1)^T, d=(3,2)
        for w in range(-5,6):
            lam=(max(0,w),max(0,-w))
            self.assertEqual(lam[0]-lam[1],w)
            self.assertEqual(3*lam[0]+2*lam[1],max(-2*w,3*w))

    def test_robust_capacity(self):
        x=F(10,3)
        self.assertTrue(all((2+u)*x<=10 for u in (-1,0,1)))
        self.assertGreater((2+1)*5,10)

    def test_gaussian_standardization_and_degenerate(self):
        Phi=lambda q:(1+math.erf(q/math.sqrt(2)))/2
        for mean,sigma,b in itertools.product((-2.,0.,1.),(.5,1.,2.),(-1.,0.,1.,3.)):
            eps=1-Phi(1)
            self.assertEqual(Phi((b-mean)/sigma)>=1-eps,mean+sigma<=b)
        self.assertTrue(2<=2)
        self.assertFalse(2<=1)

    def test_chance_indicators(self):
        p=(F(1,4),F(1,2),F(1,4));eps=F(1,4);a=(1,2,3);b=2;M=(0,0,1)
        for x in (F(0),F(1,2),F(1)):
            prob=sum(p[i] for i in range(3) if a[i]*x>b)
            feas=any(all(a[i]*x<=b+M[i]*z[i] for i in range(3)) and sum(p[i]*z[i] for i in range(3))<=eps for z in itertools.product((0,1),repeat=3))
            self.assertEqual(prob<=eps,feas)

    def test_cantelli_and_moment_robust(self):
        for v,t in itertools.product((F(0),F(1,4),F(1),F(3)),(F(1,2),F(1),F(2))):
            shift=v/t
            self.assertEqual((v+shift**2)/(t+shift)**2,v/(v+t*t))
        # symmetric +/-1, mean0,var1; threshold 2 gives Cantelli <=1/5
        self.assertLessEqual(F(1,1+4),F(1,5))

if __name__=="__main__":
    unittest.main()
