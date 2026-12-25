"""Potential inequalities, momentum equivalence and zero-chain lower bound."""
import itertools, math, unittest
from fractions import Fraction as F

class AcceleratedGradient(unittest.TestCase):
    def test_three_point_exact(self):
        for a,b,c,d in itertools.product(range(-2,3),repeat=4):
            y=(F(a),F(b));u=(F(c),F(d))
            L=F(4)
            x=(3*y[0]/4,F(0))
            f=lambda v:(v[0]**2+4*v[1]**2)/2
            sq=lambda v,w:sum((vi-wi)**2 for vi,wi in zip(v,w))
            self.assertLessEqual(f(x)-f(u),L/2*(sq(u,y)-sq(u,x)))

    def test_convex_potential(self):
        for q,a in itertools.product((.001,.05,.5,1.,2.,4.),range(-3,4)):
            x=y=float(a);t=1.;z=x;L=4.;f=lambda x:q*x*x/2
            P=L*z*z/2
            for k in range(60):
                xn=y-q*y/L;zn=t*xn-(t-1)*x
                pn=t*t*f(xn)+L*zn*zn/2
                self.assertLessEqual(pn,P+1e-10)
                self.assertLessEqual(f(xn),2*L*a*a/(k+2)**2+1e-10)
                tn=(1+math.sqrt(1+4*t*t))/2
                y=xn+(t-1)/tn*(xn-x);x,t,z,P=xn,tn,zn,pn

    def test_strong_potential_exact(self):
        for q in (F(1),F(2),F(4),F(16)):
            for a in range(-4,5):
                x=v=F(a);mu=F(1);L=F(16);theta=F(1,4)
                p=lambda x,v:q*x*x/2+mu*v*v/2
                for _ in range(16):
                    y=(x+theta*v)/(1+theta);g=q*y
                    xn=y-g/L;vn=(1-theta)*v+theta*y-theta*g/mu
                    self.assertLessEqual(p(xn,vn),(1-theta)*p(x,v))
                    x,v=xn,vn

    def test_momentum_equivalence_and_example(self):
        for q in (F(1),F(4),F(16)):
            x=v=old=F(1);theta=F(1,4);beta=F(3,5)
            for k in range(20):
                y=(x+theta*v)/(1+theta)
                self.assertEqual(y,x+beta*(x-old))
                if q==1:self.assertEqual(x,(1+F(k,4))*F(3,4)**k)
                xn=y-q*y/16;vn=(1-theta)*v+theta*y-theta*q*y
                self.assertEqual(theta*vn,xn-(1-theta)*x)
                old,x,v=x,xn,vn

    def test_chain_bound_and_minimum(self):
        for k in range(1,40):
            n=2*k+1;a=F(1);L=F(8)
            f=lambda v:L/8*((v[0]-a)**2+sum((x-y)**2 for x,y in zip(v,v[1:]))+v[-1]**2)
            v=[a*(1-F(i,n+1)) for i in range(1,n+1)]
            w=[a*(1-F(i,k+1)) for i in range(1,k+1)]+[F(0)]*(n-k)
            self.assertEqual(f(v),L*a*a/(8*(n+1)))
            self.assertEqual(f(w),L*a*a/(8*(k+1)))
            self.assertLessEqual(sum(x*x for x in v),n*a*a)
            self.assertGreaterEqual(f(w)-f(v),L*n*a*a/(32*(k+1)**2))

    def test_chain_gradient_support_and_hessian(self):
        for n in range(3,18):
            for j in range(n):
                x=[F((i%3)-1) if i<j else F(0) for i in range(n)]
                g=[2*x[i]-(x[i-1] if i>0 else 1)-(x[i+1] if i<n-1 else 0) for i in range(n)]
                self.assertTrue(all(v==0 for v in g[j+1:]))
                h=[F((-1)**i*(i+1),n) for i in range(n)]
                form=h[0]**2+sum((s-t)**2 for s,t in zip(h,h[1:]))+h[-1]**2
                self.assertLessEqual(form,4*sum(v*v for v in h))

if __name__=="__main__":
    unittest.main()
