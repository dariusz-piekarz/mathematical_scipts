"""Exact zonotope and Minkowski-sum checks."""
from fractions import Fraction as Q
from itertools import product,combinations
from math import comb
from pathlib import Path
import re,unittest

ROOT=Path(__file__).resolve().parents[2]
DIR=ROOT/'chapters/pl/convex_geometry'
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def maxface(points,u):
    m=max(dot(p,u) for p in points)
    return {p for p in points if dot(p,u)==m}
def ends(gens):
    return {tuple(sum(g[j]*a for g,a in zip(gens,bits)) for j in range(len(gens[0]))) for bits in product((0,1),repeat=len(gens))}
def det2(a,b):return a[0]*b[1]-a[1]*b[0]
def det3(a,b,c):return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])

class ZonotopeTests(unittest.TestCase):
    def test_triangle_segment_faces(self):
        P=[(0,0),(2,0),(0,1)];Q0=[(0,0),(1,1)];S={add(p,q) for p,q in product(P,Q0)}
        for u in product(range(-7,8),repeat=2):
            self.assertEqual(maxface(S,u),{add(p,q) for p,q in product(maxface(P,u),maxface(Q0,u))})
        self.assertIn((1,1),S)
        self.assertEqual(tuple(Q(2,3)*a+Q(1,3)*b for a,b in zip((0,1),(3,1))),(1,1))

    def test_zonotope_support_and_symmetry(self):
        gens=[(2,0),(0,2),(1,1)];pts=ends(gens);s=(3,3)
        self.assertTrue(all(sub(s,p) in pts for p in pts))
        for u in product(range(-9,10),repeat=2):
            self.assertEqual(max(dot(u,p) for p in pts),sum(max(0,dot(u,g)) for g in gens))
            positive=[g for g in gens if dot(u,g)>0];zero=[g for g in gens if dot(u,g)==0]
            base=tuple(sum(g[j] for g in positive) for j in range(2))
            self.assertEqual(maxface(pts,u),{add(base,p) for p in ends(zero)} if zero else {base})

    def test_maximum_vertex_counts(self):
        g=[(1,0),(0,1),(1,1)];pts=ends(g)
        vertices=set()
        for u in product(range(-4,5),repeat=2):
            if all(dot(u,v)!=0 for v in g):vertices.update(maxface(pts,u))
        self.assertEqual(len(vertices),2*(comb(2,0)+comb(2,1)))
        g=[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)];pts=ends(g)
        self.assertTrue(all(det3(*q)!=0 for q in combinations(g,3)))
        vertices=set()
        for u in product(range(-4,5),repeat=3):
            if all(dot(u,v)!=0 for v in g):vertices.update(maxface(pts,u))
        self.assertEqual(len(vertices),14)

    def test_central_polygon_width(self):
        p=[(0,0),(2,0),(3,1),(3,3),(1,3),(0,2)]
        e=[sub(p[(i+1)%6],p[i]) for i in range(6)]
        for u in product(range(-6,7),repeat=2):
            width=max(dot(u,x) for x in p)-min(dot(u,x) for x in p)
            self.assertEqual(2*width,sum(abs(dot(u,v)) for v in e))
            self.assertEqual(width,sum(abs(dot(u,v)) for v in e[:3]))

    def test_zonotope_area_and_volume(self):
        g=[(2,0),(0,2),(1,1)]
        area=sum(abs(det2(*q)) for q in combinations(g,2))
        p=[(0,0),(2,0),(3,1),(3,3),(1,3),(0,2)]
        self.assertEqual(area,Q(sum(det2(p[i],p[(i+1)%6]) for i in range(6)),2));self.assertEqual(area,8)
        for a,b,c in product(range(1,5),repeat=3):
            gs=[(a,0,0),(0,b,0),(0,0,c)]
            self.assertEqual(sum(abs(det3(*q)) for q in combinations(gs,3)),a*b*c)

    def test_source_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:13];source=paths[-1].read_text(encoding='utf-8')
        self.assertEqual(paths[-1].name[:2],'13')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text(encoding='utf-8') for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',source))-set(labels))
        for env in ('proof','przyklad','tikzpicture'):
            self.assertEqual(source.count('\\begin{'+env+'}'),source.count('\\end{'+env+'}'))
        self.assertNotRegex(source,r'\\(?:q?quad|sqcup)[A-Za-z]')
        # Every integral in the volume lemma carries a domain, variable and measure.
        integral_lines=[line for line in source.splitlines() if r'\int' in line]
        self.assertEqual(sum(line.count(r'\int_E') for line in integral_lines),3)
        self.assertTrue(all(r'\mathrm d\lambda_{d-1}(x)' in line for line in integral_lines))

if __name__=='__main__':unittest.main()
