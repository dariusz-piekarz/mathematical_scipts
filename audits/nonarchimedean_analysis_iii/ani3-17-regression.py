"""Finite models: exact p-adic dual norms, paired cancellation and block measures."""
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
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def norm(x,w):return max(wi*a3(xi) for wi,xi in zip(w,x))
v=[Q(-3),Q(-1),Q(0),Q(1,3),Q(1),Q(3)]
xs=list(product(v,repeat=3))
for w in [(Q(1),Q(2),Q(3)),(Q(1,2),Q(7),Q(1)),(Q(1),)*3]:
    for b in xs:
        C=norm(b,tuple(1/t for t in w))
        ratios=[]
        for i in range(3):
            e=tuple(int(i==j) for j in range(3))
            ratios.append(a3(dot(b,e))/norm(e,w))
        check(max(ratios)==C)
        for x in xs:check(a3(dot(b,x))<=C*norm(x,w))
# Both pair insertions preserve maximum norm and cancel per finite pair.
for a in product(v,repeat=4):
    u=tuple(z for x in a for z in (x,-x))
    vv=(Q(0),)+tuple(z for x in a for z in (-x,x))
    check(sum(u)==sum(vv)==0)
    check(max(map(a3,u))==max(map(a3,vv))==max(map(a3,a)))
    ones=[Q(1)]*4; U=[z for x in ones for z in (x,-x)]
    V=[Q(0)]+[z for x in ones for z in (-x,x)]
    check([x-y for x,y in zip(U,V)]==[1]+[0]*7)
# On a finite set the finitely additive measure is determined by its atoms.
S=range(3)
subsets=[frozenset(c) for k in range(4) for c in combinations(S,k)]
for b in xs:
    def mu(A):return sum(b[i] for i in A)
    check(max(a3(mu(A)) for A in subsets)==max(map(a3,b)))
    for A,B in product(subsets,repeat=2):
        if not A&B:check(mu(A|B)==mu(A)+mu(B))
    for x in xs:
        vals=set(x)
        check(sum(t*mu(frozenset(i for i in S if x[i]==t)) for t in vals)==dot(x,b))
    for A in subsets:
        for B in subsets:
            if not A&B:
                def c(T):return max([a3(b[i]) for i in T]+[0])
                check(c(A|B)==max(c(A),c(B)))
# Finite vector-valued weighted coordinates and exact functional norm.
for w in ((Q(1,2),Q(3)),(Q(2),Q(1))):
    for f in product(v,repeat=4):
        C=max(max(a3(t) for t in f[:2])/w[0],max(a3(t) for t in f[2:])/w[1])
        for a in xs[:24]:
            x=(*a,Q(1))
            X=max(w[0]*max(a3(t) for t in x[:2]),w[1]*max(a3(t) for t in x[2:]))
            check(a3(dot(f,x))<=C*X)
        check(max(a3(f[i])/w[i//2] for i in range(4))==C)
print(f"ANI3-17: {count} exact assertions PASS")
