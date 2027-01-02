"""Finite models: circle gaps, triod deformation, exchange monodromy."""
from fractions import Fraction as Q
from itertools import combinations
from random import Random


def circle_target(ts, u):
    k = len(ts)
    mean = sum(ts, Q(0)) / k
    ss = [mean + (Q(i) - Q(k-1, 2)) / k for i in range(k)]
    return [(1-u)*t + u*s for t,s in zip(ts,ss)]


def circle_tests():
    rng=Random(60120)
    n=0
    for k in range(1,11):
        for _ in range(40):
            ts=sorted(Q(v,100) for v in rng.sample(range(100),k))
            for u in (Q(0), Q(1,4), Q(1,2), Q(1)):
                ys=circle_target(ts,u)
                assert all(a<b for a,b in zip(ys,ys[1:]))
                assert ys[-1]<ys[0]+1
                for j in range(k):
                    rotated=ts[j:]+[t+1 for t in ts[:j]]
                    assert sorted(y%1 for y in circle_target(rotated,u))==sorted(y%1 for y in ys)
                assert circle_target([t+3 for t in ts],u)==[y+3 for y in ys]
                if u==1:
                    assert all(b-a==Q(1,k) for a,b in zip(ys,ys[1:]))
                n+=1
    return n


def point(i,t):
    return (0,Q(0)) if t==0 else (i,t)


def triod_tests():
    pts=[point(0,Q(0))]+[point(i,Q(j,5)) for i in range(1,4) for j in range(1,6)]
    checked=0
    for a,b in combinations(pts,2):
        M=max(a[1],b[1])
        for u in (Q(0), Q(1,3), Q(2,3), Q(1)):
            scale=1-u+u/M
            c,d=point(a[0],a[1]*scale),point(b[0],b[1]*scale)
            assert c!=d and c[1]<=1 and d[1]<=1
            if M==1:
                assert (a,b)==(c,d)
            if u==1:
                assert max(c[1],d[1])==1
                if c[1]!=1:c,d=d,c
                for v in (Q(0),Q(1,2),Q(1)):
                    dd=point(d[0],(1-v)*d[1]) if d[0]==c[0] else d
                    assert dd!=c
                    if d[1]==1: # common point of the two L_i is fixed
                        assert dd==d
                    if v==1:
                        assert dd[0]!=c[0]
            checked+=1
    return checked


def exchange_test():
    # Endpoint-pair cycle: one moving token at each step.
    pairs=[frozenset(x) for x in [(1,2),(1,3),(2,3),(1,2)]]
    ordered=[1,2]
    for old,new in zip(pairs,pairs[1:]):
        moved=next(iter(old-new))
        target=next(iter(new-old))
        ordered[ordered.index(moved)]=target
        assert set(ordered)==new
    assert ordered==[2,1]
    # The retrakt graph has six vertices of degree 2 and is connected.
    nodes=[(1,2),(1,0),(1,3),(3,0),(2,3),(2,0)]
    edges=list(zip(nodes,nodes[1:]+nodes[:1]))
    assert len(set(nodes))==len(edges)==6
    assert all(sum(v in e for e in edges)==2 for v in nodes)
    assert len(edges)-len(nodes)+1==1


if __name__=='__main__':
    a,b=circle_tests(),triod_tests()
    exchange_test()
    print(f'TGRF20: {a} circle homotopies, {b} triod homotopies, exact exchange cycle — PASS')
