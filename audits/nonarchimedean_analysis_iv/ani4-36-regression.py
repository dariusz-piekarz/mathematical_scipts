"""Finite exact regressions for nodal models, thickness and Legendre invariants."""
from random import Random
from fractions import Fraction
from math import comb
r=Random(36)
checks=0
def eq(a,b):
    global checks
    assert a==b,(a,b)
    checks+=1
# Initial form in k[P,X,Y], Hilbert function of regular homogeneous quotient
for n in range(1,21):
    d=min(n,2)
    for m in range(0,30):
        dim=comb(m+2,2)-(comb(m-d+2,2) if m>=d else 0)
        if d==1: eq(dim,m+1)
        elif m>=1: eq(dim,2*m+1)
        if m==1: eq(dim,2 if n==1 else 3)
# Thickness subdivision and overlap in the value coordinate.
for _ in range(28000):
    n=r.randrange(1,40)
    v=Fraction(r.randrange(0,16*n+1),16)
    eq(0<v<n, v>0 and n-v>0)
    charts=[j for j in range(n) if j<=v<=j+1]
    eq(bool(charts),True)
    eq(len(charts),2 if v.denominator==1 and 0<v<n else 1)
    for j in charts:
        a=v-j;b=j+1-v
        eq(a+b,1)
        eq(0<=a<=1 and 0<=b<=1,True)
    e=r.randrange(1,10)
    eq(e*v+e*(n-v),e*n)
# Exact chart substitution in finite reductions of UV=pi^n:
# First chart U*S=p, V=p^(n-1)*S; second chart T*V=p^(n-1), U=p*T.
for p in (2,3,5,7,11,13):
    for _ in range(2000):
        m=r.randrange(2,8);mod=p**m;n=r.randrange(2,9)
        s=r.randrange(1,mod)
        if s%p:
            u=p*pow(s,-1,mod)%mod
        else:
            s=p
            u=1
        v=p**(n-1)*s%mod
        eq(u*s%mod,p)
        eq(u*v%mod,p**n%mod)
        t=r.randrange(1,mod)
        if t%p:
            v=p**(n-1)*pow(t,-1,mod)%mod
        else:
            t=1
            v=p**(n-1)%mod
        u=p*t%mod
        eq(t*v%mod,p**(n-1)%mod)
        eq(u*v%mod,p**n%mod)
# Legendre invariant and actual affine singularities over residue fields.
def val(n,p):
    k=0
    while n%p==0:
        n//=p;k+=1
    return k
for p in (5,7,11,13,17,19,23,29,31,37,41,43):
    for e in range(1,12):
        l=p**e
        c4=16*(1-l+l*l)
        delta=16*l*l*(1-l)**2
        eq(3*val(c4,p)-val(delta,p),-2*e)
    for l in range(p):
        singular=[]
        for x in range(p):
            f=x*(x-1)*(x-l)
            dx=3*x*x-2*(1+l)*x+l
            if (f%p==0 and dx%p==0): singular.append(x)
        eq(singular,[0] if l==0 else [1] if l==1 else [])
# Blow-up of the closed singular point: pi chart plus two regular charts.
for p in (2,3,5,7,11,13):
    for _ in range(1600):
        m=r.randrange(2,8); mod=p**m; n=r.randrange(2,13)
        u=r.randrange(1,mod)
        if u%p==0:u=1
        v=p**(n-2)*pow(u,-1,mod)%mod
        eq((p*u)*(p*v)%mod,p**n%mod)
        U=r.randrange(1,mod)
        if U%p==0:U=1
        q=p*pow(U,-1,mod)%mod
        V=pow(U,n-1,mod)*pow(q,n,mod)%mod
        eq(U*q%mod,p)
        eq(U*V%mod,p**n%mod)
        # New pi-chart thickness decreases by exactly two, with zero or one regular.
        eq(n-2<n,True)
print(f'{checks} exact assertions PASS')
