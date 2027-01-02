"""Exact Douglas-Rachford and two-block ADMM identities."""
from fractions import Fraction as F
import itertools, unittest

class SplittingADMM(unittest.TestCase):
    def test_dr_affine_monotone(self):
        # A(x)=2x-1, B(x)=x-2, gamma=1, solution x*=1 and z*=2.
        JA=lambda z:(z+1)/3
        JB=lambda z:(z+2)/2
        for a in range(-10,11):
            z=F(a,3)
            for _ in range(10):
                x=JA(z);y=JB(2*x-z);zn=z+y-x
                ra=2*x-z;rb=2*JB(ra)-ra
                self.assertEqual(zn,(z+rb)/2)
                self.assertLessEqual((zn-2)**2+(zn-z)**2,(z-2)**2)
                z=zn
            self.assertLess(abs(z-2),abs(F(a,3)-2)+F(1,100))
        self.assertEqual(JA(F(2)),1);self.assertEqual(JB(F(0)),1)

    def test_relaxed_nonexpansive(self):
        for a,b in itertools.product(range(-10,11),range(1,10)):
            z=F(a,3);theta=F(b,10);S=-z;zn=(1-theta)*z+theta*S
            self.assertEqual(zn*zn+theta*(1-theta)*(S-z)**2,z*z)

    def test_peaceman_rachford_failure(self):
        z=F(5,3)
        for k in range(10):
            self.assertEqual(z,(-1)**k*F(5,3));S=-z
            self.assertEqual((z+S)/2,0)
            z=S

    def test_admm_lyapunov_and_residual(self):
        for a,b,rho,c in itertools.product((F(1),F(2),F(4)),(F(1),F(3)),(F(1,2),F(1),F(3)),(-1,2,4)):
            z=F(1);u=F(-1,3)
            star=b*c/(a+b);ystar=-a*star
            f=lambda x:a*x*x/2;g=lambda z:b*(z-c)**2/2
            V=lambda y,z:(y-ystar)**2/rho+rho*(z-star)**2
            pstar=f(star)+g(star)
            for k in range(10):
                y=rho*u
                xn=rho*(z-u)/(a+rho)
                zn=(b*c+rho*(xn+u))/(b+rho)
                un=u+xn-zn;yn=rho*un
                r=xn-zn;d=z-zn;s=rho*d;e=star-zn
                self.assertEqual(a*xn+yn,s)
                self.assertEqual(b*(zn-c)-yn,0)
                self.assertGreaterEqual(f(xn)+g(zn)-pstar,-ystar*r)
                self.assertLessEqual(f(xn)+g(zn)-pstar,-yn*r+rho*d*(r-e))
                if k>=1:self.assertLessEqual(V(yn,zn)-V(y,z),-rho*(r*r+d*d))
                z,u=zn,un

    def test_consensus_example(self):
        z=F(1);u=F(0)
        for k in range(12):
            xn=(z-u)/2;zn=(6+xn+u)/3;un=u+xn-zn
            self.assertEqual(un,2*zn-6)
            if k==0:self.assertEqual((xn,zn,un),(F(1,2),F(13,6),F(-5,3)))
            else:
                self.assertEqual(xn-zn,-(z-2))
                self.assertEqual(z-zn,(z-2)/2)
                self.assertEqual(zn-2,F(1,6)*F(1,2)**k)
            z,u=zn,un

if __name__=="__main__":
    unittest.main()
