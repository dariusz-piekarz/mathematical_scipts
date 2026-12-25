"""Finite exact witnesses for minimax, saddle points and cover weights."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import math,re,unittest
DIR=Path(__file__).resolve().parents[2]/'chapters/pl/convex_analysis'

class MinimaxTests(unittest.TestCase):
    def test_matrix_game(self):
        val=lambda u,v:2*u*v+(1-u)*(1-v)
        w=Q(1,3)
        for u,v in product([Q(i,12) for i in range(13)],repeat=2):
            self.assertEqual(val(w,v),Q(2,3))
            self.assertEqual(val(u,w),Q(2,3))
            self.assertGreaterEqual(max(2*u,1-u),Q(2,3))
            self.assertLessEqual(min(2*v,1-v),Q(2,3))

    def test_matrix_game_grid(self):
        matrix=((3,-1),(0,2))
        grid=[Q(i,8) for i in range(9)]
        def v(u,w):return u*(3*w-(1-w))+(1-u)*(2*(1-w))
        a=max(min(v(u,w) for u in grid) for w in grid)
        b=min(max(v(u,w) for w in grid) for u in grid)
        self.assertLessEqual(a,b)

    def test_open_cover_weights(self):
        # [0,1] covered by [0,2/3) and (1/3,1].
        for i in range(31):
            s=Q(i,30);d1=max(0,Q(2,3)-s);d2=max(0,s-Q(1,3))
            self.assertGreater(d1+d2,0)
            a=d1/(d1+d2);b=d2/(d1+d2)
            self.assertEqual(a+b,1)
            if a>0:self.assertLess(s,Q(2,3))
            if b>0:self.assertGreater(s,Q(1,3))

    def test_noncompact_gap(self):
        for n in range(2,40):
            self.assertLess(Q(1,n)/(Q(1,n)+1),Q(1,2))
            self.assertGreater(Q(1)/(1+Q(1,n)),Q(1,2))

    def test_semicontinuity_gap(self):
        grid=[Q(i,5) for i in range(6)]
        phi=lambda x,y:int((x<1 and y==1) or (x==1 and y==0))
        self.assertEqual(max(min(phi(x,y) for x in grid) for y in grid),0)
        self.assertEqual(min(max(phi(x,y) for y in grid) for x in grid),1)
        for y in grid:
            for a,b in product(grid,repeat=2):
                self.assertLessEqual(phi((a+b)/2,y),max(phi(a,y),phi(b,y)))
        for x in grid:
            for a,b in product(grid,repeat=2):
                self.assertGreaterEqual(phi(x,(a+b)/2),min(phi(x,a),phi(x,b)))

    def test_nonconcave_gap(self):
        grid=[Q(i,5) for i in range(-5,6)]
        phi=lambda x,y:(x-y)**2
        self.assertEqual(max(min(phi(x,y) for x in grid) for y in grid),0)
        self.assertEqual(min(max(phi(x,y) for y in grid) for x in grid),1)

    def test_source_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:19];s=paths[-1].read_text()
        self.assertEqual(paths[-1].name[:2],'19')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text() for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',s))-set(labels))
        self.assertNotRegex(s,r'\\(?:q?quad|b?sqcup)[A-Za-z]')
        for env in ('proof','przyklad','tikzpicture'):
            self.assertEqual(s.count('\\begin{'+env+'}'),s.count('\\end{'+env+'}'))
