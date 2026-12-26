"""Finite models: higher-dimensional dual graph and bistellar patch incidences."""
from itertools import combinations
from math import comb

def facets(patch,n):
    counts={}
    for simplex in patch:
        for F in combinations(sorted(simplex),n):
            f=frozenset(F);counts[f]=counts.get(f,0)+1
    return counts

def test():
    checked=0
    for n in range(2,13):
        for r in range(1,n+2):
            s=n+2-r
            A=frozenset(range(r));B=frozenset(range(r,r+s))
            old=[A|(B-{b}) for b in B]
            new=[B|(A-{a}) for a in A]
            assert len(old)==s and len(new)==r
            O,N=facets(old,n),facets(new,n)
            bo={f for f,c in O.items() if c==1}
            bn={f for f,c in N.items() if c==1}
            assert bo==bn=={(A-{a})|(B-{b}) for a in A for b in B}
            assert len(bo)==r*s
            assert sum(c==2 for c in O.values())==comb(s,2)
            assert sum(c==2 for c in N.values())==comb(r,2)
            assert all(len(x&y)==n for x,y in combinations(old,2))
            assert all(len(x&y)==n for x,y in combinations(new,2))
            assert all(d<=2 for d in O.values()) and all(d<=2 for d in N.values())
            assert (n+1)*s-2*comb(s,2)==r*s==(n+1)*r-2*comb(r,2)
            checked+=1
    # Boundary of the standard (n+1)-simplex.
    for n in range(2,13):
        top=[frozenset(x) for x in combinations(range(n+2),n+1)]
        assert len(top)==n+2 and all(len(a&b)==n for a,b in combinations(top,2))
        assert len(facets(top,n))==comb(n+2,n)
        for R in combinations(range(n+2),n-1):
            # codimension-two face: three top cells, forming three-cycle in dual graph
            assert len([T for T in top if set(R)<=T])==3
    print(f"PASS {checked} bistellar patch incidence models in dimensions 2–12, 11 dual sphere models")
if __name__=='__main__':test()
