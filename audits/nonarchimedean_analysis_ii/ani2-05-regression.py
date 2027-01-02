"""Finite exact regressions: normalized Haar masses, norm/trace images, Frobenius."""
from fractions import Fraction as F
from collections import Counter
from itertools import product
from math import gcd
import random

checks=0
def check(ok):
    global checks
    assert ok
    checks+=1
def power(q,n): return F(q)**n

def vp(x,p):
    assert x
    x=abs(x); n=0
    while x%p==0:
        n+=1; x//=p
    return n

# Multiplicative normalization, filtration indices and two geometric tails.
for q in (2,3,4,5,7,9,11):
    for n in range(-20,21):
        additive=(1-power(q,-1))*power(q,-n)
        check(additive*power(q,n)/(1-power(q,-1))==1)
        for m in range(1,8):
            unit_mass=power(q,-m)/(1-power(q,-1))
            index=(q-1)*q**(m-1)
            check(unit_mass==F(1,index))
            check(unit_mass*index==1)
        for a in range(-5,6):
            for N in range(1,11):
                actual=sum((power(q,-a*i) for i in range(n,n+N)),F(0))
                claimed=(power(q,-a*n)-power(q,-a*(n+N)))/(1-power(q,-a)) if a else N
                check(actual==claimed)
                if a>0:
                    full=power(q,-a*n)/(1-power(q,-a))
                    tail=power(q,-a*(n+N))/(1-power(q,-a))
                    check(full==actual+tail)
                if a<0:
                    full=power(q,-a*(n+N-1))/(1-power(q,a))
                    tail=power(q,-a*(n-1))/(1-power(q,a))
                    check(full==actual+tail)
check(power(3,-4)/(1-power(3,-2))==F(1,72))

# Unramified quadratic extension Q_p(s), s²=u a nonsquare unit.
# Norm from integral basis = a²−u b², residue unit iff (a,b) not both divisible by p.
for p,N,u in ((3,4,2),(5,3,2),(7,2,3)):
    M=p**N
    unit_pairs=[(a,b) for a,b in product(range(M),repeat=2) if a%p or b%p]
    counts=Counter((a*a-u*b*b)%M for a,b in unit_pairs)
    expected={i for i in range(M) if i%p}
    check(set(counts)==expected)
    fiber=len(unit_pairs)//len(expected)
    check(fiber*len(expected)==len(unit_pairs))
    for y,count in counts.items():
        check(count==fiber)
        check(F(count,len(unit_pairs))==F(1,len(expected)))
    # Trace is 2a, uniform on base residue group when p odd.
    trace_counts=Counter((2*a)%M for a,b in product(range(M),repeat=2))
    check(len(trace_counts)==M)
    check(all(c==M for c in trace_counts.values()))

