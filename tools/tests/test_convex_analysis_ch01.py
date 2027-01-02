"""Exact finite checks of extended-valued convexity."""
from fractions import Fraction as Q
from itertools import product
from math import inf
from pathlib import Path
import unittest,re
DIR=Path(__file__).resolve().parents[2]/'chapters/pl/convex_analysis'
xs=[Q(k,3) for k in range(-9,10)]

class ConvexAnalysisFoundations(unittest.TestCase):
    def test_convex_extended_quadratic(self):
        f=lambda x:x*x if x>=0 else inf
        for x,y,t in product(xs,xs,(Q(1,5),Q(1,2),Q(4,5))):
            self.assertLessEqual(f((1-t)*x+t*y),(1-t)*f(x)+t*f(y))
        g=lambda x:x*x if x!=0 else inf
        self.assertGreater(g(Q(0)),(g(Q(-1))+g(Q(1)))/2)

    def test_indicator_intersection(self):
        for x in xs:
            c=lambda x:0 if x>=0 else inf
            d=lambda x:0 if x<=1 else inf
            inter=lambda x:0 if 0<=x<=1 else inf
            self.assertEqual(c(x)+d(x),inter(x))
        for x,y in product(xs,xs):
            self.assertLessEqual(c((x+y)/2),(c(x)+c(y))/2)

    def test_finite_combination_with_zero_weights(self):
        f=lambda x:x*x if x>=0 else inf
        for x,y,z in product(xs[::3],repeat=3):
            for a,b,c in ((Q(0),Q(1,3),Q(2,3)),(Q(1,2),Q(1,2),Q(0)),(Q(1,4),Q(1,2),Q(1,4))):
                w=(a,b,c);v=(x,y,z)
                left=f(sum(t*u for t,u in zip(w,v)))
                right=sum(t*f(u) for t,u in zip(w,v) if t>0)
                self.assertLessEqual(left,right)

    def test_support_halfline(self):
        h=lambda y:0 if y<=0 else inf
        for x,y,t in product(xs,xs,(Q(1,3),Q(2,3))):
            self.assertLessEqual(h((1-t)*x+t*y),(1-t)*h(x)+t*h(y))
            self.assertLessEqual(h(x+y),h(x)+h(y))
            self.assertEqual(h(t*x),t*h(x))

    def test_quadratic_identity(self):
        for x,y,t in product(xs,xs,(Q(1,3),Q(2,3))):
            self.assertEqual(((1-t)*x+t*y)**2,(1-t)*x*x+t*y*y-t*(1-t)*(x-y)**2)

    def test_affine_constraint_energy(self):
        b=Q(3);minimum=b*b/4
        for x in xs:
            y=b-x
            self.assertGreaterEqual((x*x+y*y)/2,minimum)
        self.assertEqual(((b/2)**2+(b/2)**2)/2,minimum)

    def test_source_structure(self):
        p=next(DIR.glob('01-*.tex'));s=p.read_text()
        labels=re.findall(r'\\label\{([^{}]+)\}',s)
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',s))-set(labels))
        self.assertNotRegex(s,r'\\(?:q?quad|b?sqcup)[A-Za-z]')
        for env in ('proof','przyklad','tikzpicture'):
            self.assertEqual(s.count('\\begin{'+env+'}'),s.count('\\end{'+env+'}'))
