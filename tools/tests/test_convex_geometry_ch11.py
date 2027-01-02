"""Exact face incidence, polar duality and normal fan regressions."""
from fractions import Fraction as Q
from itertools import product,combinations
from pathlib import Path
import re,unittest

ROOT=Path(__file__).resolve().parents[2]
DIR=ROOT/'chapters/pl/convex_geometry'
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def maxface(vertices,u):
    m=max(dot(v,u) for v in vertices)
    return frozenset(v for v in vertices if dot(v,u)==m)

class FaceLatticeTests(unittest.TestCase):
    def test_cube_faces_and_duality(self):
        for d in range(1,6):
            v=list(product((-1,1),repeat=d));w=[tuple(s*int(i==j) for j in range(d)) for i in range(d) for s in (-1,1)]
            faces={frozenset()}
            for choice in product((-1,0,1),repeat=d):
                f=frozenset(x for x in v if all(c==0 or c==x[i] for i,c in enumerate(choice)))
                faces.add(f)
                star=frozenset(y for y in w if all(dot(y,x)==1 for x in f))
                starstar=frozenset(x for x in v if all(dot(y,x)==1 for y in star))
                self.assertEqual(starstar,f)
                dim=sum(c==0 for c in choice)
                self.assertEqual(len(f),2**dim)
                self.assertEqual(len(star),d-dim)
            self.assertEqual(len(faces),3**d+1)

    def test_square_lattice_join_meet(self):
        v=list(product((-1,1),repeat=2))
        faces={frozenset()}|{maxface(v,u) for u in product((-1,0,1),repeat=2)}
        self.assertEqual(len(faces),10)
        for f,g in product(faces,repeat=2):
            self.assertIn(f&g,faces)
            upper=[h for h in faces if f|g<=h]
            join=frozenset.intersection(*upper)
            self.assertIn(join,faces)
            self.assertTrue(f|g<=join)

    def test_normal_cones_square(self):
        v=list(product((-1,1),repeat=2))
        for a,b in product(range(-10,11),repeat=2):
            f=maxface(v,(a,b))
            expected=frozenset(x for x in v if (a==0 or a*x[0]>0) and (b==0 or b*x[1]>0))
            self.assertEqual(f,expected)
            self.assertEqual(len(f),2**((a==0)+(b==0)))

    def test_face_normal_incidence(self):
        v=list(product((-1,1),repeat=3))
        dirs=list(product((-1,0,1),repeat=3))
        for a,b in product(dirs,repeat=2):
            f,g=maxface(v,a),maxface(v,b)
            # If one direction maximizes all vertices of f and g it maximizes their join.
            faces=[maxface(v,u) for u in dirs]
            join=frozenset.intersection(*[h for h in faces if f|g<=h])
            for u in dirs:
                h=maxface(v,u)
                self.assertEqual(f<=h and g<=h,join<=h)

    def test_polar_square_support(self):
        vertices=list(product((-1,1),repeat=2))
        for a,b in product(range(-12,13),repeat=2):
            u=(Q(a,12),Q(b,12))
            self.assertEqual(max(dot(u,v) for v in vertices),abs(u[0])+abs(u[1]))
            self.assertEqual(all(dot(u,v)<=1 for v in vertices),abs(u[0])+abs(u[1])<=1)

    def test_source_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:11];source=paths[-1].read_text(encoding='utf-8')
        self.assertEqual(paths[-1].name[:2],'11')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text(encoding='utf-8') for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',source))-set(labels))
        for env in ('proof','przyklad','tikzpicture'):
            self.assertEqual(source.count('\\begin{'+env+'}'),source.count('\\end{'+env+'}'))
        self.assertNotRegex(source,r'\\(?:q?quad)[A-Za-z]')
        self.assertNotIn(r'\int',source)

if __name__=='__main__':unittest.main()
