"""Exact finite-grid, Cantor and Stieltjes models for ME-04."""
from fractions import Fraction as F
import random,itertools,unittest

def cells(Q):
    a,b,c,d=Q
    return {(x,y) for x in range(a,b) for y in range(c,d)}
def vol(Q):
    a,b,c,d=Q
    return max(0,b-a)*max(0,d-c)
def intersect(A,B):
    a,b,c,d=A;e,f,g,h=B
    return max(a,e),min(b,f),max(c,g),min(d,h)

class TestME04FiniteModels(unittest.TestCase):
    def test_grid_refinement_and_cover_cost(self):
        rng=random.Random(404)
        checks=0
        for n in range(512):
            W,H=rng.randrange(2,8),rng.randrange(2,8)
            xs=sorted({0,W,*[rng.randrange(1,W) for _ in range(3)]})
            ys=sorted({0,H,*[rng.randrange(1,H) for _ in range(3)]})
            P=[(a,b,c,d) for (a,b),(c,d) in itertools.product(zip(xs,xs[1:]),zip(ys,ys[1:]))]
            # An independently refined cover; add duplicate boxes to test
            # that each actual cover box is charged at most its own volume.
            X=sorted({0,W,*[rng.randrange(1,W) for _ in range(3)]})
            Y=sorted({0,H,*[rng.randrange(1,H) for _ in range(3)]})
            Q=[(a,b,c,d) for (a,b),(c,d) in itertools.product(zip(X,X[1:]),zip(Y,Y[1:]))]
            assert sum(map(vol,P))==W*H==sum(map(vol,Q))
            assert len(set().union(*(cells(p) for p in P)))==W*H
            for q in Q:
                assert sum(vol(intersect(p,q)) for p in P)==vol(q)
            for p in P:
                assert sum(vol(intersect(p,q)) for q in Q)==vol(p)
            Q+=Q[:rng.randrange(len(Q)+1)]
            for q in Q:assert sum(vol(intersect(p,q)) for p in P)<=vol(q)
            assert sum(vol(intersect(p,q)) for p in P for q in Q)>=W*H
            checks+=1
        self.assertEqual(checks,512)
    def test_cantor_prefix_fat_cantor_and_lipschitz(self):
        for n in range(1,11):
            prefixes=list(itertools.product((0,1),repeat=n))
            for eps in prefixes:
                a=sum(F(2*b,3**k) for k,b in enumerate(eps,1))
                b=a+F(1,3**n)
                c=sum(F(bit,2**k) for k,bit in enumerate(eps,1))
                assert a<b and 0<=a<=1 and b<=1
                assert c+F(1,2**n)<=1
            assert len(prefixes)*F(1,3**n)==F(2,3)**n
            prev=F(1,2**n)+F(1,2**(2*n-1))
            length=(prev-F(1,4**n))/2
            assert length==F(1,2**(n+1))+F(1,2**(2*n+1))
            assert length*2**n==F(1,2)+F(1,2**(n+1))
        for N,L in itertools.product(range(1,20),(0,1,2,5)):
            d=F(3,N)
            assert N*(d+2*d*d)*(2*L*d+2*d*d)==3*(1+2*d)*(2*L*d+2*d*d)
    def test_stieltjes_increment_models(self):
        rng=random.Random(504);checks=0
        for _ in range(32):
            points=list(range(-3,4));weights={p:rng.randrange(5) for p in points}
            def alpha(x):return sum(w for p,w in weights.items() if p<=x)-sum(w for p,w in weights.items() if p<=0)
            for u in range(-4,5):
                for v in range(u+1,6):
                    assert alpha(v)-alpha(u)==sum(w for p,w in weights.items() if u<p<=v)
                    for t in range(u+1,v):
                        assert alpha(v)-alpha(u)==alpha(t)-alpha(u)+alpha(v)-alpha(t)
                    checks+=1
            for p,w in weights.items():
                assert alpha(p)-alpha(F(2*p-1,2))==w
        self.assertEqual(checks,1440)
if __name__=="__main__":
    unittest.main()
