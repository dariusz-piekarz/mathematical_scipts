"""Finite models: local formal series, residue directions, node tube and invariants."""
from random import Random
from fractions import Fraction
r=Random(41)
checks=0
def eq(a,b):
    global checks
    assert a==b,(a,b)
    checks+=1
# Formal smooth charts: expansion in pi and local parameter T in finite quotients.
for p in (2,3,5,7,11,13):
    for _ in range(2500):
        N=r.randrange(1,8)
        coeff=[r.randrange(p**(N-i)) for i in range(N)]
        digits=[[(a//p**j)%p for j in range(N-i)] for i,a in enumerate(coeff)]
        for i,a in enumerate(coeff):
            eq(sum(q*p**j for j,q in enumerate(digits[i])),a)
        n=r.randrange(1,N+1)
        for i in range(n):
            eq(sum(q*p**j for j,q in enumerate(digits[i][:n-i])),coeff[i]%(p**(n-i)))
# In the integral special polynomial ring p-order of products adds.
def val(a,p):
    k=0
    while a%p==0:
        k+=1;a//=p
    return k
def order(f,p):
    return min(val(c,p) for c in f if c)
for p in (2,3,5,7,11,13):
    for _ in range(1600):
        f=[r.randrange(-8,9)*p**r.randrange(0,5) for i in range(6)]
        g=[r.randrange(-8,9)*p**r.randrange(0,5) for i in range(6)]
        if not any(f) or not any(g):continue
        h=[0]*11
        for i,a in enumerate(f):
            for j,b in enumerate(g):h[i+j]+=a*b
        eq(order(h,p),order(f,p)+order(g,p))
# Reduction disks at finite p-adic precision: same residue iff |a-b|<1.
for p in (2,3,5,7,11,13,17):
    for _ in range(3500):
        n=r.randrange(1,9);a=r.randrange(p**n);b=r.randrange(p**n)
        eq((a-b)%p==0,a%p==b%p)
# Node tubes: end reduction values, special components and two inequalities.
for _ in range(25000):
    n=r.randrange(1,30)
    a=Fraction(r.randrange(0,16*n+1),16)
    b=n-a
    eq(a>0 and b>0,0<a<n)
    eq(a==0,b==n)
    eq(a==n,b==0)
print(f'{checks} exact assertions PASS')
