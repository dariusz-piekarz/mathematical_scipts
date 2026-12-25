"""Exact arithmetic witnesses for the Minkowski–Weyl construction."""
from fractions import Fraction as Q
from itertools import product,combinations
from pathlib import Path
import re,unittest

ROOT=Path(__file__).resolve().parents[2]
DIR=ROOT/'chapters/pl/convex_geometry'
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def comb(points,weights):return tuple(sum(w*p[j] for p,w in zip(points,weights)) for j in range(len(points[0])))

class MinkowskiWeylTests(unittest.TestCase):
    def test_triangle_and_segment_representations(self):
        for a,b in product(range(13),repeat=2):
            x,y=Q(a,12),Q(b,12)
            if x+y>1:continue
            self.assertEqual(comb([(0,0),(1,0),(0,1)],[1-x-y,x,y]),(x,y))

    def test_halfspace_cut_flow(self):
        # ell is first coordinate; two positive and two negative generators.
        pos=[(2,1),(3,-1)];neg=[(-1,4),(-4,-2)];zero=(0,5)
        for lp0,lp1,ln0,ln1 in product(range(5),repeat=4):
            lp=[lp0,lp1];ln=[ln0,ln1]
            a=[u*v[0] for u,v in zip(lp,pos)];b=[-u*v[0] for u,v in zip(ln,neg)]
            A,B=sum(a),sum(b)
            if A>B:continue
            x=comb(pos+neg+[zero],lp+ln+[2])
            if B==0:
                self.assertEqual(x,(0,10));continue
            new=[];weights=[]
            for i,j in product(range(2),repeat=2):
                w=tuple(Q(pos[i][k],pos[i][0])+Q(neg[j][k],-neg[j][0]) for k in range(2))
                new.append(w);weights.append(Q(a[i]*b[j],B));self.assertEqual(w[0],0)
            for j in range(2):
                new.append(neg[j]);weights.append(Q(b[j],-neg[j][0])*(1-Q(A,B)))
            new.append(zero);weights.append(2)
            self.assertTrue(all(w>=0 for w in weights))
            self.assertEqual(comb(new,weights),x)
            self.assertLessEqual(x[0],0)

    def test_homogeneous_slice(self):
        for i,j in product(range(13),repeat=2):
            # Generators (0,0,2), (6,6,3), (0,1,0); weights give last coord 1.
            a=Q(i,12);b=Q(j,3)
            z=comb([(0,0,2),(6,6,3),(0,1,0)],[(1-a)/2,a/3,b])
            self.assertEqual(z,(2*a,2*a+b,1))
            self.assertEqual(z[:2],comb([(0,0),(2,2),(0,1)],[1-a,a,b]))
            self.assertTrue(0<=z[0]<=2 and z[1]>=z[0])

    def test_active_rank_square(self):
        A=[(1,0),(-1,0),(0,1),(0,-1)]
        for i,j in product(range(-4,5),repeat=2):
            x=(Q(i,4),Q(j,4));active=[a for a in A if dot(a,x)==1]
            rank2=any(a[0]*b[1]!=a[1]*b[0] for a,b in combinations(active,2))
            self.assertEqual(rank2,abs(x[0])==abs(x[1])==1)

    def test_recession_and_strip(self):
        for i,j,k in product(range(5),range(-5,6),range(5)):
            x=(Q(i,4),Q(j));u=(0,k)
            y=tuple(a+b for a,b in zip(x,u));self.assertTrue(0<=y[0]<=1)
            a=(x[0],x[1]-1);b=(x[0],x[1]+1)
            self.assertEqual(comb([a,b],[Q(1,2),Q(1,2)]),x)
            self.assertNotEqual(a,b)

    def test_affine_images(self):
        for i,j in product(range(9),repeat=2):
            a=Q(i,8);t=Q(j,2);x=(2*a,2*a+t)
            # F(x,y)=3x-y+5 -> F(v1)=5, F(v2)=9, B(w)=-1.
            self.assertEqual(3*x[0]-x[1]+5,(1-a)*5+a*9-t)

    def test_source_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:10];source=paths[-1].read_text(encoding='utf-8')
        self.assertEqual(paths[-1].name[:2],'10')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text(encoding='utf-8') for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\(?:ref|eqref)\{([^{}]+)\}',source))-set(labels))
        for env in ('proof','przyklad','tikzpicture'):
            self.assertEqual(source.count('\\begin{'+env+'}'),source.count('\\end{'+env+'}'))
        self.assertNotRegex(source,r'\\(?:q?quad)[A-Za-z]')
        self.assertNotIn(r'\int',source)

if __name__=='__main__':unittest.main()
