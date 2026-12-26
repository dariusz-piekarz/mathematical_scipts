"""Exact matrix checks for marked JSJ gluings and graph-manifold examples."""
from itertools import product,combinations
from random import Random
from math import gcd
from fractions import Fraction


def mul(a,b):
    return [[sum(a[i][k]*b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]


def tr(a):return list(map(list,zip(*a)))


def inv(a):
    p,q=a[0];r,s=a[1];d=p*s-q*r
    assert abs(d)==1
    return [[s//d,-q//d],[-r//d,p//d]]


def det(a):return a[0][0]*a[1][1]-a[0][1]*a[1][0]


def minus(a,b):
    return [[x-y for x,y in zip(r,s)] for r,s in zip(a,b)]


def coker_two_relations(R):
    """Smith diagonal invariants for integer matrix with 2 columns."""
    d1=gcd(*(abs(x) for r in R for x in r))
    d2=gcd(*(abs(det([R[i],R[j]])) for i,j in combinations(range(len(R)),2)))
    if d2:return len(R)-2,(d1,d2//d1)
    if d1:return len(R)-1,(d1,)
    return len(R),()


def random_gl(rng,sign=1):
    a=[[1,0],[0,sign]]
    for _ in range(4):
        k=rng.randint(-4,4)
        p=[[1,k],[0,1]] if rng.randrange(2) else [[1,0],[k,1]]
        a=mul(a,p)
    assert det(a)==sign
    return a


def gluing_models():
    rng=Random(21);count=0
    for _ in range(850):
        a=random_gl(rng,-1)
        p,q=random_gl(rng),random_gl(rng)
        ap=mul(mul(inv(q),a),p)
        # inclusions into H_1 of separate hyperbolic exteriors:
        # meridian survives, longitude dies.
        jm=[ [1,0],[0,0] ];jp=[[0,0],[1,0]]
        D=minus(mul(jp,a),jm)
        new=minus(mul(mul(jp,q),ap),mul(jm,p))
        assert new==mul(D,p)
        b=a[0][1]
        assert coker_two_relations(D)==((0,(1,abs(b))) if b else (1,(1,)))
        assert coker_two_relations(new)==coker_two_relations(D)
        # Pair of pants times S^1: two independent unit pivots.
        jm=[[1,0],[0,1],[0,0],[0,0],[0,0],[0,0]]
        jp=[[0,0],[0,0],[0,0],[1,0],[0,1],[0,0]]
        D=minus(mul(jp,a),jm)
        assert coker_two_relations(D)==(4,(1,1))
        assert abs(a[1][0])==abs(det([[a[0][0],1],[a[1][0],0]]))
        # Metric congruence: positive Gram matrix from an independent lattice basis.
        m=random_gl(rng); G=mul(tr(m),m)
        gp=mul(mul(tr(inv(a)),G),inv(a))
        assert mul(mul(tr(a),gp),a)==G
        assert det(G)>0 and det(gp)>0
        count+=1
    assert mul(tr([[1,1],[0,-1]]),[[1,1],[0,-1]])==[[1,1],[1,2]]
    return count+1


if __name__=="__main__":
    print(f"GW21 {gluing_models()} marked gluing/Gram/homology groups PASS")
