"""Finite exact checks for convex directional derivatives."""
from fractions import Fraction as Q
from itertools import product
from math import inf
from pathlib import Path
import unittest,re
DIR=Path(__file__).resolve().parents[2]/'chapters/pl/convex_analysis'

class ConvexDirectionalTests(unittest.TestCase):
    def test_monotone_secants(self):
        for x,h in product(range(-4,5),repeat=2):
            f=lambda x:x*x
            ts=[Q(1,8),Q(1,4),Q(1,2),Q(1)]
            values=[(f(x+t*h)-f(x))/t for t in ts]
            self.assertEqual(values,sorted(values))
            for t,value in zip(ts,values):
                self.assertEqual(value,2*x*h+t*h*h)
                self.assertGreaterEqual(value,2*x*h)

    def test_sublinearity_max(self):
        p=lambda h:max(h[0],h[1],0)
        hs=list(product(range(-3,4),repeat=2))
        for h,k in product(hs,repeat=2):
            self.assertLessEqual(p((h[0]+k[0],h[1]+k[1])),p(h)+p(k))
            self.assertEqual(p((2*h[0],2*h[1])),2*p(h))

    def test_radial_indicator_disk(self):
        for h1,h2 in product(range(-3,4),repeat=2):
            n=h1*h1+h2*h2
            if n==0:continue
            if h1<0:
                t=Q(-h1,n)
                self.assertLessEqual((1+t*h1)**2+(t*h2)**2,1)
            else:
                for t in (Q(1,10),Q(1),Q(10)):
                    self.assertGreater((1+t*h1)**2+(t*h2)**2,1)

    def test_active_maximum(self):
        g=lambda x,y:max(x,y,0)
        for h,k in product(range(-3,4),repeat=2):
            t=Q(1,20)
            self.assertEqual((g(1+t*h,1+t*k)-1)/t,max(h,k))
            self.assertEqual((g(1+t*h,t*k)-1)/t,h)
            self.assertEqual(g(t*h,t*k)/t,max(h,k,0))

    def test_tangent_and_minimum(self):
        for x,y in product(range(-8,9),repeat=2):
            f=lambda x:x*x-4*x+1
            L=2*x-4
            self.assertGreaterEqual(f(y),f(x)+L*(y-x))
            self.assertGreaterEqual(f(y),f(2))
            self.assertGreaterEqual((2*y-2*x)*(y-x),0)

    def test_hessian_quadratic(self):
        # Q=[[2,1],[1,2]] has quadratic form h_1²+h_2²+(h_1+h_2)².
        for h,k in product(range(-4,5),repeat=2):
            self.assertEqual(2*h*h+2*h*k+2*k*k,h*h+k*k+(h+k)**2)
            self.assertGreaterEqual(2*h*h+2*h*k+2*k*k,0)
        Qf=lambda x,y:Q(x*x,2)
        for t in (Q(-2),Q(0),Q(3)):
            self.assertEqual(Qf(1,2+t),Qf(1,2))

    def test_source_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:5];s=paths[-1].read_text()
        self.assertEqual(paths[-1].name[:2],'05')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text() for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',s))-set(labels))
        self.assertNotRegex(s,r'\\(?:q?quad|b?sqcup)[A-Za-z]')
        for env in ('proof','przyklad','tikzpicture'):
            self.assertEqual(s.count('\\begin{'+env+'}'),s.count('\\end{'+env+'}'))
