"""Proximal iterations, composite descent, FISTA and soft thresholding."""
from fractions import Fraction as F
import itertools, math, unittest

def soft(v,t):
    return max(v-t,0)-max(-v-t,0)

def f(x,y):return ((x-3)**2+(2*y-F(1,4))**2)/2
def h(x,y):return abs(x)+abs(y)
def obj(x,y):return f(x,y)+h(x,y)
def step(x,y,a):
    return soft(x-a*(x-3),a),soft(y-a*(4*y-F(1,2)),a)
def sq(v,w):return sum((a-b)**2 for a,b in zip(v,w))

class ProximalMethods(unittest.TestCase):
    def test_prox_point_telescope(self):
        for a,b in itertools.product(range(-5,6),range(1,6)):
            x=F(a,2);alpha=F(b,4);y=x/(1+alpha)
            for u in (F(0),F(1),x):
                self.assertLessEqual((y*y-u*u)/2,((x-u)**2-(y-u)**2-(x-y)**2)/(2*alpha))

    def test_composite_three_point(self):
        for a,b,c,d,i in itertools.product(range(-2,3),range(-2,3),range(-2,3),range(-2,3),range(1,6)):
            y=(F(a,2),F(b,2));u=(F(c,2),F(d,2));alpha=F(i,16)
            x=step(*y,alpha)
            bound=(sq(u,y)-sq(u,x))/(2*alpha)+(4-1/alpha)*sq(x,y)/2
            self.assertLessEqual(obj(*x)-obj(*u),bound)

    def test_ista_lasso_example(self):
        x,y=F(0),F(0)
        star=(F(2),F(0))
        for k in range(20):
            self.assertEqual(x,2*(1-F(3,4)**k))
            self.assertEqual(y,0)
            if k:self.assertLessEqual(obj(x,y)-obj(*star),2*sq((F(0),F(0)),star)/k)
            x,y=step(x,y,F(1,4))
        self.assertEqual(step(*star,F(1,4)),star)

    def test_strong_composite_rate(self):
        star=(F(2),F(0));fstar=obj(*star)
        for a,b in itertools.product(range(-5,6),repeat=2):
            x=(F(a,2),F(b,2));initial=obj(*x)-fstar
            for k in range(1,12):
                x=step(*x,F(1,4))
                self.assertLessEqual(obj(*x)-fstar,F(3,4)**k*initial)

    def test_fista_potential(self):
        for a,b in itertools.product(range(-3,4),repeat=2):
            x=y=(float(a),float(b));t=1.;star=(2.,0.);z=x
            P=2*sq(x,star)
            for k in range(50):
                xn=step(*y,.25)
                zn=tuple(t*u-(t-1)*v for u,v in zip(xn,x))
                pn=t*t*float(obj(*xn)-obj(*star))+2*sq(zn,star)
                self.assertLessEqual(pn,P+1e-8)
                tn=(1+math.sqrt(1+4*t*t))/2
                y=tuple(u+(t-1)/tn*(u-v) for u,v in zip(xn,x))
                x,t,z,P=xn,tn,zn,pn

    def test_elastic_net_threshold_optimality(self):
        for a,b,c,d in itertools.product(range(-6,7),range(1,4),range(1,4),range(4)):
            v=F(a,3);alpha=F(b,4);lam=F(c,4);nu=F(d,3)
            u=soft(v,alpha*lam)/(1+alpha*nu)
            residual=nu*u+(u-v)/alpha
            if u>0:self.assertEqual(residual,-lam)
            elif u<0:self.assertEqual(residual,lam)
            else:self.assertLessEqual(abs(residual),lam)

    def test_indicator_as_projection(self):
        for i,j in itertools.product(range(-12,13),range(-6,7)):
            x=F(i,4);u=max(F(-1),min(F(1),x))
            v=F(j,6)
            self.assertGreaterEqual((v-x)**2,(u-x)**2)

if __name__=="__main__":
    unittest.main()
