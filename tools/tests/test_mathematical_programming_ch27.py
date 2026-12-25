"""Exact PDHG potential, extragradient and Mirror-Prox checks."""
from fractions import Fraction as F
import itertools, unittest

def dot(a,b):return sum(x*y for x,y in zip(a,b))
def add(a,b):return [x+y for x,y in zip(a,b)]
def scale(a,c):return [c*x for x in a]
def diff(a,b):return add(a,scale(b,-1))
def sq(a):return dot(a,a)
def proj(v):return [max(F(-1),min(F(1),x)) for x in v]
def A(v):return [v[0]+2*v[1],v[1]-2*v[0]]

class PrimalDualSaddle(unittest.TestCase):
    def test_pdhg_potential_and_gap_exact(self):
        tau=sigma=F(1,2);c=F(1,2)
        L=lambda x,y:x*x/2+x*y-y*y/2
        for a,b,u,v in itertools.product(range(-2,3),range(-2,3),range(-1,2),range(-1,2)):
            x=y=F(0);x=F(a);old=x;y=F(b);xt,yt=F(u),F(v)
            P=lambda x,y,dx:(x-xt)**2/(2*tau)+(y-yt)**2/(2*sigma)+dx*(y-yt)+c*dx**2/(2*tau)
            start=P(x,y,0);prev=start;sumx=sumy=F(0)
            for k in range(10):
                dx=x-old;bar=2*x-old
                yn=(y+sigma*bar)/(1+sigma)
                xn=(x-tau*yn)/(1+tau)
                pn=P(xn,yn,xn-x)
                gap=L(xn,yt)-L(xt,yn)
                self.assertLessEqual(gap,prev-pn-(1-c)*(xn-x)**2/(2*tau)-(1-c)*(yn-y)**2/(2*sigma))
                self.assertGreaterEqual(pn,0)
                sumx+=xn;sumy+=yn
                self.assertLessEqual(L(sumx/(k+1),yt)-L(xt,sumy/(k+1)),start/(k+1))
                old,x,y,prev=x,xn,yn,pn

    def test_extragradient_step_inequality(self):
        a=F(1,4);L=F(3)
        for v in itertools.product(range(-3,4),repeat=2):
            z=[F(x,3) for x in v];w=proj(diff(z,scale(A(z),a)));zn=proj(diff(z,scale(A(w),a)))
            for u in ([F(0),F(0)],[F(1),F(-1)],z):
                rhs=sq(diff(z,u))-sq(diff(zn,u))-(1-a*L)*(sq(diff(z,w))+sq(diff(w,zn)))
                self.assertLessEqual(2*a*dot(A(w),diff(w,u)),rhs)

    def test_extragradient_ergodic(self):
        a=F(1,4);z0=[F(1),F(-1)];z=z0;total=[F(0),F(0)]
        for k in range(1,15):
            w=proj(diff(z,scale(A(z),a)));z=proj(diff(z,scale(A(w),a)));total=add(total,w)
            for u in ([F(1,2),F(1,2)],[F(0),F(0)],[F(-1),F(0)]):
                avg=scale(total,F(1,k))
                self.assertLessEqual(dot(A(u),diff(avg,u)),sq(diff(z0,u))/(2*a*k))

    def test_mirror_prox_bregman(self):
        a=F(1,4);D=lambda u,z:diff(u,z)[0]**2+F(3,2)*diff(u,z)[1]**2
        M=lambda z,v:proj([z[0]-v[0]/2,z[1]-v[1]/3])
        z0=[F(1),F(-1)];z=z0;total=[F(0),F(0)]
        for k in range(1,15):
            w=M(z,scale(A(z),a));zn=M(z,scale(A(w),a))
            for u in ([F(0),F(0)],[F(1),F(-1)],[F(1,2),F(1,4)]):
                self.assertLessEqual(a*dot(A(w),diff(w,u)),D(u,z)-D(u,zn))
            total=add(total,w);z=zn
            for u in ([F(0),F(0)],[F(1),F(-1)]):
                self.assertLessEqual(dot(A(u),diff(scale(total,F(1,k)),u)),D(u,z0)/(a*k))

    def test_bilinear_growth_and_decay(self):
        M=lambda z:[z[1],-z[0]]
        for k in range(1,10):
            a=F(k,10);z=[F(1),F(2)]
            zn=diff(z,scale(M(z),a))
            self.assertEqual(sq(zn),(1+a*a)*sq(z))
            w=zn;extra=diff(z,scale(M(w),a))
            self.assertEqual(sq(extra),(1-a*a+a**4)*sq(z))
            self.assertLess(sq(extra),sq(z))

if __name__=="__main__":
    unittest.main()
