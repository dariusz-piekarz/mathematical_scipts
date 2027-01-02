"""Exact and numerical spot checks for Steiner's formula and intrinsic volumes."""
from fractions import Fraction as Q
from itertools import product
from math import pi,comb,gamma,sqrt,hypot,sin,cos
from pathlib import Path
import unittest,re

ROOT=Path(__file__).resolve().parents[2]
DIR=ROOT/'chapters/pl/convex_geometry'

def omega(d):return pi**(d/2)/gamma(1+d/2)

def steiner(v,d,t):return sum(omega(d-j)*x*t**(d-j) for j,x in enumerate(v))

class SteinerTests(unittest.TestCase):
    def test_ball_coefficients(self):
        for d,r,t in product(range(1,8),(0,.5,1,3),(0,.25,1,2)):
            v=[omega(d)*comb(d,j)*r**j/omega(d-j) for j in range(d+1)]
            self.assertAlmostEqual(steiner(v,d,t)/max(1,omega(d)*(r+t)**d),omega(d)*(r+t)**d/max(1,omega(d)*(r+t)**d),places=12)
            self.assertAlmostEqual(v[0],1)
            if r>0 and d>=2:
                for k in range(d):
                    lhs=(k+1)*omega(k+1)*v[d-k-1]
                    rhs=d*omega(d)*r**(d-1)*comb(d-1,k)/r**k
                    self.assertAlmostEqual(lhs/max(1,rhs),rhs/max(1,rhs),places=12)

    def test_rectangle_and_segment(self):
        for a,b,t in product(range(1,6),range(1,6),(0,.25,1,2)):
            self.assertAlmostEqual(steiner([1,a+b,a*b],2,t),a*b+2*(a+b)*t+pi*t*t)
            self.assertAlmostEqual(steiner([1,a,0,0],3,t),pi*a*t*t+4*pi*t**3/3)

    def test_external_angles_box(self):
        # For a box in d dimensions, a j-face has normal solid angle 2^{-(d-j)}.
        for d in range(1,7):
            a=list(range(1,d+1))
            for j in range(d+1):
                from itertools import combinations
                by_faces=sum(Q(2**(d-j),2**(d-j))*__import__('math').prod(a[i] for i in inds) for inds in combinations(range(d),j))
                # elementary symmetric polynomial, independently via coefficient recursion
                coeff=[1]+[0]*d
                for length in a:
                    for k in range(d,0,-1):coeff[k]+=length*coeff[k-1]
                self.assertEqual(by_faces,coeff[j])

    def test_distance_square_gradient(self):
        # Projection onto [-1,1]^2.
        def p(x):return tuple(max(-1,min(1,y)) for y in x)
        def dsq(x):return sum((a-b)**2 for a,b in zip(x,p(x)))
        for x in product((-.8,0,1.0,1.5,2.25),repeat=2):
            for h in product((-.012,0,.017),repeat=2):
                y=tuple(a+b for a,b in zip(x,h))
                remainder=dsq(y)-dsq(x)-2*sum((a-b)*c for a,b,c in zip(x,p(x),h))
                self.assertLessEqual(abs(remainder),sum(c*c for c in h)+1e-12)

    def test_mean_width_rectangle(self):
        for a,b in ((1,1),(2,3),(5,1)):
            n=4096
            val=sum((a*abs(cos(2*pi*k/n))/2+b*abs(sin(2*pi*k/n))/2)*(2*pi/n) for k in range(n))/omega(1)
            self.assertAlmostEqual(val,a+b,places=5)

    def test_source_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:18];s=paths[-1].read_text(encoding='utf-8')
        self.assertEqual(paths[-1].name[:2],'18')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text(encoding='utf-8') for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',s))-set(labels))
        self.assertNotRegex(s,r'\\(?:q?quad|b?sqcup)[A-Za-z]')
        for env in ('proof','przyklad','tikzpicture'):
            self.assertEqual(s.count('\\begin{'+env+'}'),s.count('\\end{'+env+'}'))
        for m in re.finditer(r'\\int',s):
            self.assertRegex(s[m.start():m.start()+160],r'^\\int_(?:\{|[0-9])')
            self.assertIn(r'\mathrm d',s[m.start():m.start()+250])
