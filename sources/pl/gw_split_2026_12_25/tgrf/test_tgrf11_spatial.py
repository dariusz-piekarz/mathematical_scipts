"""Exact finite geometric checks for straight-line K6 and constituent links."""
from itertools import combinations
from random import Random
from fractions import Fraction

def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def det(a,b,c):
    return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
def generic(points):
    return all(det(sub(b,a),sub(c,a),sub(d,a))!=0 for a,b,c,d in combinations(points,4))
def intersects(A,B,C,D,E):
    """Interior of triangle ABC intersected by interior of segment DE."""
    a,b,c=sub(B,A),sub(C,A),sub(D,E)
    q=sub(D,A)
    den=det(a,b,c)
    if den==0:return False
    x=Fraction(det(q,b,c),den)
    y=Fraction(det(a,q,c),den)
    t=Fraction(det(a,b,q),den)
    return 0<x and 0<y and x+y<1 and 0<t<1

V=set(range(6))
pairs=[({0,*T},V-{0,*T}) for T in combinations(range(1,6),2)]
def counts(P):
    return [sum(intersects(*(P[i] for i in sorted(C)),*(P[j] for j in e))
                for e in combinations(sorted(D),2)) for C,D in pairs]

def test():
    # Moment curve ordered vertices: exact intersection table.
    P=[(i,i*i,i*i*i) for i in range(1,7)]
    assert generic(P)
    assert counts(P)==[0,0,0,0,0,1,2,0,2,0]
    rng=Random(1101)
    for _ in range(800):
        t=sorted(rng.sample(range(-100,101),5))
        p=[(x,x*x,x*x*x) for x in t]
        for C in combinations(range(5),3):
            D=sorted(set(range(5))-set(C))
            assert intersects(*(p[i] for i in C),*(p[i] for i in D))==(C==(0,2,4))
    # Independent random general-position straight-line models.
    n=0
    while n<1000:
        P=[tuple(rng.randrange(-40,41) for _ in range(3)) for _ in range(6)]
        if not generic(P):continue
        assert sum(counts(P))%2==1
        n+=1
    # Change one crossing: number of affected disjoint triangle pairs.
    edges=list(map(frozenset,combinations(range(6),2)))
    for a,b in combinations(edges,2):
        hit=sum((a<=C and b<=D) or (a<=D and b<=C) for C,D in pairs)
        assert hit==(0 if a&b else 2)
    # Exact two connected-barbell models. Intersect the other cycle
    # with z=0 rectangle spanning first cycle; the bridge is not a cycle.
    for shift,expected in [(0,1),(3,0)]:
        P=[(shift,0,-1),(shift+2,0,-1),(shift+2,0,1),(shift,0,1)]
        hit=0
        for a,b in zip(P,P[1:]+P[:1]):
            if a[2]*b[2]<0:
                t=Fraction(-a[2],b[2]-a[2])
                x=a[0]+t*(b[0]-a[0]);y=a[1]+t*(b[1]-a[1])
                hit+=(-1<x<1 and -1<y<1)
        assert hit==expected
    print("PASS 8000 exact alternating-triangle intersections, 1000 K6 embeddings, 105 crossing pairs, 2 explicit barbell embeddings")
if __name__=='__main__':test()
