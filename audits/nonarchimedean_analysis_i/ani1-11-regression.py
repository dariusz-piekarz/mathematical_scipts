"""Finite exact regressions for the binomial basis and differences."""
from fractions import Fraction
from itertools import product
from math import comb, factorial
from random import Random

def vp(x,p):
    x=Fraction(x)
    if not x: return float('inf')
    a,b=abs(x.numerator),x.denominator
    e=0
    while a%p==0: a//=p; e+=1
    while b%p==0: b//=p; e-=1
    return e

def b(x,n):
    x=Fraction(x)
    v=Fraction(1)
    for j in range(n): v*=x-j
    return v/factorial(n)

def delta_cycle(g):
    return [g[(i+1)%len(g)]-v for i,v in enumerate(g)]

def coeff(f,n):
    return sum((-1)**(n-j)*comb(n,j)*f[j] for j in range(n+1))

rng=Random(4711)
count=0
for p in (2,3,5,7):
    for k in range(25):
        for n in range(22):
            assert b(k,n)==(comb(k,n) if n<=k else 0)
            assert vp(b(k,n),p)>=0
            if n:
                assert b(k+1,n)-b(k,n)==b(k,n-1)
            count+=3 if n else 2
    for x in [Fraction(j,s) for s in range(1,8) if s%p for j in range(-10,11)]:
        for n in range(10):
            assert vp(b(x,n),p)>=0
            count+=1
    for m in range(4 if p==2 else 3):
        M=p**m
        # Coefficients of (T-1)^M - (T^M-1).
        for j in range(M+1):
            c=(-1)**(M-j)*comb(M,j)-(int(j==M)-int(j==0))
            assert c%p==0
            count+=1
        patterns=[[int(j==i) for j in range(M)] for i in range(M)]
        patterns+=[[rng.randrange(-7,8) for j in range(M)] for _ in range(3)]
        for g in patterns:
            v0=min(vp(v,p) for v in g)
            for n in range(4*M+1):
                assert min(vp(v,p) for v in g)>=n//M+v0
                count+=1
                g=delta_cycle(g)
    for _ in range(10):
        fs=[Fraction(rng.randrange(-20,21),rng.randrange(1,8)) for _ in range(18)]
        a=[coeff(fs,n) for n in range(len(fs))]
        for k in range(len(fs)):
            assert sum(comb(k,n)*a[n] for n in range(k+1))==fs[k]
            assert vp(a[k],p)>=min(vp(v,p) for v in fs)
            count+=2
    for k in range(20):
        assert b(k,1)+6*b(k,2)+6*b(k,3)==k**3
        assert b(k,1)+2*b(k,2)==k*k
        for t in (0,p,-p,p*p):
            assert sum(b(k,n)*t**n for n in range(k+1))==(1+t)**k
            count+=1
        count+=2
for n in range(1,45):
    f=[int(k%2==0) for k in range(n+1)]
    assert coeff(f,n)==(-2)**n//2
    assert vp(coeff(f,n),2)==n-1
    count+=2
# Independent multivariate finite difference / Newton inversion.
for p in (2,3,5):
    M=p
    g={(i,j):rng.randrange(-10,11) for i in range(M) for j in range(M)}
    for a,beta in product(range(2*M+1),repeat=2):
        c=sum((-1)**(a-i+beta-j)*comb(a,i)*comb(beta,j)*g[i%M,j%M]
              for i in range(a+1) for j in range(beta+1))
        assert vp(c,p)>=a//M+beta//M+min(vp(v,p) for v in g.values())
        count+=1
    for _ in range(5):
        d=4
        f={(i,j):rng.randrange(-50,51) for i in range(d) for j in range(d)}
        coeffs={(a,beta):sum((-1)**(a-i+beta-j)*comb(a,i)*comb(beta,j)*f[i,j]
                             for i in range(a+1) for j in range(beta+1))
                for a,beta in product(range(d),repeat=2)}
        for k,l in product(range(d),repeat=2):
            assert sum(comb(k,a)*comb(l,beta)*coeffs[a,beta]
                       for a in range(k+1) for beta in range(l+1))==f[k,l]
            count+=1
        for N in range(2*d-2):
            tail=min(vp(c,p) for alpha,c in coeffs.items() if sum(alpha)>N)
            err=min(vp(f[k,l]-sum(comb(k,a)*comb(l,beta)*coeffs[a,beta]
                     for a in range(k+1) for beta in range(l+1) if a+beta<=N),p)
                     for k,l in product(range(d),repeat=2))
            assert err==tail
            count+=1
print(count,'exact regression cases PASS')
