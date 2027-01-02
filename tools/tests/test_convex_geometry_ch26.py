"""Finite exact checks for valuations and Ehrhart theory."""
from fractions import Fraction as Q
from itertools import product
from math import comb, gcd
from pathlib import Path
import re, unittest

DIR=Path(__file__).resolve().parents[2]/'chapters/pl/convex_geometry'

def det(a,b):
    return a[0]*b[1]-a[1]*b[0]

def sub(a,b):
    return (a[0]-b[0],a[1]-b[1])

def ternary(p,vertices,m):
    a,b,c=[(m*v[0],m*v[1]) for v in vertices]
    u,v=sub(b,a),sub(c,a)
    D=det(u,v)
    x,y=Q(det(sub(p,a),v),D),Q(det(u,sub(p,a)),D)
    return 1-x-y,x,y

def points(vertices,m,interior=False):
    xx=[m*v[0] for v in vertices]; yy=[m*v[1] for v in vertices]
    predicate=(lambda x:x>0) if interior else (lambda x:x>=0)
    return sum(all(predicate(q) for q in ternary(p,vertices,m))
               for p in product(range(min(xx),max(xx)+1),range(min(yy),max(yy)+1)))

def binom_poly(x,r):
    a=Q(1)
    for i in range(r):
        a*=Q(x-i,i+1)
    return a

class ValuationEhrhartTests(unittest.TestCase):
    def test_intrinsic_rectangles_split(self):
        for a,b,h in product(range(1,6),repeat=3):
            def vals(w,h): return (1,w+h,w*h)
            U,L,K,I=vals(a+b,h),vals(b,h),vals(a,h),(1,h,0)
            self.assertEqual(tuple(x+y for x,y in zip(U,I)),tuple(x+y for x,y in zip(K,L)))

    def test_ball_coefficient_interpolation(self):
        for d in range(1,8):
            # Divide each coefficient by its nonzero value on the unit ball.
            coeff=[Q((-1)**j*(j+1),j+2) for j in range(d+1)]
            xs=list(range(1,d+2))
            ys=[sum(c*x**j for j,c in enumerate(coeff)) for x in xs]
            for x in range(0,d+4):
                val=Q(0)
                for i,xi in enumerate(xs):
                    li=Q(1)
                    for xj in xs:
                        if xi!=xj:li*=Q(x-xj,xi-xj)
                    val+=ys[i]*li
                self.assertEqual(val,sum(c*x**j for j,c in enumerate(coeff)))

    def test_simplex_standard(self):
        for d in range(1,5):
            for m in range(1,7):
                self.assertEqual(sum(sum(v)<=m for v in product(range(m+1),repeat=d)),comb(m+d,d))
                self.assertEqual(sum(sum(v)<m for v in product(range(1,m+1),repeat=d)),binom_poly(m-1,d))

    def test_triangles_fundamental_parallelepiped_and_reciprocity(self):
        for u,v in product(product(range(-1,3),repeat=2),repeat=2):
            D=det(u,v)
            if not D:continue
            tr=[(0,0),u,v]
            h=[0,0,0]
            for x,y,j in product(range(-4,7),range(-4,7),range(3)):
                # For p=(x,y,j), find coefficients in (0,0,1),(u,1),(v,1).
                a,b=Q(det((x,y),v),D),Q(det(u,(x,y)),D)
                ts=(j-a-b,a,b)
                if all(0<=t<1 for t in ts):h[j]+=1
            self.assertEqual(h[0],1)
            self.assertEqual(sum(h),abs(D))
            E=lambda m:sum(h[j]*binom_poly(m+2-j,2) for j in range(3))
            self.assertEqual(E(0),1)
            for m in (1,2,3):
                self.assertEqual(E(m),points(tr,m))
                self.assertEqual(E(-m),points(tr,m,True))
            boundary=sum(gcd(abs(a[0]-b[0]),abs(a[1]-b[1])) for a,b in zip(tr,tr[1:]+tr[:1]))
            self.assertEqual(Q(abs(D),2),E(-1)+Q(boundary,2)-1)

    def test_rectangle_triangulation_closed_and_open(self):
        for a,b,m in product(range(1,5),range(1,5),range(1,4)):
            S=((0,0),(a,0),(a,b));T=((0,0),(a,b),(0,b))
            e=gcd(a,b)*m+1
            left=points(S,m)+points(T,m)-e
            self.assertEqual(left,(a*m+1)*(b*m+1))
            internal=points(S,m,True)+points(T,m,True)+(e-2)
            self.assertEqual(internal,(a*m-1)*(b*m-1))
            self.assertEqual(left-internal,2*(a+b)*m)

    def test_local_euler_cofaces_square(self):
        vertices=[(0,),(1,),(2,),(3,)]
        edges=[(0,1),(1,2),(2,3),(0,3),(0,2)]
        triangles=[(0,1,2),(0,2,3)]
        complex_=vertices+edges+triangles
        for t in complex_:
            total=sum((-1)**(len(s)-1) for s in complex_ if set(t)<=set(s))
            self.assertEqual(total,int(t in [(0,2),*triangles]))

    def test_normalized_line_segment(self):
        for a,b,m in product(range(1,8),range(1,8),range(1,5)):
            g=gcd(a,b)
            count=sum(b*x==a*y for x in range(a*m+1) for y in range(b*m+1))
            self.assertEqual(count,g*m+1)

    def test_source_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:26]
        src=paths[-1].read_text()
        self.assertEqual(paths[-1].name[:2],'26')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text() for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',src))-set(labels))
        self.assertNotRegex(src,r'\\(?:q?quad|b?sqcup)[A-Za-z]')
        self.assertNotRegex(src,r'\\int(?:[^a-zA-Z]|$)')
        for env in ('proof','przyklad','tikzpicture'):
            self.assertEqual(src.count('\\begin{'+env+'}'),src.count('\\end{'+env+'}'))
        for label in ('gwy:thm:hadwiger-valuation','gwy:thm:ehrhart-polynomial','gwy:thm:ehrhart-macdonald','gwy:cor:pick-theorem'):
            self.assertIn(label,labels)
        self.assertIn('10.1112/S0025579300014625',src)
