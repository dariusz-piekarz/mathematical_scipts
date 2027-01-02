"""Finite exact regressions for colorful and fractional Helly and Tverberg."""
from fractions import Fraction as Q
from itertools import product,combinations
from pathlib import Path
import math,re,unittest

ROOT=Path(__file__).resolve().parents[2]
CHAPTERS=ROOT/'chapters/pl/convex_geometry'

def center(intervals):
    a=max(x[0] for x in intervals);b=min(x[1] for x in intervals)
    if a>b:return None
    return min(max(0,a),b)

class TverbergTests(unittest.TestCase):
    def test_colorful_caratheodory_example(self):
        pts=[(2,0),(0,2),(-1,-1)];weights=[Q(1,4),Q(1,4),Q(1,2)]
        self.assertEqual(tuple(sum(w*p[j] for w,p in zip(weights,pts)) for j in range(2)),(0,0))
        self.assertTrue(all(sum(p)==2 for p in [(2,0),(0,2),(1,1)]))

    def test_tensor_block_identity(self):
        for d in range(1,6):
            for r in range(2,7):
                for t in range(-4,5):
                    # Each block's weighted average is q; last coordinate is 1/r.
                    q=tuple(t+j for j in range(d));groups=[]
                    for j in range(r):
                        u=tuple(j+k+1 for k in range(d))
                        groups.append([tuple(x+y for x,y in zip(q,u))+(1,),tuple(x-y for x,y in zip(q,u))+(1,)])
                    block_sums=[]
                    for j in range(r-1):
                        plus=tuple(sum(Q(p[k],2*r) for p in groups[j]) for k in range(d+1))
                        minus=tuple(sum(Q(p[k],2*r) for p in groups[-1]) for k in range(d+1))
                        block_sums.append(tuple(a-b for a,b in zip(plus,minus)))
                        self.assertEqual(plus,tuple(Q(x,r) for x in q)+(Q(1,r),))
                    self.assertTrue(all(all(x==0 for x in b) for b in block_sums))

    def test_tverberg_sharp_barycentric_neighborhoods(self):
        for d in range(1,9):
            eps=Q(1,2*(d+1))
            for r in range(2,7):
                groups=[]
                for k in range(d+1):
                    g=[]
                    for t in range(1,r):
                        a=eps*Q(t,r)
                        p=[Q(0)]*(d+1);p[k]=1-a;p[(k+1)%(d+1)]=a
                        g.append(tuple(p))
                        self.assertGreater(p[k],1-eps)
                        self.assertTrue(all(x<eps for j,x in enumerate(p) if j!=k))
                        self.assertEqual(sum(p),1)
                    groups+=g
                self.assertEqual(len(set(groups)),(r-1)*(d+1))

    def test_nearest_point_determination_intervals(self):
        intervals=list(combinations(range(-3,4),2))+[(0,0),(2,2)]
        for a,b,c in combinations(intervals,3):
            p=center([a,b,c])
            if p is not None:self.assertIn(p,[center([i]) for i in (a,b,c)])

    def test_colorful_helly_intervals(self):
        intervals=list(combinations(range(-2,3),2))
        families=list(combinations(intervals,2))
        for f,g in product(families,repeat=2):
            if all(center([a,b]) is not None for a,b in product(f,g)):
                self.assertTrue(center(f) is not None or center(g) is not None)

    def test_fractional_helly_exact_counts(self):
        intervals=list(combinations(range(-2,4),2));n=4
        for f in combinations(intervals,n):
            pairs=sum(center([f[i],f[j]]) is not None for i,j in combinations(range(n),2))
            if not pairs:continue
            alpha=Q(pairs,math.comb(n,2))
            bound=1+math.ceil(alpha*(n-1)/2)
            depth=max(sum(a<=p<=b for a,b in f) for p in range(-2,4))
            self.assertGreaterEqual(depth,bound)

    def test_fractional_example_count(self):
        self.assertEqual(math.comb(10,3),120)
        self.assertEqual(2+math.ceil(Q(1,2)*Q(8,3)),4)
        self.assertEqual(math.comb(9,3),84)

    def test_source_structure(self):
        paths=sorted(CHAPTERS.glob('0[123456789]-*.tex'));source=paths[-1].read_text(encoding='utf-8')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text(encoding='utf-8') for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\(?:ref|eqref)\{([^{}]+)\}',source))-set(labels))
        for env in ('proof','przyklad','tikzpicture'):
            self.assertEqual(source.count('\\begin{'+env+'}'),source.count('\\end{'+env+'}'))
        self.assertNotRegex(source,r'\\(?:q?quad)[A-Za-z]')
        self.assertNotIn(r'\int',source)

if __name__=='__main__':unittest.main()
