"""Exact projected-gradient and Frank-Wolfe inequalities."""
from fractions import Fraction as F
import itertools, unittest, math

def dot(a,b):return sum(x*y for x,y in zip(a,b))
def add(a,b):return [x+y for x,y in zip(a,b)]
def scale(a,c):return [c*x for x in a]
def diff(a,b):return add(a,scale(b,-1))
def sq(a):return dot(a,a)

def projection(v):
    vv=sorted(v,reverse=True);s=F(0);tau=None
    for j,w in enumerate(vv,1):
        s+=w;t=(s-1)/j
        if w>t:tau=t
    return [max(x-tau,F(0)) for x in v]

class ConvexConstraints(unittest.TestCase):
    def test_simplex_projection_variational(self):
        for v in itertools.product((F(-2),F(-1,2),F(1,4),F(1),F(3)),repeat=3):
            p=projection(v)
            self.assertEqual(sum(p),1)
            self.assertTrue(all(x>=0 for x in p))
            for i,j in itertools.product(range(6),repeat=2):
                if i+j>5:continue
                u=[F(i,5),F(j,5),F(5-i-j,5)]
                self.assertLessEqual(dot(diff(v,p),diff(u,p)),0)

    def test_projected_descent_identity(self):
        f=lambda x:(x[0]**2+4*x[1]**2)/2
        for a,b,i in itertools.product(range(-5,6),range(-5,6),range(1,8)):
            x=[F(a,5),F(b,5)];g=[x[0],4*x[1]];alpha=F(i,16)
            y=[max(F(-1),min(F(1),v)) for v in diff(x,scale(g,alpha))]
            for u in ([F(0),F(0)],x,[F(1),F(-1)]):
                bound=f(x)+dot(g,diff(u,x))+(sq(diff(x,u))-sq(diff(y,u)))/(2*alpha)+(4-1/alpha)*sq(diff(y,x))/2
                self.assertLessEqual(f(y),bound)
            self.assertLessEqual(f(y),f(x)-(1/alpha-2)*sq(diff(y,x)))

    def test_projected_convex_rate(self):
        f=lambda x:((x[0]-2)**2+4*(x[1]-F(1,2))**2)/2
        star=[F(1),F(1,2)]
        for a,b in itertools.product(range(-2,3),repeat=2):
            x0=[F(a,2),F(b,2)];x=x0
            for k in range(1,12):
                g=[x[0]-2,4*(x[1]-F(1,2))]
                x=[max(F(-1),min(F(1),v)) for v in diff(x,scale(g,F(1,4)))]
                self.assertLessEqual(f(x)-f(star),2*sq(diff(x0,star))/k)
                self.assertLessEqual(f(x)-f(star),F(3,4)**k*(f(x0)-f(star)))

    def test_fw_gap_and_rate(self):
        a=[F(2,5),F(2,5),F(1,5)]
        f=lambda x:sq(diff(x,a))/2
        x=[F(1),F(0),F(0)]
        for k in range(30):
            g=diff(x,a);i=min(range(3),key=lambda j:g[j])
            s=[F(j==i) for j in range(3)]
            gap=dot(g,diff(x,s));h=f(x)
            self.assertGreaterEqual(gap,h)
            gamma=F(2,k+2)
            xn=add(x,scale(diff(s,x),gamma))
            self.assertEqual(sum(xn),1)
            self.assertLessEqual(f(xn),h-gamma*gap+gamma**2)
            self.assertLessEqual(f(xn),F(4,k+3))
            x=xn

    def test_fw_simplex_exact_example(self):
        a=[F(2,5),F(2,5),F(1,5)]
        x=[F(1),F(0),F(0)]
        self.assertEqual(projection(a),a)
        for k,gamma_expect in enumerate((F(1,2),F(1,5))):
            g=diff(x,a);i=min(range(3),key=lambda j:g[j])
            s=[F(j==i) for j in range(3)];d=diff(s,x)
            gamma=-dot(g,d)/sq(d)
            self.assertEqual(gamma,gamma_expect)
            x=add(x,scale(d,gamma))
        self.assertEqual(x,a)

    def test_nonconvex_fw_gap(self):
        # f=-x^2/2 on [-1,1], gradient -x, L=1 and D=2.
        for n in (1,4,9,16,25,36):
            gamma=F(1,math.isqrt(n));x=F(1,7);f0=-x*x/2;gaps=[]
            for _ in range(n):
                g=-x;s=F(1) if g<0 else F(-1)
                gaps.append(g*(x-s));x+=gamma*(s-x)
            self.assertLessEqual(min(gaps),(f0+F(1,2)+2)/math.isqrt(n))
if __name__=="__main__":
    unittest.main()
