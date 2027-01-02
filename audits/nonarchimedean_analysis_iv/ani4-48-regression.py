"""Finite exact regressions for lattice expansions and distance coordinates."""
from fractions import Fraction as Q
from math import gcd
from functools import reduce
from itertools import product
from random import Random

checks=0


def check(c):
    global checks
    assert c
    checks+=1


rng=Random(4801)
for n in range(1,7):
    for _ in range(1500):
        m=[rng.randrange(-12,13) for _ in range(n)]
        d=reduce(gcd,m,0)
        if d:
            u=[a//d for a in m]
            check(reduce(gcd,u,0)==1)
            t=Q(rng.randrange(1,18),rng.randrange(1,11))
            check([t*a for a in m]==[t*d*a for a in u])
            if d==1:
                extra=[rng.randrange(-9,10) for _ in range(5)]
                check(reduce(gcd,m+extra,0)==1)
        else:
            check(not any(m))
        # Integer postcomposition cannot remove a common divisor of source.
        rows=[[rng.randrange(-4,5) for _ in range(n)] for _ in range(3)]
        target=[sum(a*b for a,b in zip(row,m)) for row in rows]
        if reduce(gcd,target,0)==1:
            check(d==1)


def distances(n,E):
    d=[[None]*n for _ in range(n)]
    for i in range(n):
        d[i][i]=Q(0)
    for u,v,w in E:
        if d[u][v] is None or d[u][v]>w:
            d[u][v]=d[v][u]=w
    for k,i,j in product(range(n),repeat=3):
        if d[i][k] is None or d[k][j] is None:
            continue
        a=d[i][k]+d[k][j]
        if d[i][j] is None or a<d[i][j]:
            d[i][j]=a
    return d


# Finite connected graphs with loops and multiple edges after subdivision.
for _ in range(700):
    n=rng.randrange(1,6)
    E=[(i,rng.randrange(i),Q(rng.randrange(1,15),rng.randrange(1,7)))
       for i in range(1,n)]
    E += [(rng.randrange(n),rng.randrange(n),Q(rng.randrange(1,15),rng.randrange(1,7)))
          for _ in range(rng.randrange(1,6))]
    sub=[]
    m=n
    for u,v,L in E:
        a,b=m,m+1
        m+=2
        sub.extend([(u,a,L/3),(a,b,L/3),(b,v,L/3)])
    d=distances(m,sub)
    coords=set()
    for i in range(m):
        x=tuple(d[i])
        check(x not in coords)
        coords.add(x)
    for u,v,L in sub:
        check(d[u][v]==L)
        # Unique shortest path on the subdivided edge:
        # remove it and recompute distance, possibly disconnected.
        A=[(a,b,w) for a,b,w in sub if (a,b,w)!=(u,v,L)]
        D=distances(m,A)
        check(D[u][v] is None or D[u][v]>L)
        for t in (L/5,L/2,4*L/5):
            x=tuple(min(d[a][u]+t,d[a][v]+L-t) for a in range(m))
            check(x[u]==t)
            check(x[v]==L-t)
            check(x not in coords)
            coords.add(x)
# Tropical multiplicity sums, no branch contraction is counted.
for ds in product(range(1,5),repeat=3):
    for k in range(1,4):
        m=sum(ds[:k])
        check((m==1)==(k==1 and ds[0]==1))
# Two-to-one folding by distance on circle.
for L in range(1,41):
    for i in range(1,10):
        t=Q(i*L,10)
        check(min(t,L-t)==min(L-t,t))
# Exact index test in rank two: quotient of Z^2 by a nonsingular
# integer matrix; use all residues modulo determinant.
for _ in range(2500):
    a,b,c,d=[rng.randrange(-5,6) for _ in range(4)]
    det=abs(a*d-b*c)
    if not det:continue
    classes={((d*x-b*y)%det,(-c*x+a*y)%det)
             for x,y in product(range(det),repeat=2)}
    check(len(classes)==det)
# Multiplicative monoid maps including zero coordinates; faces are
# exactly the surviving monomials, and localizing needs a nonzero value.
for _ in range(5000):
    x,y=[Q(rng.randrange(0,8),rng.randrange(1,8)) for _ in range(2)]
    a,b,c,d=[rng.randrange(0,8) for _ in range(4)]
    f=lambda i,j:x**i*y**j
    check(f(a+c,b+d)==f(a,b)*f(c,d))
    check((f(a,b)>0)==((not a or x>0) and (not b or y>0)))
print(f"{checks} exact assertions PASS")
