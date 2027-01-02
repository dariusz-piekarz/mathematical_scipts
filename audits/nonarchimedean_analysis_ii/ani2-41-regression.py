"""Finite exact fixtures for ordered Hahn length and standard part.

They test algebraic and finite-cover identities, not countable or
uncountable cofinality theorems.
"""
from fractions import Fraction as Q
import itertools, random
N=8
Z=(Q(0),)*N
def mono(k,c=1):return tuple(Q(c if i==k else 0) for i in range(N))
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def mul(a,q):return tuple(q*x for x in a)
def sm(A):
    r=Z
    for a in A:r=add(r,a)
    return r
def vo(a):return next((i-2 for i,x in enumerate(a) if x),float('inf'))
def absord(a):return a if a>=Z else mul(a,-1)
def stpos(a):
    assert a>=Z
    return float('inf') if vo(a)<0 else a[2]
def merge(A):
    B=[]
    for a,b in sorted(A):
        assert a<=b
        if B and a<=B[-1][1]:
            B[-1]=(B[-1][0],max(B[-1][1],b))
        else:B.append((a,b))
    return B
def length(A):return sm(sub(b,a) for a,b in merge(A))
def it(A,B):
    return [(max(a,c),min(b,d)) for a,b in A for c,d in B
            if max(a,c)<=min(b,d)]
def incl(A,B):
    B=merge(B)
    return all(any(c<=a<=b<=d for c,d in B) for a,b in A)
count=0
def check(x):
    global count
    assert x
    count+=1
rng=random.Random(4103)
def elt():
    return tuple(Q(rng.randrange(-5,6),rng.randrange(1,5)) for _ in range(N))
def fam(n):
    return [tuple(sorted((elt(),elt()))) for _ in range(n)]
for _ in range(2500):
    a,b=sorted((elt(),elt()));h=sub(b,a)
    z=elt();q=Q(rng.randrange(1,10),rng.randrange(1,9))
    check(sub(add(b,z),add(a,z))==h)
    check(sub(mul(b,q),mul(a,q))==mul(h,q))
    check(vo(h)==vo(mul(h,q)))
    d=absord(elt())
    check(stpos(add(h,d))==stpos(h)+stpos(d))
    if h<=d:check(vo(h)>=vo(d))
    A,B=fam(5),fam(6)
    u=length(A+B);i=length(it(A,B));x,y=length(A),length(B)
    check(add(u,i)==add(x,y))
    check(u>=max(x,y))
    check(i<=min(x,y))
    check(u<=add(x,y))
    check(stpos(u)<=stpos(x)+stpos(y))
    # Nested approximations, union/intersection gap identity.
    D=A;E=A+fam(3);P=B;R=B+fam(2)
    gap1=sub(length(E+R),length(D+P))
    gap2=sub(length(it(E,R)),length(it(D,P)))
    check(gap1>=Z and gap2>=Z)
    check(add(gap1,gap2)==add(sub(length(E),length(D)),sub(length(R),length(P))))
    # Cross-bound used in the proof of the Cauchy net.
    lo,hi=sorted((elt(),elt()));m=mul(add(lo,hi),Q(1,2))
    t=absord(elt());s=absord(elt())
    l1=sub(m,t);l2=sub(m,s)
    check(absord(sub(l1,l2))<=max(t,s))
# Finite model of reverse-lexicographic group; later unit dominates
# each earlier finitely supported pair, truncation not omega_1 itself.
def rv(v):return tuple(reversed(v))
for k in range(1,14):
    unit=tuple(1 if i==k else 0 for i in range(15))
    for j in range(k):
        for c in (-100,-1,1,100):
            earlier=tuple(c if i==j else 0 for i in range(15))
            check(rv(unit)>rv(earlier))
# Cluster monomial examples: pairs in a cluster have a midpoint
# with two distinct nonzero positive coefficients; distinct clusters
# are separated by a finite real gap.
for n,m in itertools.product(range(1,9),repeat=2):
    for i,j in itertools.product(range(3,N),repeat=2):
        a=add(mono(2,n),mono(i));b=add(mono(2,m),mono(j))
        check(stpos(absord(sub(a,b)))==abs(n-m))
        if n!=m:check(absord(sub(a,b))>mono(2,Q(1,2)))
        elif i!=j:
            mid=sub(mul(add(a,b),Q(1,2)),mono(2,n))
            check(sum(x!=0 for x in mid)==2)
            check(stpos(mid)==0)
# Bounds for finite analogues of infinitesimal residuals.
for _ in range(500):
    gamma=rng.randrange(3,N)
    inf=mono(gamma)
    r=mul(inf,Q(rng.randrange(5),10))
    tail=mul(inf,Q(rng.randrange(5),10))
    check(stpos(r)==stpos(tail)==stpos(add(r,tail))==0)
    for k in (0,1,2):
        a=mono(k,rng.randrange(1,10))
        check(stpos(add(a,r))==stpos(a))
# Finite interval cuts preserve ordered length, including singleton cuts.
for _ in range(1500):
    a,b=sorted((elt(),elt())); c,d=sorted((elt(),elt()))
    cuts=sorted({a,b}|{x for x in (c,d) if a<x<b})
    pieces=[sub(y,x) for x,y in zip(cuts,cuts[1:])]
    check(sm(pieces)==sub(b,a))
    check(sum(stpos(x) for x in pieces)==stpos(sub(b,a)))
    # Finite endpoints: standard-part image length is the endpoint difference.
    a,b=sorted((add(mono(2,Q(rng.randrange(-7,8),3)),mono(3,rng.randrange(-5,6))),
                add(mono(2,Q(rng.randrange(-7,8),3)),mono(3,rng.randrange(-5,6)))))
    check(stpos(sub(b,a))==b[2]-a[2])
    delta=Q(1,100)
    check(add(a,mul(mono(2),-delta))[2]<a[2])
    check(add(b,mul(mono(2),delta))[2]>b[2])
print(f'ANI2-41: {count} exact assertions PASS')
