"""Finite exact checks for epigraphs, lower envelopes and convexification."""
from fractions import Fraction as Q
from itertools import product
from math import inf
from pathlib import Path
import unittest,re
DIR=Path(__file__).resolve().parents[2]/'chapters/pl/convex_analysis'

class EpigraphConvexTests(unittest.TestCase):
    def test_epigraph_convexity_and_order(self):
        points=[(Q(x,2),Q(r,2)) for x,r in product(range(-4,5),range(0,13)) if Q(x,2)**2<=Q(r,2)]
        for (x,r),(y,s) in product(points,repeat=2):
            for t in (Q(1,3),Q(1,2),Q(2,3)):
                self.assertLessEqual(((1-t)*x+t*y)**2,(1-t)*r+t*s)
        f=lambda x:x*x;g=lambda x:x*x+1
        for x,r in product(range(-3,4),range(-1,15)):
            if g(x)<=r:self.assertLessEqual(f(x),r)

    def test_quasiconvex_not_convex(self):
        for x,y,a in product(range(-4,5),repeat=3):
            if x**3<=a and y**3<=a:
                self.assertLessEqual(((Q(x)+y)/2)**3,a)
        self.assertGreater((-1)**3,Q((-2)**3+0**3,2))

    def test_open_indicator_and_closure(self):
        f=lambda x:0 if 0<x<1 else inf
        g=lambda x:0 if 0<=x<=1 else inf
        for n in range(2,100):
            self.assertEqual(f(Q(1,n)),0)
            self.assertEqual(f(1-Q(1,n)),0)
        self.assertEqual(f(0),inf)
        self.assertEqual(f(1),inf)
        self.assertEqual(g(0),0)
        self.assertEqual(g(1),0)
        for x in (Q(-1,5),Q(0),Q(1,2),Q(1),Q(6,5)):
            self.assertLessEqual(g(x),f(x))

    def test_double_well_envelope(self):
        f=lambda x:(abs(x)-1)**2
        g=lambda x:max(abs(x)-1,0)**2
        xx=[Q(i,4) for i in range(-10,11)]
        for x in xx:self.assertLessEqual(g(x),f(x))
        for x,y,t in product(xx,xx,(Q(1,4),Q(1,2),Q(3,4))):
            self.assertLessEqual(g((1-t)*x+t*y),(1-t)*g(x)+t*g(y))
        for x in xx:
            if -1<=x<=1:
                t=(x+1)/2
                self.assertEqual((1-t)*(-1)+t*1,x)
                self.assertEqual((1-t)*f(-1)+t*f(1),g(x))
            else:self.assertEqual(f(x),g(x))

    def test_affine_minorant_and_reduction(self):
        # A non-minimal 1D combination at 0,1,3 with freely chosen finite function values.
        x=(Q(0),Q(1),Q(3));alpha=(Q(1,3),)*3
        for values in product(range(-2,3),repeat=3):
            lam=[Q(2),Q(-3),Q(1)]
            if sum(l*f for l,f in zip(lam,values))<0:lam=[-l for l in lam]
            self.assertEqual(sum(lam),0)
            self.assertEqual(sum(l*u for l,u in zip(lam,x)),0)
            t=min(a/l for a,l in zip(alpha,lam) if l>0)
            aa=[a-t*l for a,l in zip(alpha,lam)]
            self.assertEqual(sum(aa),1)
            self.assertTrue(all(a>=0 for a in aa))
            self.assertIn(0,aa)
            self.assertEqual(sum(a*u for a,u in zip(alpha,x)),sum(a*u for a,u in zip(aa,x)))
            self.assertLessEqual(sum(a*f for a,f in zip(aa,values)),sum(a*f for a,f in zip(alpha,values)))

    def test_improper_minorant(self):
        for x,R in product(range(-4,5),range(1,10)):
            self.assertEqual(-Q((x-R)**2+(x+R)**2,2),-x*x-R*R)

    def test_source_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:2];s=paths[-1].read_text()
        self.assertEqual(paths[-1].name[:2],'02')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text() for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',s))-set(labels))
        self.assertNotRegex(s,r'\\(?:q?quad|b?sqcup)[A-Za-z]')
        for env in ('proof','przyklad','tikzpicture'):
            self.assertEqual(s.count('\\begin{'+env+'}'),s.count('\\end{'+env+'}'))
