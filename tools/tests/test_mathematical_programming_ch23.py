"""Exact coordinate/block descent and randomized conditional inequalities."""
from fractions import Fraction as F
import itertools, unittest

def f(x,y):return 2*x*x+x*y+y*y-x-y
def grad(x,y):return 4*x+y-1,x+2*y-1
def step(x,y,i):
    g=grad(x,y)
    return (x-g[0]/4,y) if i==0 else (x,y-g[1]/2)
def sq(v):return sum(x*x for x in v)

class BlockMethods(unittest.TestCase):
    def test_block_descent_exact(self):
        for a,b,i in itertools.product(range(-5,6),range(-5,6),(0,1)):
            x,y=F(a,5),F(b,5);g=grad(x,y)
            u,v=step(x,y,i);L=(4,2)[i]
            self.assertEqual(f(x,y)-f(u,v),g[i]**2/(2*L))
            self.assertEqual(grad(u,v)[i],0)
            self.assertEqual(f(x,y)-f(u,v),F(L,2)*sq((u-x,v-y)))

    def test_inexact_step_bounds(self):
        for a,b,i in itertools.product(range(-5,6),range(-5,6),(0,1)):
            x,y=F(a,5),F(b,5);g=grad(x,y);L=(4,2)[i]
            d=-g[i]/(2*L)
            u,v=(x+d,y) if i==0 else (x,y+d)
            self.assertGreaterEqual(f(x,y)-f(u,v),F(L,2)*d*d)
            self.assertLessEqual(abs(grad(u,v)[i]),2*L*abs(d))

    def test_cyclic_gauss_seidel(self):
        x=y=F(0);xs,ys=F(1,7),F(3,7)
        for k in range(10):
            u,v=step(x,y,0);un,vn=step(u,v,1)
            self.assertEqual(vn-ys,(y-ys)/8)
            self.assertEqual(un-xs,-(y-ys)/4)
            self.assertLessEqual(f(un,vn),f(x,y))
            x,y=un,vn
        self.assertLess(abs(y-ys),F(1,10**8))

    def test_random_conditional_exact(self):
        for a,b in itertools.product(range(-4,5),repeat=2):
            x,y=F(a,4),F(b,4);g=grad(x,y)
            expected=F(2,3)*f(*step(x,y,0))+F(1,3)*f(*step(x,y,1))
            self.assertEqual(expected,f(x,y)-sq(g)/12)

    def test_random_expected_rate(self):
        prob={(F(0),F(0)):F(1)};fstar=-F(2,7)
        for k in range(1,10):
            new={}
            for (x,y),w in prob.items():
                for i,p in [(0,F(2,3)),(1,F(1,3))]:
                    u=step(x,y,i);new[u]=new.get(u,F(0))+w*p
            prob=new
            self.assertEqual(sum(prob.values()),1)
            e=sum(w*(f(x,y)-fstar) for (x,y),w in prob.items())
            self.assertLessEqual(e,F(5,6)**k*(-fstar))
            self.assertLessEqual(e,F(12,k))

    def test_greedy_vs_weighted_sampling(self):
        for a,b in itertools.product(range(-4,5),repeat=2):
            g=grad(F(a,6),F(b,6))
            self.assertGreaterEqual(max(g[0]**2/4,g[1]**2/2),sq(g)/6)

if __name__=="__main__":
    unittest.main()
