"""Finite exact Laurent-polynomial interval fixtures, not a proof of S-measurability."""
from fractions import Fraction as Q
import random,itertools
N=10
Z=(Q(0),)*N
def mono(k,c=1):return tuple(Q(c if i==k else 0) for i in range(N))
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def sm(xs):
    s=Z
    for x in xs:s=add(s,x)
    return s
def v(x):return next((i for i,c in enumerate(x) if c),float('inf'))
rng=random.Random(3103)
count=0
def check(x):
    global count
    assert x
    count+=1
# Exact interval-cell model, including point cells of length zero.
for _ in range(1200):
    ends=sorted(set(tuple(Q(rng.randrange(-3,4),rng.randrange(1,6)) for i in range(N)) for j in range(12)))
    weights=[]
    for i,x in enumerate(ends):
        weights.append(Z)
        if i+1<len(ends):weights.append(sub(ends[i+1],x))
    universe=set(range(len(weights)))
    def d(s):return sm(weights[i] for i in s)
    def randset():return {i for i in universe if rng.getrandbits(1)}
    A,B,C,D=randset(),randset(),randset(),randset()
    check(add(d(A),d(B))==add(d(A|B),d(A&B)))
    check(d(A|B)<=add(d(A),d(B)))
    check(d(A&B)<=min(d(A),d(B)))
    check(d(A)==add(d(A-B),d(A&B)))
    P,Qq=A&B,C&D
    EA,EB=A|B,C|D
    R,S=EA-P,EB-Qq
    check(P<=A<=EA);check(Qq<=C<=EB)
    check(add(d(P),d(R))==d(EA))
    check(add(d(Qq),d(S))==d(EB))
    for pin,actual in ((P|Qq,A|C),(P&Qq,A&C)):
        e=pin|R|S
        check(pin<=actual<=e)
        check(sub(d(e),d(pin))<=add(d(R),d(S)))
    # Iterative residual refinement under an independent sandwich for A.
    inner=frozenset(P); remainder=frozenset(R)
    for k in range(7):
        U=randset()&A
        V=(A-U)|(randset()-A)
        newinner=inner|(U&remainder)
        newrem=V&remainder
        check(inner<=newinner<=A<=newinner|newrem)
        check(not newinner&newrem)
        check(d(newrem)<=d(remainder))
        check(d(newinner-inner)<=d(remainder))
        inner,remainder=newinner,newrem
# Exact tails in scales t^n, finite approximations to the error budget.
for n in range(1,N-1):
    eps=mono(0,7)
    weights=[mono(k,7) for k in range(1,n+1)]
    check(sm(weights)<eps)
    check(v(sm(weights))==1)
    check(v(weights[-1])==n)
    for k in range(1,n+1):
        a,b=mono(0),sub(mono(0),mono(k))
        check(Z<=sub(a,b)<=mono(k))
        check(v(sub(a,b))==k)
# Standard-part obstruction: two different real constants cannot lie in an
# interval with infinitesimal length. Exact midpoint witness otherwise.
for a,b in itertools.product(range(-10,11),repeat=2):
    if a>=b:continue
    u=add(mono(0,Q(a,10)),mono(1,17))
    w=add(mono(0,Q(b,10)),mono(1,-19))
    r=mono(0,Q(a+b,20))
    check(u<r<w)
    check(v(sub(w,u))==0)
    for k in range(1,N):
        check(mono(k)<sub(w,u))
# Finite unions of open real intervals of full length leave only finitely many endpoints.
for m in range(2,15):
    points=[Q(i,m) for i in range(m+1)]
    for omitted in range(m):
        chosen=[(points[i],points[i+1]) for i in range(m) if i!=omitted]
        total=sum(b-a for a,b in chosen)
        check(total==1-Q(1,m)<1)
        mid=(points[omitted]+points[omitted+1])/2
        check(not any(a<mid<b for a,b in chosen))
print(f"{count} exact assertions PASS")
