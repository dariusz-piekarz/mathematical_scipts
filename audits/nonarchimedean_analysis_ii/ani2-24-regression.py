"""Exact binomial moments, product, Gauss norm and group algebra fixtures."""
from fractions import Fraction as F
from random import Random
from itertools import product
from math import comb
rng=Random(2401)
checks=0
def check(c):
    global checks
    assert c
    checks+=1

def vp(x,p):
    t=0
    while x%p==0:x//=p;t+=1
    return t

def abs_p(x,p):
    if not x:return F(0)
    return F(p)**(vp(x.denominator,p)-vp(x.numerator,p))

def binom(x,k):
    return comb(x,k) if 0<=k<=x else 0

def B(x,a):
    out=1
    for v,k in zip(x,a):out*=binom(v,k)
    return out

for p,N,d in [(2,5,1),(3,5,1),(5,5,1),(2,3,2),(3,3,2)]:
    X=list(product(range(N),repeat=d))
    idx=list(product(range(2*N-1),repeat=d))
    norm=lambda xs:max(abs_p(x,p) for x in xs)
    for _ in range(10):
        m={x:F(rng.randrange(-7,8),p**rng.randrange(4)) for x in X}
        n={x:F(rng.randrange(-7,8),p**rng.randrange(4)) for x in X}
        M={a:sum(m[x]*B(x,a) for x in X) for a in idx}
        Nmom={a:sum(n[x]*B(x,a) for x in X) for a in idx}
        check(norm(M.values())==norm(m.values()))
        check(norm(Nmom.values())==norm(n.values()))
        # Direct moments of convolution of finite Dirac sums (ordinary
        # addition in Zp^d, not reduction modulo p^n).
        co={a:sum(m[x]*n[y]*B(tuple(v+w for v,w in zip(x,y)),a)
                  for x in X for y in X) for a in idx}
        for a in idx:
            ranges=product(*(range(v+1) for v in a))
            want=sum(M[g]*Nmom[tuple(v-w for v,w in zip(a,g))] for g in ranges)
            check(co[a]==want)
        check(norm(co.values())==norm(M.values())*norm(Nmom.values()))
        # Recover atomic masses by binomial inversion on finite grid.
        for x in X:
            back=F(0)
            for a in X:
                if all(v>=w for v,w in zip(a,x)):
                    back+=(-1)**sum(v-w for v,w in zip(a,x))*B(a,x)*M[a]
            check(back==m[x])
    # Vandermonde identity on representatives and multiindices.
    for _ in range(20):
        x=rng.choice(X); y=rng.choice(X); a=rng.choice(idx)
        check(B(tuple(v+w for v,w in zip(x,y)),a)==sum(
            B(x,g)*B(y,tuple(v-w for v,w in zip(a,g)))
            for g in product(*(range(v+1) for v in a))))

# Unit criterion and formal recursion (one-variable truncated series).
for p in (2,3,5):
    for _ in range(25):
        a0=F(rng.choice((1,2,3,7)),p**rng.randrange(3))
        # a_i/a0 integral, including when a0 has p-adic norm <1.
        a=[a0]+[a0*rng.randrange(-8,9) for i in range(12)]
        b=[1/a0]
        for k in range(1,len(a)):
            b.append(-sum(a[j]*b[k-j] for j in range(1,k+1))/a0)
            check(abs_p(b[-1],p)<=abs_p(1/a0,p))
        for k in range(len(a)):
            check(sum(a[j]*b[k-j] for j in range(k+1))==(1 if k==0 else 0))
        check(max(abs_p(x,p) for x in b)==abs_p(1/a0,p))

# Formal coordinatewise convergence of sum((1+T)^(p^j)-1),
# despite each summand having norm 1.
for p in (2,3,5):
    for j in range(1,7):
        N=p**j
        check(abs_p(F(binom(N,N)),p)==1)
        for k in range(1,min(9,N)+1):
            # binomial(p^j,k) = (p^j/k) binom(p^j-1,k-1)
            check(abs_p(F(binom(N,k)),p)<=abs_p(F(N,k),p))
    for k in range(1,8):
        s=sum(binom(p**j,k) for j in range(1,6))
        tail=binom(p**6,k)
        check(abs_p(F(s+tail-s),p)<=abs_p(F(p**6,k),p))

# Finite group algebra reduction maps commute with convolution.
for p,k in [(2,4),(3,3),(5,2)]:
    N=p**k
    for _ in range(20):
        a=[rng.randrange(-5,6) for x in range(N)]
        b=[rng.randrange(-5,6) for x in range(N)]
        co=[sum(a[y]*b[(x-y)%N] for y in range(N)) for x in range(N)]
        for n in range(k+1):
            M=p**n
            red=lambda v:[sum(v[x] for x in range(N) if x%M==y) for y in range(M)]
            A,Bb=red(a),red(b)
            check(red(co)==[sum(A[y]*Bb[(x-y)%M] for y in range(M)) for x in range(M)])
# Exact bounded synthetic division by T-t for |t|_p<1.
for p in (2,3,5):
    for _ in range(25):
        t=F(p*rng.randrange(-4,5))
        a=[F(rng.randrange(-9,10),p**rng.randrange(4)) for i in range(12)]
        R=sum(v*t**k for k,v in enumerate(a))
        b=[sum(t**j*a[k+1+j] for j in range(len(a)-k-1)) for k in range(len(a)-1)]
        check(R-t*b[0]==a[0])
        for k in range(1,len(a)-1):
            check(b[k-1]-t*b[k]==a[k])
        check(b[-1]==a[-1])
        check(max([abs_p(R,p)]+[abs_p(x,p) for x in b])<=max(abs_p(x,p) for x in a))
print(f"{checks} exact finite-model checks PASS")
