"""Exact and numerical spot checks for projection formulas, Kubota and sections."""
from math import pi,comb,gamma,cos,sin,sqrt
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import unittest,re

ROOT=Path(__file__).resolve().parents[2]
DIR=ROOT/'chapters/pl/convex_geometry'
def omega(d):return pi**(d/2)/gamma(1+d/2)

def hull(points):
    p=sorted(set(points))
    def cross(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    low=[];high=[]
    for q in p:
        while len(low)>=2 and cross(low[-2],low[-1],q)<=1e-12:low.pop()
        low.append(q)
    for q in reversed(p):
        while len(high)>=2 and cross(high[-2],high[-1],q)<=1e-12:high.pop()
        high.append(q)
    return low[:-1]+high[:-1]

class ProjectionTests(unittest.TestCase):
    def test_kubota_constants_ball(self):
        for d in range(2,10):
            for k in range(1,d+1):
                V=comb(d,k)*omega(d)/omega(d-k)
                self.assertAlmostEqual(omega(k)*omega(d-k)/(comb(d,k)*omega(d))*V,omega(k))
            for j in range(1,d):
                step=(d-j)*omega(d-1)*omega(d-j)/(d*omega(d)*omega(d-1-j))
                cprev=omega(j)*omega(d-1-j)/(comb(d-1,j)*omega(d-1))
                self.assertAlmostEqual(step*cprev,omega(j)*omega(d-j)/(comb(d,j)*omega(d)),places=12)

    def test_projection_box_hull(self):
        a,b,c=1.2,2.4,3.8
        pts=list(product((0,a),(0,b),(0,c)))
        for theta in (0,.4,1.3,2.2):
            for phi in (.2,.6,1.1,2.4):
                u=(sin(phi)*cos(theta),sin(phi)*sin(theta),cos(phi))
                v=(-sin(theta),cos(theta),0)
                w=(-cos(phi)*cos(theta),-cos(phi)*sin(theta),sin(phi))
                p=hull([(sum(x*y for x,y in zip(z,v)),sum(x*y for x,y in zip(z,w))) for z in pts])
                area=abs(sum(x*y2-y*x2 for (x,y),(x2,y2) in zip(p,p[1:]+p[:1])))/2
                self.assertAlmostEqual(area,b*c*abs(u[0])+a*c*abs(u[1])+a*b*abs(u[2]),places=10)

    def test_crofton_rectangle_quadrature(self):
        for a,b in ((1,1),(2,5),(3,4)):
            n=8192;dt=pi/n
            widths=[a*abs(cos(k*dt))+b*abs(sin(k*dt)) for k in range(n)]
            self.assertAlmostEqual(dt*sum(widths),2*(a+b),places=5)

    def test_cone_and_cylinder_volume(self):
        for d,h,A in product(range(2,7),(Q(1),Q(2),Q(3)),(Q(1),Q(3))):
            volume_cone=h*A/d
            volume_cylinder=h*A
            self.assertEqual(d*volume_cone,volume_cylinder)

    def test_source_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:22];s=paths[-1].read_text(encoding='utf-8')
        self.assertEqual(paths[-1].name[:2],'22')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text(encoding='utf-8') for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',s))-set(labels))
        self.assertNotRegex(s,r'\\(?:q?quad|b?sqcup)[A-Za-z]')
        for env in ('proof','przyklad','tikzpicture'):
            self.assertEqual(s.count('\\begin{'+env+'}'),s.count('\\end{'+env+'}'))
        for m in re.finditer(r'\\int',s):
            self.assertRegex(s[m.start():m.start()+160],r'^\\int_(?:\{|[0-9])')
            self.assertIn(r'\mathrm d',s[m.start():m.start()+300])
