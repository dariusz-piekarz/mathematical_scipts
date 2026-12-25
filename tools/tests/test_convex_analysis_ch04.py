"""Finite exact checks for local regularity and boundary phenomena."""
from fractions import Fraction as Q
from itertools import product
from math import inf
from pathlib import Path
import re,unittest
DIR=Path(__file__).resolve().parents[2]/'chapters/pl/convex_analysis'

class ConvexRegularityTests(unittest.TestCase):
    def test_local_lipschitz_quadratic(self):
        for x0,R in product((Q(-2),Q(0),Q(3)),(Q(1,2),Q(1),Q(4))):
            M=(abs(x0)+R)**2
            L=4*(M-x0*x0)/R
            pts=[x0+Q(i,20)*R for i in range(-4,5)]
            for x,y in product(pts,repeat=2):
                self.assertGreaterEqual(x*x,2*x0*x0-M)
                self.assertLessEqual(abs(x*x-y*y),L*abs(x-y))

    def test_extrapolation_geometry(self):
        for x,y in product([Q(i,20) for i in range(-4,5)],repeat=2):
            if x==y:continue
            R=Q(1);h=y-x
            z=x+R*h/(2*abs(h));t=2*abs(h)/R
            self.assertTrue(abs(z)<R)
            self.assertTrue(0<t<1)
            self.assertEqual(y,(1-t)*x+t*z)

    def test_propagation_affine_identity(self):
        for x0,y,d,h in product((Q(-1),Q(0),Q(2)),(Q(-3),Q(1),Q(4)),(Q(1,2),Q(2)),(Q(-1,4),Q(1,4))):
            v=y+d*(y-x0);theta=d/(1+d)
            self.assertEqual(y+theta*h,theta*(x0+h)+(1-theta)*v)

    def test_cube_vertex_bound(self):
        # f(x,y)=x²+2y² on [-1,1]²; all vertex values 3.
        for x,y in product([Q(i,10) for i in range(-10,11)],repeat=2):
            weights=[(1+s*x)*(1+t*y)/4 for s,t in product((-1,1),repeat=2)]
            self.assertEqual(sum(weights),1)
            self.assertTrue(all(w>=0 for w in weights))
            self.assertLessEqual(x*x+2*y*y,3)

    def test_radial_boundary_perspective(self):
        for a,b,n in product((Q(1),Q(2)),(Q(-2),Q(0),Q(3)),range(1,20)):
            t=Q(1,n)
            self.assertEqual((t*b)**2/(t*a),t*b*b/a)
            self.assertEqual(t*t/(t*t),1)
        for n in range(1,25):
            x=Q(1,n*n)
            # -sqrt(x) at x=1/n² has slope modulus n relative to origin.
            self.assertEqual(Q(1,n)/x,n)

    def test_incomplete_space_counterexample(self):
        for n in range(1,100):
            x=Q(1,n)
            self.assertEqual(n*n*x*x,1)

    def test_source_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:4];s=paths[-1].read_text()
        self.assertEqual(paths[-1].name[:2],'04')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text() for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',s))-set(labels))
        self.assertNotRegex(s,r'\\(?:q?quad|b?sqcup)[A-Za-z]')
        for env in ('proof','przyklad','tikzpicture'):
            self.assertEqual(s.count('\\begin{'+env+'}'),s.count('\\end{'+env+'}'))
