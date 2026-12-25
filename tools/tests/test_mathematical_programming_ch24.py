"""Exact subgradient bounds, Kelley models, and bundle serious/null steps."""
from fractions import Fraction as F
import itertools, unittest, math

def proj(x):return max(F(-1),min(F(1),x))
def sign(x):return F((x>0)-(x<0))
def f(x):return abs(x)+x*x/2
def g(x):return sign(x)+x
def cut(x):return (g(x),f(x)-g(x)*x)
def model(cuts,x):return max(a*x+b for a,b in cuts)
def candidates(cuts):
    out={F(-1),F(1)}
    for (a,b),(c,d) in itertools.combinations(cuts,2):
        if a!=c:
            x=(d-b)/(a-c)
            if -1<=x<=1:out.add(x)
    return out

class SubgradientBundle(unittest.TestCase):
    def test_subgradient_distance(self):
        for i,j in itertools.product(range(-10,11),range(1,11)):
            x=F(i,10);alpha=F(j,10);sub=sign(x)
            xp=proj(x-alpha*sub)
            self.assertLessEqual(xp*xp,x*x-2*alpha*abs(x)+alpha*alpha*sub*sub)

    def test_best_rate_and_constant_oscillation(self):
        for r in range(1,13):
            N=r*r;a=F(1,r);x=F(1);vals=[]
            for _ in range(N):
                vals.append(abs(x));x=proj(x-a*sign(x))
            self.assertLessEqual(min(vals),F(1,r))
        x=F(1,6);a=F(1,3)
        for k in range(10):
            self.assertEqual(x,(-1)**k*a/2);x=x-a*sign(x)

    def test_diminishing_and_polyak(self):
        x=F(2,7)
        for j in range(1,100):
            alpha=F(1,j);xn=proj(x-alpha*sign(x))
            self.assertLessEqual(xn*xn,x*x-2*alpha*abs(x)+alpha*alpha)
            x=xn
        self.assertLessEqual(abs(x),F(1,50))
        for i in range(-9,10):
            if not i:continue
            x=F(i,10);alpha=abs(x)/sign(x)**2
            self.assertEqual(proj(x-alpha*sign(x)),0)

    def test_kelley_model_exact(self):
        cuts=[cut(F(1))];upper=f(F(1));low=None
        points=[F(1)]
        for _ in range(4):
            x=min(candidates(cuts),key=lambda t:(model(cuts,t),t))
            lower=model(cuts,x)
            if low is not None:self.assertGreaterEqual(lower,low)
            self.assertLessEqual(lower,0);self.assertGreaterEqual(upper,0)
            if upper==lower:break
            low=lower;upper=min(upper,f(x))
            points.append(x);cuts.append(cut(x))
        self.assertEqual(points,[F(1),F(-1),F(0)])
        self.assertEqual(upper,0);self.assertEqual(lower,0)

    def test_minorants_and_separation(self):
        pts=[F(i,5) for i in range(-5,6)]
        for x,y in itertools.product(pts,repeat=2):
            a,b=cut(x)
            self.assertLessEqual(a*y+b,f(y))
            self.assertLessEqual(f(y)-(a*y+b),4*abs(y-x))

    def test_bundle_serious_and_null(self):
        z=F(1);tau=F(1);cuts=[cut(z)];eta=F(1,2)
        def solve(cuts):
            # Minima on each affine piece occur at endpoints, kinks or z-tau*slope.
            pts=candidates(cuts)|{proj(z-tau*a) for a,b in cuts}
            q=lambda y:model(cuts,y)+(y-z)**2/(2*tau)
            y=min(pts,key=q)
            return y,f(z)-q(y)
        y,delta=solve(cuts)
        self.assertEqual(y,-1);self.assertEqual(delta,2)
        self.assertLess(f(z)-f(y),eta*delta)
        cuts.append(cut(y));yn,dn=solve(cuts)
        self.assertEqual(yn,0);self.assertEqual(dn,F(3,2))
        self.assertLessEqual(dn,delta)
        self.assertGreaterEqual(f(z)-f(yn),eta*dn)

if __name__=="__main__":
    unittest.main()
