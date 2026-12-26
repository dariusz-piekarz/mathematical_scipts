"""Exact tests of cone, polar, and recession constructions (GWY-03)."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt
from pathlib import Path
import re,unittest

ROOT=Path(__file__).resolve().parents[2]
CHAPTERS=ROOT/"chapters/pl/convex_geometry"

def nonnegative_sum(points,weights):
    assert all(w>=0 for w in weights)
    return tuple(sum(w*p[j] for w,p in zip(weights,points)) for j in range(len(points[0])))

def lorentz(p):
    t,x,y=p
    return t>=0 and t*t>=x*x+y*y

def inner(a,b):
    return sum(x*y for x,y in zip(a,b))

class ConvexConeTests(unittest.TestCase):
    def test_normalization_and_regrouping(self):
        points=[(-1,2),(3,1),(-2,-4)]
        for a,b,c in product(range(9),repeat=3):
            weights=[Q(a,4),Q(b,4),Q(c,4)]
            t=sum(weights);v=nonnegative_sum(points,weights)
            if t==0:
                self.assertEqual(v,(0,0))
            else:
                z=nonnegative_sum(points,[w/t for w in weights])
                self.assertEqual(v,tuple(t*x for x in z))

    def test_lorentz_dual_with_constructive_witnesses(self):
        values=list(product(range(-3,6),range(-3,4),range(-3,4)))
        positive=[p for p in values if lorentz(p)]
        for s,z1,z2 in values:
            p=(s,z1,z2)
            if lorentz(p):
                for q in positive[::7]:
                    self.assertGreaterEqual(inner(p,q),0)
            else:
                if s<0:
                    q=(1,0,0)
                else:
                    n=z1*z1+z2*z2
                    self.assertGreater(n,s*s)
                    # Rational t strictly above sqrt(n), sufficiently close that s*t<n.
                    den=1
                    while True:
                        t=Q(isqrt(n*den*den)+1,den)
                        if s*t<n:
                            break
                        den*=10
                    q=(t,-z1,-z2)
                self.assertTrue(lorentz(q))
                self.assertLess(inner(p,q),0)

    def test_polyhedral_recession(self):
        def in_P(x,y):return 0<=x<=1 and y>=x
        for a,b in product(range(-8,9),repeat=2):
            # P={-x<=0, x<=1, x-y<=0}
            condition=(-a<=0 and a<=0 and a-b<=0)
            self.assertEqual(condition,a==0 and b>=0)
            if condition:
                for t in (0,Q(1,3),1,10):
                    self.assertTrue(in_P(Q(1,2)+t*a,Q(3,2)+t*b))
            else:
                t=2 if a>0 else 1
                self.assertFalse(in_P(t*a,t*b))

    def test_nonclosed_recession_counterexamples(self):
        def C1(x,y):return y>0 or (y==0 and x>=0)
        def C2(x,y):return 0<y<1 or (y==0 and x>=0) or (y==1 and x<=0)
        for k in range(1,101):
            self.assertTrue(C1(-k,1))
            self.assertFalse(C1(-k,0))
            self.assertTrue(C2(k,Q(1,2)))
        for u,v in product(range(-5,6),repeat=2):
            if (u,v)==(0,0):continue
            if v>0: x,y=(0,1)
            elif v<0: x,y=(0,0)
            elif u>0:x,y=(0,1)
            else:x,y=(0,0)
            self.assertFalse(C2(x+u,y+v))

    def test_strict_recession_of_sum(self):
        for a,b in product(range(-15,16),repeat=2):
            a,b=Q(a,3),Q(b,3)
            s=max(0,b+a*a)
            x=(0,s);y=(a,b-s)
            self.assertGreaterEqual(x[1],x[0]**2)
            self.assertLessEqual(y[1],-y[0]**2)
            self.assertEqual(tuple(i+j for i,j in zip(x,y)),(a,b))

    def test_source_structure(self):
        paths=sorted(CHAPTERS.glob("0[123]-*.tex"))
        source=paths[-1].read_text(encoding="utf-8")
        labels=re.findall(r"\\label\{([^{}]+)\}","\n".join(p.read_text(encoding="utf-8") for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r"\\(?:ref|eqref)\{([^{}]+)\}",source))-set(labels))
        self.assertEqual(source.count(r"\begin{proof}"),source.count(r"\end{proof}"))
        self.assertEqual(source.count(r"\begin{przyklad}"),source.count(r"\end{przyklad}"))
        self.assertEqual(source.count(r"\begin{tikzpicture}"),1)
        self.assertNotRegex(source,r"\\(?:q?quad)[A-Za-z]")
        self.assertNotIn(r"\int",source)

if __name__=="__main__":
    unittest.main()
