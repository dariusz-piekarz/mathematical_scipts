"""Finite exact Laurent-polynomial coverage/cut fixtures, not a proof of outer measurability."""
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
rng=random.Random(3207)
count=0
def check(x):
    global count
    assert x
    count+=1
for _ in range(1200):
    ends=sorted(set(tuple(Q(rng.randrange(-3,4),rng.randrange(1,6)) for i in range(N)) for j in range(12)))
    weights=[]
    for i,x in enumerate(ends):
        weights.append(Z)
        if i+1<len(ends):weights.append(sub(ends[i+1],x))
    universe=set(range(len(weights)))
    def d(s):return sm(weights[i] for i in s)
    def randset():return {i for i in universe if rng.getrandbits(1)}
    A,B,X=randset(),randset(),randset()
    cells=[X&A&B,(X&A)-B,(X-A)&B,X-(A|B)]
    check(set.union(*cells)==X)
    check(sm(d(c) for c in cells)==d(X))
    for k,j in itertools.combinations(cells,2):check(not k&j)
    for mask in range(16):
        sel=[cells[i] for i in range(4) if mask>>i&1]
        U=set().union(*sel)
        check(d(U)==sm(d(c) for c in sel))
        check(add(d(U),d(X-U))==d(X))
    E=X|randset()
    for k in range(8):
        F=X|randset();H=E&F
        check(X<=H<=E)
        check(d(X)<=d(H)<=d(E))
        check(Z<=sub(d(E&A),d(H&A))<=sub(d(E),d(H)))
        check(Z<=sub(d(E-A),d(H-A))<=sub(d(E),d(H)))
        E=H
    # Finite model of Cauchy subsequence tail unions and stabilized membership.
    seq=[randset() for _ in range(6)]
    diff=[seq[j]^seq[j+1] for j in range(len(seq)-1)]
    tail=[set().union(*diff[j:]) for j in range(len(diff))]+[set()]
    pieces=[seq[j]-tail[j] for j in range(len(seq))]
    result=set().union(*pieces)
    for j in range(len(seq)):
        check((result^seq[j])<=tail[j])
        check(d(result^seq[j])<=d(tail[j]))
        if j: check(pieces[j-1]<=pieces[j])
    Zs={j for j in universe if weights[j]==Z}
    n=randset()&Zs
    check(d(X|n)==d(X)==d(X-n))
# Laurent approximants: exact upper bounds and cuts with infinitesimal tails.
for n in range(1,N-1):
    m=mono(0,3)
    eps=mono(n)
    check(add(m,eps)>m)
    check(v(sub(add(m,eps),m))==n)
    lens=[mono(k) for k in range(1,n+1)]
    check(sm(lens)<mono(0))
    check(v(sm(lens))==1)
    for k in range(n):
        partial=sm(lens[:k])
        tail=sm(lens[k:])
        check(add(partial,tail)==sm(lens))
        check(v(tail)==k+1)
# No greatest bound near 1: any finite infinitesimal deficit is exceeded
# by a smaller exponent or a larger leading coefficient.
for k in range(1,N):
    for c in range(1,30):
        u=sub(mono(0),mono(k,c))
        delta=mono(k,c+1)
        check(sub(mono(0),delta)<u)
        for r in (Q(1,2),Q(99,100),Q(999,1000)):
            check(mono(0,r)<sub(mono(0),delta))
for n,m in itertools.combinations(range(1,30),2):
    # The constant coefficient of (1/n-t^(1/n))-(1/m-t^(1/m)).
    check(Q(1,n)-Q(1,m)!=0)
    check(Q(1,n)>Q(1,m)>0)
for q in (Q(1,100),Q(1,7),Q(2,3),Q(1),Q(8,3)):
    n=int(1/q)+2
    check(Q(1,n)<q)
print(f"{count} exact assertions PASS")
