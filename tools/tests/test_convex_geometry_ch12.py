"""Exact combinatorial checks of cyclic polytopes, Euler and h-vectors."""
from itertools import combinations
from math import comb
from pathlib import Path
import re,unittest

ROOT=Path(__file__).resolve().parents[2]
DIR=ROOT/'chapters/pl/convex_geometry'
def cyclic_facets(n,d):
    out=[]
    for inds in combinations(range(n),d):
        I=set(inds);outside=[j for j in range(n) if j not in I]
        if all(sum(a<i<b for i in I)%2==0 for a,b in combinations(outside,2)):
            out.append(inds)
    return out

def cyclic_faces(n,d):
    f=[set() for _ in range(d+1)]
    for facet in cyclic_facets(n,d):
        for k in range(d+1):f[k].update(combinations(facet,k))
    return f

def h_from_f(f,d):
    return [sum((-1)**(j-i)*comb(d-i,d-j)*f[i] for i in range(j+1)) for j in range(d+1)]

class PolytopeCombinatoricsTests(unittest.TestCase):
    def test_euler_cube_and_simplex(self):
        for d in range(1,13):
            cube=[comb(d,k)*2**(d-k) for k in range(d+1)]
            simplex=[comb(d+1,k+1) for k in range(d+1)]
            self.assertEqual(sum((-1)**k*cube[k] for k in range(d)),1+(-1)**(d-1))
            self.assertEqual(sum((-1)**k*simplex[k] for k in range(d)),1+(-1)**(d-1))

    def test_gale_evenness_polynomial_signs(self):
        for d in range(2,7):
            for n in range(d+1,d+5):
                facets=set(cyclic_facets(n,d))
                for inds in combinations(range(n),d):
                    vals=[]
                    for j in range(n):
                        if j in inds:continue
                        value=1
                        for i in inds:value*=j-i
                        vals.append(value)
                    self.assertEqual(inds in facets,all(v>0 for v in vals) or all(v<0 for v in vals))

    def test_cyclic_face_and_h_counts(self):
        for d in range(2,7):
            for n in range(d+1,d+5):
                faces=cyclic_faces(n,d);f=list(map(len,faces));h=h_from_f(f,d)
                self.assertEqual(sum((-1)**(k-1)*f[k] for k in range(1,d+1)),1+(-1)**(d-1))
                self.assertEqual(h,h[::-1])
                for k in range(d//2+1):
                    self.assertEqual(f[k],comb(n,k));self.assertEqual(h[k],comb(n-d-1+k,k))
                for k in range(d+1):self.assertEqual(f[k],sum(comb(d-j,d-k)*h[j] for j in range(k+1)))

    def test_link_euler(self):
        for d,n in [(3,5),(4,6),(5,7)]:
            faces=[frozenset(x) for group in cyclic_faces(n,d) for x in group]
            for sigma in faces:
                self.assertEqual(sum((-1)**(len(face)-len(sigma)) for face in faces if sigma<=face),(-1)**(d-len(sigma)))

    def test_stacked_counts(self):
        for d in range(3,9):
            for n in range(d+1,d+15):
                steps=n-d-1
                for k in range(1,d-1):
                    self.assertEqual(comb(d+1,k+1)+steps*comb(d,k),comb(d,k)*n-k*comb(d+1,k+1))
                self.assertEqual(d+1+steps*(d-1),(d-1)*n-(d+1)*(d-2))

    def test_cyclic_example_and_upper_bound_four(self):
        faces=cyclic_faces(5,3);self.assertEqual([len(x) for x in faces[1:]],[5,9,6])
        self.assertNotIn((1,3),faces[2]) # zero-based indices 2 and 4
        for n in range(5,13):self.assertEqual(len(cyclic_facets(n,4)),n*(n-3)//2)

    def test_source_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:12];source=paths[-1].read_text(encoding='utf-8')
        self.assertEqual(paths[-1].name[:2],'12')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text(encoding='utf-8') for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',source))-set(labels))
        for env in ('proof','przyklad','tikzpicture'):
            self.assertEqual(source.count('\\begin{'+env+'}'),source.count('\\end{'+env+'}'))
        self.assertNotRegex(source,r'\\(?:q?quad)[A-Za-z]')
        self.assertNotIn(r'\int',source)

if __name__=='__main__':unittest.main()
