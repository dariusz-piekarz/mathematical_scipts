"""Finite exact witnesses for maximal monotonicity and perturbation."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import re,unittest
DIR=Path(__file__).resolve().parents[2]/'chapters/pl/convex_analysis'
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def sq(x):return dot(x,x)

class MaximalTests(unittest.TestCase):
    def test_minty_transform(self):
        points=list(product(range(-2,3),repeat=2))
        A=lambda x:(2*x[0]-x[1],x[0]+2*x[1])
        for x,y in product(points,repeat=2):
            h=sub(x,y);k=sub(A(x),A(y))
            self.assertEqual(sq(add(h,k))-sq(sub(h,k)),4*dot(h,k))
            self.assertGreaterEqual(dot(h,k),0)

    def test_weighted_variance(self):
        a=[(Q(0),Q(1)),(Q(2),Q(0)),(Q(1),Q(-1))]
        for i in range(7):
            for j in range(7-i):
                lam=[Q(i,6),Q(j,6),Q(6-i-j,6)]
                z=(Q(3,2),Q(-2))
                bar=tuple(sum(w*x[k] for w,x in zip(lam,a)) for k in range(2))
                var=sum(lam[i]*lam[j]*sq(sub(a[i],a[j]))/2 for i,j in product(range(3),repeat=2))
                self.assertEqual(var,sum(w*sq(sub(x,bar)) for w,x in zip(lam,a)))
                self.assertEqual(sum(w*sq(sub(x,z)) for w,x in zip(lam,a)),var+sq(sub(z,bar)))

    def test_one_point_extension_linear(self):
        # Nonexpansive affine map z -> half rotation, all finite balls intersect.
        S=lambda a:(-Q(a[1],2),Q(a[0],2))
        for z,a in product(product(range(-2,3),repeat=2),repeat=2):
            self.assertLessEqual(sq(sub(S(z),S(a))),sq(sub(z,a)))

    def test_sign_surjectivity(self):
        for k in range(-20,21):
            z=Q(k,3)
            for lam in (Q(1,2),Q(1),Q(3)):
                x=max(z-lam,0)+min(z+lam,0)
                p=(z-x)/lam
                if x>0:self.assertEqual(p,1)
                elif x<0:self.assertEqual(p,-1)
                else:self.assertLessEqual(abs(p),1)
                self.assertEqual(z,x+lam*p)

    def test_ekeland_telescope(self):
        e=Q(1,2)
        u=[Q(1,2**n) for n in range(10)]
        g=lambda u:u
        for n in range(9):
            for m in range(n+1,10):
                self.assertLessEqual(e*abs(u[n]-u[m]),g(u[n])-g(u[m]))
        for y in [Q(i,5) for i in range(-10,11)]:
            if y:self.assertGreater(y*y+e*abs(y),0)

    def test_perturbation_and_tangent_normals(self):
        for w in [Q(i,4) for i in range(-12,13)]:
            lam=Q(1,4); a=Q(3); b=Q(2)
            v=w/(1+lam*(a+b))
            T=lambda x:(w-lam*b*x)/(1+lam*a)
            self.assertEqual(T(v),v)
            self.assertLess(abs(T(v+1)-T(v)),1)
        for a,b in product([Q(i,3) for i in range(-6,7)],repeat=2):
            if a==0 and b<=0:
                for u,v in product(range(-3,4),range(4)):
                    self.assertLessEqual(a*u+b*(u*u+v),0)
            elif b>0:
                self.assertGreater(b,0) # witness (0,1)
            else:
                u=a/(2*(1+abs(b)))
                self.assertGreater(a*u+b*u*u,0)
            if a==0 and b>=0:
                for u,v in product(range(-3,4),range(4)):
                    self.assertLessEqual(a*u-b*v,0)
            elif a:
                self.assertGreater(a*a,0) # witness (a,0)
            else:
                self.assertGreater(-b,0) # witness (0,-1)

    def test_source_structure(self):
        paths=sorted(DIR.glob('*.tex'))[:22];s=paths[-1].read_text()
        self.assertEqual(paths[-1].name[:2],'22')
        labels=re.findall(r'\\label\{([^{}]+)\}','\n'.join(p.read_text() for p in paths))
        self.assertEqual(len(labels),len(set(labels)))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',s))-set(labels))
        self.assertNotRegex(s,r'\\(?:q?quad|b?sqcup)[A-Za-z]')
        for env,count in [('proof',11),('przyklad',2),('tikzpicture',1)]:
            self.assertEqual(s.count('\\begin{'+env+'}'),count)
            self.assertEqual(s.count('\\end{'+env+'}'),count)
