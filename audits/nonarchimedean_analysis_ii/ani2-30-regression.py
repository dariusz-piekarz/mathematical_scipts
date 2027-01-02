"""Exact finite Laurent-polynomial fixtures; not a proof of countable coverage."""
from fractions import Fraction as Q
import random,itertools
N=10
Z=(Q(0),)*N
def mono(k,c=1):
    return tuple(Q(c if i==k else 0) for i in range(N))
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def neg(a):return tuple(-x for x in a)
def sub(a,b):return add(a,neg(b))
def scale(a,c):return tuple(c*x for x in a)
def sm(xs):return sum_(xs)
def sum_(xs):
    s=Z
    for x in xs:s=add(s,x)
    return s
def v(a):return next((i for i,x in enumerate(a) if x),float('inf'))
def length(i):return sub(i[1],i[0])
def cells(ints):
    ends=sorted(set(x for i in ints for x in i))
    return [(x,y) for x,y in zip(ends,ends[1:])]
def covered(c,i):return i[0]<=c[0]<=c[1]<=i[1]
def unionlen(ints):return sm(length(c) for c in cells(ints) if any(covered(c,i) for i in ints))
def inter(i,j):
    a,b=max(i[0],j[0]),min(i[1],j[1])
    return a,max(a,b)
rng=random.Random(301)
count=0
def check(x):
    global count
    assert x
    count+=1
a=[tuple(Q(rng.randrange(-3,4),rng.randrange(1,5)) for _ in range(N)) for _ in range(90)]
a+= [Z]+[mono(k,c) for k in range(N) for c in (1,2,-1)]
for x,y in itertools.product(a,repeat=2):
    if Z<x<=y:check(v(x)>=v(y))
    if Z<x and Z<y and v(x)>v(y):
        for r in (Q(1,100),Q(1),Q(17,2)):check(x<scale(y,r))
for _ in range(700):
    ints=[tuple(sorted(rng.sample(a,2))) for j in range(rng.randrange(1,10))]
    u=unionlen(ints); check(Z<=u<=sm(map(length,ints)))
    c=Q(rng.choice((-4,-1,1,7)),3); b=rng.choice(a)
    out=[tuple(sorted(add(scale(x,c),b) for x in i)) for i in ints]
    check(unionlen(out)==scale(u,abs(c)))
    for i,j in itertools.product(ints,repeat=2):
        check(Z<=length(inter(i,j))<=min(length(i),length(j)))
    parts=sorted(set(x for i in ints for x in i))
    i=(parts[0],parts[-1])
    js=list(zip(parts,parts[1:]))
    check(sm(map(length,js))==length(i))
    check(unionlen(js)==length(i))
    for j in ints:
        check(sm(length(inter(k,j)) for k in js)==length(j))
    gaps=[c for c in cells([i]+ints) if not any(covered(c,j) for j in ints)]
    delta=sub(length(i),u)
    check(sm(map(length,gaps))==delta)
    if delta>Z:
        check(any(length(g)>=scale(delta,Q(1,len(ints)+1)) for g in gaps))
for n in range(1,N-1):
    terms=[sub(mono(k),mono(k+1)) for k in range(n)]
    check(sm(terms)==sub(mono(0),mono(n)))
    check(all(v(x)==k for k,x in enumerate(terms)))
    for perm in (terms,list(reversed(terms)),rng.sample(terms,len(terms))):
        check(sm(perm)==sm(terms))
for n in range(1,100):
    check(mono(1,n)<mono(0))
    check(v(mono(1,n))==1)
    check(v(mono(0,Q(1,2**n)))==0)
for e in (mono(0,3),mono(2,Q(5,3)),mono(4,2)):
    k=v(e)
    for n in range(1,N-k):
        lens=[mono(k+j,e[k]) for j in range(1,n+1)]
        check(sm(lens)<e)
        check(v(lens[-1])==k+n)
# Positive non-vanishing length families: every finite sum admits
# a further increment dominating the chosen infinitesimal.
for k in range(N-1):
    eta=mono(k+1)
    for c in (Q(1,100),Q(1),Q(7,3)):
        for n in range(10):
            partial=mono(k,c*n)
            larger=mono(k,c*(n+1))
            check(add(partial,eta)<larger)
print(f"{count} exact assertions PASS")
