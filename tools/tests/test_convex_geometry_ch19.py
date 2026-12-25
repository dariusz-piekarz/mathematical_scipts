"""Exact checks for mixed volumes and mixed surface measures."""
from fractions import Fraction as Q
from itertools import product, permutations
from math import factorial
from pathlib import Path
import unittest,re

ROOT=Path(__file__).resolve().parents[2]
DIR=ROOT/'chapters/pl/convex_geometry'

def mixed_boxes(boxes):
    d=len(boxes)
    return sum(__import__('math').prod(boxes[i][p[i]] for i in range(d)) for p in permutations(range(d)))/Q(factorial(d))

class MixedVolumeTests(unittest.TestCase):
    def test_rectangle_mixed_area(self):
        for a,b,c,e in product(range(1,5),repeat=4):
            self.assertEqual(mixed_boxes([(a,b),(c,e)]),Q(a*e+b*c,2))
            self.assertEqual(mixed_boxes([(a,b),(c,e)]),mixed_boxes([(c,e),(a,b)]))

    def test_multilinearity_monotonicity_boxes(self):
        for a,b,c in product(product(range(1,3),repeat=3),repeat=3):
            s=tuple(x+y for x,y in zip(a,b))
            self.assertEqual(mixed_boxes([s,b,c]),mixed_boxes([a,b,c])+mixed_boxes([b,b,c]))
            self.assertGreaterEqual(mixed_boxes([s,b,c]),mixed_boxes([a,b,c]))
            self.assertEqual(mixed_boxes([a,a,a]),a[0]*a[1]*a[2])

    def test_facet_measure_first_variation(self):
        # For an axis-aligned box, direction weights for +/-e_i
        # are each the product of the other side lengths.
        for a,b,c in product(range(1,5),repeat=3):
            for x,y,z in product(range(1,3),repeat=3):
                lhs=3*mixed_boxes([(x,y,z),(a,b,c),(a,b,c)])
                rhs=x*b*c+y*a*c+z*a*b
                self.assertEqual(lhs,rhs)
                self.assertEqual(sum((b*c,-b*c,a*c,-a*c,a*b,-a*b)),0)

    def test_mixed_segments_determinant(self):
        for a,b,c,d in product(range(-2,3),repeat=4):
            expected=Q(abs(a*d-b*c),2)
            for s,t in ((Q(1,2),Q(1,3)),(Q(2),Q(3))):
                p=(s*a,s*b);q=(t*c,t*d)
                vertices=[(0,0),p,(p[0]+q[0],p[1]+q[1]),q]
                area=abs(sum(x*y2-y*x2 for (x,y),(x2,y2) in zip(vertices,vertices[1:]+vertices[:1])))/2
                self.assertEqual(area/(2*s*t),expected)

    def test_intrinsic_coefficients_boxes(self):
        from math import pi
        for a,b in product(range(1,6),repeat=2):
            mixed=Q(a+b)
            for t in (Q(1,2),Q(1),Q(2)):
                # Separate the four edge strips and four quarter disks.
                strips=sum(length*t for length in (a,b,a,b))
                quarters=4*pi*float(t)**2/4
                self.assertAlmostEqual(a*b+strips+quarters,a*b+2*mixed*t+pi*float(t)**2)

    def test_source_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:19];s=paths[-1].read_text(encoding='utf-8')
        self.assertEqual(paths[-1].name[:2],'19')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text(encoding='utf-8') for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',s))-set(labels))
        self.assertNotRegex(s,r'\\(?:q?quad|b?sqcup)[A-Za-z]')
        for env in ('proof','przyklad','tikzpicture'):
            self.assertEqual(s.count('\\begin{'+env+'}'),s.count('\\end{'+env+'}'))
        for m in re.finditer(r'\\int',s):
            self.assertRegex(s[m.start():m.start()+160],r'^\\int_(?:\{|[0-9])')
            self.assertIn(r'\mathrm d',s[m.start():m.start()+250])
