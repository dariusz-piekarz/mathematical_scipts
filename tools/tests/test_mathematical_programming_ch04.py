"""Exact low-dimensional linear-programming geometry checks."""
from fractions import Fraction as F
import itertools, unittest

def solve2(a,b,c,d,r,s):
    det=a*d-b*c
    if not det:
        return None
    return (F(d*r-b*s,det),F(a*s-c*r,det))

class LinearProgrammingGeometry(unittest.TestCase):
    def test_standardization(self):
        for u,vp,vm in itertools.product(range(5),repeat=3):
            s=3-u-vp+vm
            if s<0: continue
            z,w=1+u,vp-vm
            self.assertLessEqual(z+w,4)
            self.assertGreaterEqual(z,1)
            self.assertEqual(2*z-3*w+5,2*u-3*vp+3*vm+7)
            self.assertGreaterEqual(2*z-3*w+5,-2)
        self.assertEqual(2*1-3*3+5,-2)

    def test_redundant_equations(self):
        for a,b in itertools.product(range(-10,11),repeat=2):
            s1=a+2*b; s2=3*a-b
            self.assertEqual(2*s1-3*s2,-7*a+7*b)

    def test_degenerate_bases(self):
        cols=[(1,0),(1,1),(1,-1)]
        results={}
        for i,j in itertools.combinations(range(3),2):
            sol=solve2(cols[i][0],cols[j][0],cols[i][1],cols[j][1],1,0)
            x=[F(0)]*3
            x[i],x[j]=sol
            self.assertTrue(all(v>=0 for v in x))
            results[i,j]=tuple(x)
        self.assertEqual(results[0,1],(1,0,0))
        self.assertEqual(results[0,2],(1,0,0))
        self.assertEqual(results[1,2],(0,F(1,2),F(1,2)))

    def test_support_reduction(self):
        for k in range(1,50):
            t=F(k,100)
            x=(1-2*t,t,t)
            for c in itertools.product(range(-2,3),repeat=3):
                d=(F(-2),F(1),F(1))
                if sum(c[i]*d[i] for i in range(3))>0:
                    d=tuple(-v for v in d)
                step=min(x[i]/(-d[i]) for i in range(3) if d[i]<0)
                y=tuple(x[i]+step*d[i] for i in range(3))
                self.assertTrue(all(v>=0 for v in y))
                self.assertEqual(sum(y),1)
                self.assertEqual(y[1],y[2])
                self.assertLess(sum(v>0 for v in y),sum(v>0 for v in x))
                self.assertLessEqual(sum(c[i]*y[i] for i in range(3)),sum(c[i]*x[i] for i in range(3)))

    def test_standard_lineality_and_bounds(self):
        for x,y in itertools.product(range(-5,6),[F(0),F(1,2),F(1)]):
            xp=max(x,0); xm=max(-x,0); s=1-y
            self.assertEqual(xp-xm,x)
            self.assertEqual(y+s,1)
            self.assertTrue(all(v>=0 for v in (xp,xm,y,s)))
            self.assertGreaterEqual(y,0)
        self.assertEqual((0,0,0,1)[2],0)

    def test_empty_basis(self):
        self.assertEqual(list(itertools.combinations(range(2),0)),[()])
        for c in itertools.product(range(-2,3),repeat=2):
            if all(v>=0 for v in c):
                for x in itertools.product(range(4),repeat=2):
                    self.assertGreaterEqual(sum(a*b for a,b in zip(c,x)),0)
            else:
                i=next(i for i,v in enumerate(c) if v<0)
                self.assertLess(c[i]*100,0)

if __name__=='__main__':
    unittest.main()
