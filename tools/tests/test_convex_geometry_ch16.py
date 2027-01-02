"""Exact and numeric checks for curvature of convex boundaries."""
from itertools import product
from math import sin,cos,pi,sqrt,hypot
from pathlib import Path
import unittest,re

ROOT=Path(__file__).resolve().parents[2]
DIR=ROOT/'chapters/pl/convex_geometry'
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def det(a,b):return a[0]*b[1]-a[1]*b[0]

class ConvexCurvatureTests(unittest.TestCase):
    def test_ellipse_radius_formula(self):
        for a,b in product(range(1,6),repeat=2):
            for k in range(24):
                t=k*pi/12;q=a*a*cos(t)**2+b*b*sin(t)**2
                q1=2*(b*b-a*a)*sin(t)*cos(t);q2=2*(b*b-a*a)*(cos(t)**2-sin(t)**2)
                radius=(q*q+q*q2/2-q1*q1/4)/q**1.5
                self.assertAlmostEqual(radius,a*a*b*b/q**1.5,places=11)
                self.assertGreater(radius,0)

    def test_quartic_degenerate_curvature(self):
        for x,y in [(1,0),(-1,0),(0,1),(0,-1)]:
            v=(-y,x)
            self.assertEqual(12*x*x*v[0]*v[0]+12*y*y*v[1]*v[1],0)
            self.assertGreater(hypot(4*x**3,4*y**3),0)

    def test_support_curve_derivative(self):
        R=1;eps=.1
        def X(theta):
            h=R+eps*cos(3*theta);hp=-3*eps*sin(3*theta);u=(cos(theta),sin(theta));t=(-sin(theta),cos(theta))
            return tuple(h*a+hp*b for a,b in zip(u,t))
        for k in range(100):
            theta=k*2*pi/100;h=R+eps*cos(3*theta);r=R-8*eps*cos(3*theta);u=(cos(theta),sin(theta));t=(-sin(theta),cos(theta))
            x=X(theta);dx=tuple((a-b)/(2e-6) for a,b in zip(X(theta+1e-6),X(theta-1e-6)))
            self.assertGreater(r,0)
            self.assertAlmostEqual(dot(x,u),h,places=10)
            for a,b in zip(dx,t):self.assertAlmostEqual(a,r*b,places=8)
            self.assertAlmostEqual(det(u,t),1,places=12)
            self.assertAlmostEqual(h+R+eps*cos(3*(theta+pi)),2*R,places=12)

    def test_support_perimeter_area(self):
        for R,eps in [(1,.1),(2,.2),(3,-.25)]:
            n=240;dt=2*pi/n;length=area=curv=0
            for i in range(n):
                theta=i*dt;h=R+eps*cos(3*theta);hp=-3*eps*sin(3*theta);radius=R-8*eps*cos(3*theta)
                length+=radius*dt;area+=(h*h-hp*hp)*dt/2;curv+=(1/radius)*radius*dt
            self.assertAlmostEqual(length,2*pi*R,places=10);self.assertAlmostEqual(area,pi*R*R-4*pi*eps*eps,places=10);self.assertAlmostEqual(curv,2*pi,places=10)

    def test_source_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:16];s=paths[-1].read_text(encoding='utf-8');self.assertEqual(paths[-1].name[:2],'16')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text(encoding='utf-8') for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',s))-set(labels))
        for env in ('proof','przyklad','tikzpicture'):
            self.assertEqual(s.count('\\begin{'+env+'}'),s.count('\\end{'+env+'}'))
        self.assertNotRegex(s,r'\\(?:q?quad|sqcup)[A-Za-z]')
        # Every integral has explicit bounds/domain and differential (possibly next line).
        for m in re.finditer(r'\\int',s):
            snippet=s[m.start():m.start()+160]
            self.assertTrue(snippet.startswith(r'\int_0^{2\pi}') or snippet.startswith(r'\int_{\partial K}'))
            self.assertIn(r'\mathrm d',snippet)

if __name__=='__main__':unittest.main()
