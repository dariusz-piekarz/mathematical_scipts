"""Finite models for finite rank approximants and exact operator-norm errors."""
from fractions import Fraction as Q
from itertools import product

count=0
def check(c):
    global count
    assert c
    count+=1
def a3(x):
    x=Q(x)
    if not x:return Q(0)
    n,d=abs(x.numerator),x.denominator;e=0
    while n%3==0:n//=3;e+=1
    while d%3==0:d//=3;e-=1
    return Q(3)**(-e)
def norm(x):return max(map(a3,x),default=Q(0))
def matnorm(M):return max(norm(r) for r in M)
def matvec(M,x):return tuple(sum(a*b for a,b in zip(r,x)) for r in M)
def sub(A,B):return tuple(tuple(a-b for a,b in zip(x,y)) for x,y in zip(A,B))
def outer(a,b):return tuple(tuple(x*y for y in b) for x in a)
def add(A,B):return tuple(tuple(a+b for a,b in zip(x,y)) for x,y in zip(A,B))
def diag(d):return tuple(tuple(x if i==j else 0 for j in range(len(d))) for i,x in enumerate(d))
v=[Q(-3),Q(-1),Q(0),Q(1,3),Q(1),Q(3)]
# Exact operator norm from maximum matrix entry, finite-coordinate model.
xs=list(product(v,repeat=2))
for m in product((Q(0),Q(1),Q(1,3)),repeat=4):
    M=(m[:2],m[2:])
    C=matnorm(M)
    check(C==max(norm(matvec(M,e)) for e in ((1,0),(0,1))))
    for x in xs:check(norm(matvec(M,x))<=C*norm(x))
# Diagonal approximation lower bounds for rank 0,1 and 2 in finite dimension.
for d in ((Q(1),Q(3),Q(9)),(Q(1,3),Q(1),Q(3)),(Q(1),Q(1),Q(0))):
    D=diag(d)
    for n in range(3):
        R=diag(tuple(t if i<n else 0 for i,t in enumerate(d)))
        check(matnorm(sub(D,R))==a3(d[n]))
    V=list(product((Q(-1),Q(0),Q(1)),repeat=3))
    for a,b in product(V,repeat=2):
        R=outer(a,b)
        check(matnorm(sub(D,R))>=a3(d[1]))
        # Rank ≤2 via an explicit second rank-one term.
        for c,h in ((V[0],V[8]),(V[3],V[12]),(V[9],V[15]),(V[13],V[24])):
            S=add(R,outer(c,h))
            check(matnorm(sub(D,S))>=a3(d[2]))
# Uniform tails of coordinate truncations in weighted finite models.
for coeff in product((Q(-1),Q(0),Q(1,3),Q(1)),repeat=5):
    x=tuple(Q(3)**k*t for k,t in enumerate(coeff))
    C=max(map(a3,coeff))
    for N in range(6):
        px=x[:N]+(0,)*(5-N)
        check(norm(px)<=norm(x))
        check(norm(tuple(a-b for a,b in zip(x,px)))<=C*Q(3)**(-N))
        if N>0:check(px[:N]==x[:N])
# Contractive approximating diagonal sequence exact error in finite prefixes.
for n in range(1,31):
    d=tuple(Q(3)**k for k in range(1,n+1))
    D=diag(d)
    for m in range(n):
        R=diag(tuple(t if j<m else 0 for j,t in enumerate(d)))
        check(matnorm(sub(D,R))==Q(3)**(-m-1))
# Exact order statistic for arbitrary weighted, unsorted diagonal entries.
from itertools import combinations
for d in product(v,repeat=3):
    for w in product((Q(1,2),Q(1),Q(3)),repeat=3):
        vout=(Q(3),Q(1),Q(1,2))
        costs=tuple(a3(z)*vi/wi for z,vi,wi in zip(d,vout,w))
        for n in range(3):
            b=max(min(costs[i] for i in J) for J in combinations(range(3),n+1))
            F={i for i in range(3) if costs[i]>b}
            check(len(F)<=n and max(costs[i] for i in range(3) if i not in F)==b)
            check(min(max(costs[i] for i in range(3) if i not in J) for J in combinations(range(3),n))==b)
print(f"ANI3-24: {count} exact assertions PASS")
