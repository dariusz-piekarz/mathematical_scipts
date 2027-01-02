"""Exact regressions of Carathéodory elimination and Radon partitions."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import re,unittest

ROOT=Path(__file__).resolve().parents[2]
CHAPTERS=ROOT/"chapters/pl/convex_geometry"

def combine(points,weights):
    return tuple(sum(w*p[j] for w,p in zip(weights,points)) for j in range(len(points[0])))

def n2(v):return sum(x*x for x in v)

class CaratheodoryRadonTests(unittest.TestCase):
    def test_affine_elimination_square(self):
        points=[(0,0),(2,0),(2,2),(0,2)]
        dep=(1,-1,1,-1)
        self.assertEqual(combine(points,dep),(0,0))
        for a,b,c in product(range(1,9),repeat=3):
            # Positive rational weights with arbitrary relative size.
            for d in (1,5,12):
                weights=[Q(w,a+b+c+d) for w in (a,b,c,d)]
                t=min(w/u for w,u in zip(weights,dep) if u>0)
                new=[w-t*u for w,u in zip(weights,dep)]
                self.assertEqual(sum(new),1)
                self.assertTrue(all(w>=0 for w in new))
                self.assertIn(0,new)
                self.assertEqual(combine(points,weights),combine(points,new))

    def test_conic_elimination(self):
        points=[(1,0),(0,1),(1,1)]
        dep=(1,1,-1)
        for a,b,c in product(range(1,7),repeat=3):
            weights=(Q(a,3),Q(b,3),Q(c,3))
            t=min(w/u for w,u in zip(weights,dep) if u>0)
            new=[w-t*u for w,u in zip(weights,dep)]
            self.assertTrue(all(w>=0 for w in new))
            self.assertIn(0,new)
            self.assertEqual(combine(points,weights),combine(points,new))

    def test_radon_partition_diagonals_and_inside(self):
        for a,b in product(range(1,12),repeat=2):
            pts=[(0,0),(a,0),(a,b),(0,b)]
            self.assertEqual(combine([pts[0],pts[2]],[Q(1,2)]*2),
                             combine([pts[1],pts[3]],[Q(1,2)]*2))
        pts=[(0,0),(3,0),(0,3)]
        for a,b in product(range(1,12),repeat=2):
            if a+b>=12:continue
            w=(1-Q(a+b,12),Q(a,12),Q(b,12))
            x=combine(pts,w)
            dep=tuple(w)+(-1,)
            self.assertEqual(sum(dep),0)
            self.assertEqual(combine(pts+[x],dep),(0,0))

    def test_approximation_variance_identity(self):
        pts=[(-1,0),(1,0),(0,1)]
        for a,b,c in product(range(1,4),repeat=3):
            lam=[Q(w,a+b+c) for w in (a,b,c)]
            x=combine(pts,lam)
            for m in (1,2,3,4):
                moment=Q(0);best=None
                for indices in product(range(3),repeat=m):
                    weight=Q(1)
                    for i in indices:weight*=lam[i]
                    y=combine([pts[i] for i in indices],[Q(1,m)]*m)
                    err=n2(tuple(u-v for u,v in zip(x,y)))
                    moment+=weight*err
                    best=err if best is None else min(best,err)
                theoretical=(sum(w*n2(p) for w,p in zip(lam,pts))-n2(x))/m
                self.assertEqual(moment,theoretical)
                self.assertLessEqual(best,Q(1,m))

    def test_compact_cone_not_closed(self):
        for k in range(1,201):
            p=(Q(1,k),Q(1,k*k))
            self.assertEqual(tuple(k*v for v in p),(1,Q(1,k)))

    def test_structure(self):
        paths=sorted(CHAPTERS.glob("0[1234567]-*.tex"))
        source=paths[-1].read_text(encoding="utf-8")
        labels=re.findall(r"\\label\{([^{}]+)\}","\n".join(p.read_text(encoding="utf-8") for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r"\\(?:ref|eqref)\{([^{}]+)\}",source))-set(labels))
        self.assertEqual(source.count(r"\begin{proof}"),source.count(r"\end{proof}"))
        self.assertEqual(source.count(r"\begin{przyklad}"),source.count(r"\end{przyklad}"))
        self.assertEqual(source.count(r"\begin{tikzpicture}"),2)
        self.assertNotRegex(source,r"\\(?:q?quad)[A-Za-z]")
        self.assertNotIn(r"\int",source)

if __name__=="__main__":
    unittest.main()
