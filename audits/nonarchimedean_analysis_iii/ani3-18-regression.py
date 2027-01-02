"""Finite models for exact norms, extensions, annihilators and ideal distances."""
from fractions import Fraction as Q
from itertools import product, combinations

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
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def add(x,y):return tuple(a+b for a,b in zip(x,y))
v=[Q(-3),Q(-1),Q(0),Q(1,3),Q(1),Q(3)]
X=range(3)
# Surjection onto a two-point quotient; best approximant by chosen representatives.
for q in product(range(2),repeat=3):
    if set(q)!={0,1}:continue
    for f in product(v,repeat=3):
        D=max(a3(f[i]-f[j]) for i,j in product(X,repeat=2) if q[i]==q[j])
        reps=[q.index(j) for j in range(2)]
        h=tuple(f[reps[q[i]]] for i in X)
        check(norm(sub(f,h))==D and norm(h)<=norm(f))
        P=lambda x:tuple(x[reps[q[i]]] for i in X)
        check(P(h)==h)
        for k in product(v,repeat=2):
            check(norm(sub(f,tuple(k[q[i]] for i in X)))>=D)
# Restriction and extension; complement and optimal distance to kernel.
for Y in [(0,),(1,),(2,),(0,1),(0,2),(1,2),tuple(X)]:
    for f in product(v,repeat=3):
        R=lambda x:tuple(x[i] for i in Y)
        S=lambda y:tuple(y[Y.index(i)] if i in Y else y[0] for i in X)
        h=R(f);g=S(h);u=sub(f,g)
        check(R(g)==h and norm(g)==norm(h))
        check(R(u)==(0,)*len(Y) and add(u,g)==f)
        check(norm(f)==max(norm(u),norm(g)))
        for t in product(v,repeat=3-len(Y)):
            k=tuple(0 if i in Y else t[tuple(j for j in X if j not in Y).index(i)] for i in X)
            check(norm(sub(f,k))>=norm(h))
# K-valued measure and dual pairing, finite vector-valued model with two components.
subsets=[frozenset(c) for k in range(4) for c in combinations(X,k)]
V=list(product(v,repeat=2))
for m in product(V[:8],repeat=3):
    def mu(A):return tuple(sum(m[i][j] for i in A) for j in range(2))
    C=max(norm(z) for z in m)
    check(max(norm(mu(A)) for A in subsets)==C)
    for A,B in product(subsets,repeat=2):
        if not A&B:check(mu(A|B)==add(mu(A),mu(B)))
    for f in product(V[::7],repeat=3):
        L=sum(sum(a*b for a,b in zip(m[i],f[i])) for i in X)
        LI=sum(sum(a*b for a,b in zip(mu(frozenset(i for i in X if f[i]==z)),z)) for z in set(f))
        check(L==LI and a3(L)<=C*max(norm(z) for z in f))
# Closed-ideal constructive division in the finite model.
for f,g in product(product(v,repeat=3),repeat=2):
    if any(f[i]==0 and g[i]!=0 for i in X):continue
    h=tuple(g[i]/f[i] if f[i] else 0 for i in X)
    check(tuple(a*b for a,b in zip(h,f))==g)
# Best approximate restriction for a quotient of a finite model.
for q in product(range(2),repeat=3):
    for Y in [(0,1),(0,2),(1,2),tuple(X)]:
        for h in product(v,repeat=len(Y)):
            D=max(a3(h[i]-h[j]) for i,j in product(range(len(Y)),repeat=2) if q[Y[i]]==q[Y[j]])
            g=tuple(next((h[i] for i,y in enumerate(Y) if q[y]==k),0) for k in range(2))
            f=tuple(g[q[x]] for x in X)
            check(norm(sub(h,tuple(f[y] for y in Y)))==D and norm(f)<=norm(h))
print(f"ANI3-18: {count} exact assertions PASS")
