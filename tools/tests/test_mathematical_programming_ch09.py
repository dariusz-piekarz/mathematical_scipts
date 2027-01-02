"""Checks of central cuts, rational perturbations and reconstruction."""
from fractions import Fraction as F
import itertools, math, unittest

def simple_interval(l,u):
    shift=math.floor(l);l-=shift;u-=shift
    def rec(a,b):
        k=math.ceil(a)
        if k<=b:return F(k)
        k=math.floor(a)
        y=rec(1/(b-k),1/(a-k))
        return k+1/y
    return shift+rec(l,u)

class Ellipsoid(unittest.TestCase):
    def test_normalized_containment(self):
        for n in range(2,31):
            for i in range(-100,1):
                s=F(i,100)
                v=((n+1)*s+1)**2/F(n*n)+(n*n-1)*F(1,n*n)*(1-s*s)
                self.assertEqual(v,1+F(2*(n+1),n*n)*s*(s+1))
                self.assertLessEqual(v,1)
    def test_volume_shrinkage(self):
        for n in range(2,1001):
            logvol=-n/2*((1-1/n)*math.log1p(-1/n)+(1+1/n)*math.log1p(1/n))
            self.assertLessEqual(logvol,-1/(2*n)+1e-14)
            delta=1/(100*n*(n+1))
            self.assertLess(logvol+1.5*n*math.log1p(delta),-1/(3*(n+1)))
    def test_rounding_containment_diagonal(self):
        # normalized coordinates for Q', shift norm <= delta sqrt(mu)
        delta=F(1,100);mu=F(1,4)
        q1,q2=mu,F(4)
        for i,j in itertools.product(range(-10,11),repeat=2):
            x,y=F(i,20),F(j,5)
            if x*x/q1+y*y/q2>1:continue
            shift=delta/2
            phat=(x-shift)**2/(q1*(1+delta)**2)+y*y/(q2*(1+delta)**2)
            self.assertLessEqual(phat,1)
    def test_rational_perturbation(self):
        H=1;m=n=2;D=math.factorial(max(m,n+1))*H**max(m,n+1)
        eps=F(1,2*m*D);r=eps/(n*H+1)
        self.assertEqual((D,eps,r),(6,F(1,24),F(1,72)))
        self.assertLess(2*eps,1)
        for i in range(-10,11):
            x=F(i,10)*r
            self.assertLessEqual(abs(x),eps)
    def test_reconstruction_min_denominator(self):
        # Brute force denominators up to those of both endpoints.
        vals=sorted(set(F(p,q) for q in range(1,10) for p in range(-12,13)))
        for i in range(0,len(vals),3):
            for j in range(i,min(i+12,len(vals))):
                l,u=vals[i],vals[j]
                a=simple_interval(l,u)
                self.assertLessEqual(l,a);self.assertLessEqual(a,u)
                possible=[q for q in range(1,max(l.denominator,u.denominator)+1)
                          if math.ceil(l*q)<=math.floor(u*q)]
                self.assertEqual(a.denominator,min(possible))
    def test_unique_reconstruction(self):
        for q in range(1,31):
            for p in range(-q,q+1):
                a=F(p,q);D=30;e=F(1,4*D*D)
                self.assertEqual(simple_interval(a-e,a+e),a)
    def test_eigenvalue_bounds(self):
        for n in range(2,101):
            lam1=F(n*n,(n+1)**2);lam2=F(n*n,n*n-1)
            self.assertGreaterEqual(lam1,F(1,4));self.assertLessEqual(lam2,F(4,3))
            delta=F(1,100*n*(n+1))
            self.assertLess(lam2*(1+delta)**3,2)
if __name__=='__main__':
    unittest.main()