# Totally and tamely ramified Q_p(s), s²=p, odd p.
# Integral unit iff a mod p nonzero; norm residues exactly squares.
for p,N in ((3,4),(5,3),(7,2)):
    M=p**N
    unit_pairs=[(a,b) for a,b in product(range(M),repeat=2) if a%p]
    counts=Counter((a*a-p*b*b)%M for a,b in unit_pairs)
    sq={x*x%p for x in range(1,p)}
    expected={y for y in range(M) if y%p in sq}
    check(set(counts)==expected)
    h=gcd(2,p-1)
    check(len(expected)*h==M-M//p)
    for count in counts.values():
        check(F(count,len(unit_pairs))==F(h,M-M//p))

# Exact valuation of ramified quadratic norm and unramified quadratic norm.
rng=random.Random(20261231)
for p,u,ramified in ((2,2,True),(3,3,True),(5,5,True),(3,2,False),(5,2,False)):
    for _ in range(1800):
        a=rng.randrange(-500,501); b=rng.randrange(-500,501)
        if a==b==0: continue
        a*=p**rng.randrange(0,6); b*=p**rng.randrange(0,6)
        norm=a*a-u*b*b
        check(norm!=0)
        if ramified:
            vals=([2*vp(a,p)] if a else [])+([1+2*vp(b,p)] if b else [])
            vL=min(vals); f=1
        else:
            vals=([vp(a,p)] if a else [])+([vp(b,p)] if b else [])
            vL=min(vals); f=2
        check(vp(norm,p)==f*vL)
        check(power(p,-vp(norm,p))==power(p**f,-vL))

# Trace ideals in Q_p(s), s²=p. δ=1 for odd p, δ=3 for p=2.
# Uniform pairs a,b mod p^N describe normalized compact ideal probability.
for p,N,delta in ((2,6,3),(3,4,1),(5,3,1)):
    M=p**N
    for r in range(0,9):
        j=r//2
        # Trace(s^r(a+b s)) = 2 p^j a for even r,
        # and 2 p^(j+1) b for odd r.
        factor=2*p**(j+(r%2))
        trace_counts=Counter((factor*a)%M for a,b in product(range(M),repeat=2))
        s=(r+delta)//2
        expected=set(range(0,M,p**s)) if s<N else {0}
        check(set(trace_counts)==expected)
        for val,count in trace_counts.items():
            check(F(count,M*M)==F(1,len(expected)))
        # Negative indices shift by multiplication by p^k.
        for k in range(-5,1):
            check((r+2*k+delta)//2==s+k)
        check(power(p,-r)*power(p,s)*power(p,-s)==power(p,-r))
check(F(2,4)==F(1,2))

# Frobenius on F_p, F_4 and F_9; irreducible quadratic field arithmetic.
def mul4(a,b):
    # F2[α]/(α²+α+1)
    out=0
    while b:
        if b&1: out^=a
        a<<=1
        if a&4: a^=0b111
        b>>=1
    return out
def mul9(a,b):
    # F3[i]/(i²+1)
    x,y=a%3,a//3; u,v=b%3,b//3
    return ((x*u-y*v)%3)+3*((x*v+y*u)%3)

for q,p in ((2,2),(3,3),(4,2),(5,5),(9,3)):
    def mul(a,b):
        if q==4:return mul4(a,b)
        if q==9:return mul9(a,b)
        return a*b%p
    def frob(x,r):
        z=1
        for _ in range(p**r):z=mul(z,x)
        return z
    for r in (1,2,3):
        Frob=[frob(x,r) for x in range(q)]
        check(len(set(Frob))==q)
        check(Frob[0]==0)
        # Finite Laurent coefficient cylinders: Frobenius permutes
        # all words, with exponents scaled before t=s^(p^r).
        for N in (1,2,3,4):
            words=list(product(range(q),repeat=N))
            images={tuple(Frob[x] for x in w) for w in words}
            check(len(images)==q**N)
            for w in words:
                out=tuple(Frob[x] for x in w)
                first=next((i for i,x in enumerate(w) if x),None)
                second=next((i for i,x in enumerate(out) if x),None)
                check(first==second)
                if first is not None:
                    check(out[first]!=0)

# Finite group model of averaging over norm fibers.  Homomorphism
# Z/N -> Z/N, multiplication by a; normalized kernel Haar.
for N in range(1,35):
    for a in range(N):
        fibers={y:[x for x in range(N) if a*x%N==y] for y in range(N)}
        kernel=fibers[0]; H=[y for y in fibers if fibers[y]]
        h=N//len(H)
        vals=[F((x*x+3*x)%17-8,3+x%5) for x in range(N)]
        av={y:sum((vals[x] for x in fibers[y]),F(0))/len(kernel) for y in H}
        for y in H:
            for z in fibers[y]:
                check(sum((vals[(z+u)%N] for u in kernel),F(0))/len(kernel)==av[y])
        check(sum(vals,F(0))/N==h*sum(av.values(),F(0))/N)

print(f"ANI2-05: {checks} exact checks PASS")
