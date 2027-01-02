"""Exact and numerical spot checks for John and Loewner ellipsoids."""
from fractions import Fraction as Q
from itertools import product
from math import sqrt,log
from pathlib import Path
import unittest,re

ROOT=Path(__file__).resolve().parents[2]
DIR=ROOT/'chapters/pl/convex_geometry'

class JohnLoewnerTests(unittest.TestCase):
    def test_cube_contact_decomposition(self):
        for d in range(2,8):
            u=[tuple(Q(sign if j==i else 0) for j in range(d)) for i in range(d) for sign in (-1,1)]
            for j in range(d):
                self.assertEqual(sum(Q(1,2)*v[j] for v in u),0)
                for k in range(d):
                    self.assertEqual(sum(Q(1,2)*v[j]*v[k] for v in u),int(j==k))

    def test_simplex_contact_exact(self):
        # u_i normalized from e_i - ones/(d+1); weight cancels the scale.
        for d in range(2,9):
            z=[[Q(int(i==j))-Q(1,d+1) for j in range(d+1)] for i in range(d+1)]
            for i,j in product(range(d+1),repeat=2):
                dot=sum(a*b for a,b in zip(z[i],z[j]))*Q(d+1,d)
                self.assertEqual(dot,1 if i==j else -Q(1,d))
            for j,k in product(range(d+1),repeat=2):
                self.assertEqual(sum(v[j]*v[k] for v in z),Q(int(j==k))-Q(1,d+1))

    def test_contact_bound(self):
        for d in range(2,20):
            r=Q(d);s=[-r]+[Q(1)]*d
            weight=Q(d,d+1)
            self.assertEqual(sum(weight*x for x in s),0)
            self.assertEqual(sum(weight*x*x for x in s),r*r)
            self.assertTrue(all((1-x)*(x+r)>=0 for x in s))

    def test_logdet_2x2(self):
        mats=[(2,.2,1),(3,.7,1.5),(1,-.3,1.2),(4,1,2)]
        det=lambda a:a[0]*a[2]-a[1]**2
        for A,B in product(mats,repeat=2):
            for t in (.1,.3,.5,.75):
                C=tuple((1-t)*x+t*y for x,y in zip(A,B))
                gap=log(det(C))-(1-t)*log(det(A))-t*log(det(B))
                self.assertGreaterEqual(gap+1e-12,0)
                self.assertEqual(abs(gap)<1e-12,A==B)

    def test_banach_mazur_trace(self):
        for d in range(2,7):
            for a in product((Q(1,2),Q(1),Q(2)),repeat=d):
                tr=sum(a);itr=sum(1/x for x in a)
                self.assertGreaterEqual(tr*itr,d*d)

    def test_triangle_figure_contacts(self):
        pts=[(0,2),(-sqrt(3),-1),(sqrt(3),-1)]
        for p,q in zip(pts,pts[1:]+pts[:1]):
            self.assertAlmostEqual(p[0]**2+p[1]**2,4)
            mid=tuple((x+y)/2 for x,y in zip(p,q))
            self.assertAlmostEqual(sum(x*x for x in mid),1)

    def test_source_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:24];s=paths[-1].read_text(encoding='utf-8')
        self.assertEqual(paths[-1].name[:2],'24')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text(encoding='utf-8') for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',s))-set(labels))
        self.assertNotRegex(s,r'\\(?:q?quad|b?sqcup)[A-Za-z]')
        for env in ('proof','przyklad','tikzpicture'):
            self.assertEqual(s.count('\\begin{'+env+'}'),s.count('\\end{'+env+'}'))
