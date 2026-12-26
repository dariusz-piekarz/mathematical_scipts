"""Exact witnesses and variance checks for Helly, Jung and centerpoints."""
from fractions import Fraction as Q
from itertools import product,combinations
from pathlib import Path
import re,unittest

ROOT=Path(__file__).resolve().parents[2]
CHAPTERS=ROOT/'chapters/pl/convex_geometry'
def norm2(x): return sum(t*t for t in x)
def diff(x,y): return tuple(a-b for a,b in zip(x,y))

class HellyJungTests(unittest.TestCase):
    def test_sharp_helly_halfspaces(self):
        for d in range(1,13):
            for i in range(d+1):
                x=tuple(-int(i==j) for j in range(d))
                memberships=[t>=0 for t in x]+[sum(x)<=-1]
                self.assertEqual(memberships,[j!=i for j in range(d+1)])

    def test_three_disks_exact_squared_distances(self):
        # Coordinates (x,y sqrt(3)), so all computations are rational.
        pts=[(0,0),(2,0),(1,1)]
        def dist2(x,y):return (x[0]-y[0])**2+3*(x[1]-y[1])**2
        for i,j in combinations(range(3),2):
            x,y=pts[i],pts[j]
            self.assertEqual(dist2(x,y),4)
            q=tuple(Q(a+b,2) for a,b in zip(x,y))
            self.assertEqual(dist2(x,q),1)
            self.assertEqual(dist2(y,q),1)
            k=3-i-j
            self.assertEqual(dist2(pts[k],q),3)

    def test_jung_sharp_simplex(self):
        for d in range(1,12):
            pts=[tuple(Q(int(i==j))-Q(1,d+1) for j in range(d+1)) for i in range(d+1)]
            for p in pts:
                self.assertEqual(sum(p),0)
                self.assertEqual(norm2(p),Q(d,d+1))
            for a,b in combinations(pts,2):self.assertEqual(norm2(diff(a,b)),2)
            for t in range(-9,10):
                c=(Q(t,3),Q(-t,3))+(Q(0),)*(d-1)
                self.assertEqual(sum(norm2(diff(p,c)) for p in pts)/(d+1),Q(d,d+1)+norm2(c))

    def test_weighted_variance_identity(self):
        pts=[(1,2),(-2,1),(3,-1)]
        for a,b,c in product(range(1,9),repeat=3):
            weights=[Q(w,a+b+c) for w in (a,b,c)]
            mean=tuple(sum(w*p[j] for w,p in zip(weights,pts)) for j in range(2))
            lhs=sum(weights[i]*weights[j]*norm2(diff(pts[i],pts[j])) for i,j in product(range(3),repeat=2))
            rhs=2*sum(w*norm2(diff(p,mean)) for w,p in zip(weights,pts))
            self.assertEqual(lhs,rhs)
            self.assertGreaterEqual(sum(w*w for w in weights),Q(1,3))

    def test_centerpoint_complement_bound(self):
        for d in range(1,9):
            for n in range(1,101):
                missing=(n-1)//(d+1)
                self.assertLess((d+1)*missing,n)
                self.assertLess(Q(missing),Q(n,d+1))
                self.assertGreaterEqual(Q(missing+1),Q(n,d+1))

    def test_centerpoint_sharp_barycentric(self):
        for d in range(1,8):
            for a,b in product(range(5),repeat=2):
                w=[a,b]+[1]*(d-1)
                if sum(w)==0:continue
                lam=[Q(x,sum(w)) for x in w]
                i=next(i for i,x in enumerate(lam) if x>0)
                self.assertEqual([Q(int(i==j))>=lam[i] for j in range(d+1)],[i==j for j in range(d+1)])

    def test_source_structure(self):
        paths=sorted(CHAPTERS.glob('0[12345678]-*.tex'))
        source=paths[-1].read_text(encoding='utf-8')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text(encoding='utf-8') for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\(?:ref|eqref)\{([^{}]+)\}',source))-set(labels))
        for env in ('proof','przyklad','tikzpicture'):
            self.assertEqual(source.count('\\begin{'+env+'}'),source.count('\\end{'+env+'}'))
        self.assertNotRegex(source,r'\\(?:q?quad)[A-Za-z]')
        self.assertNotIn(r'\int',source)

if __name__=='__main__':unittest.main()
