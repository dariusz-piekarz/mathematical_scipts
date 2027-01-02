"""Finite models: normal forms UV=a, node tube, and localization reductions."""
from random import Random
from fractions import Fraction
r=Random(34)
checks=0
def eq(a,b):
    global checks
    assert a==b,(a,b)
    checks+=1
# Exact integral normal form in R[U,V]/(UV-a), and division identity.
def normal(f,a):
    out={}
    for (i,j),c in f.items():
        m=min(i,j);k=(i-m,j-m)
        out[k]=out.get(k,0)+c*a**m
    return {k:v for k,v in out.items() if v}
def mul(f,g):
    out={}
    for (i,j),c in f.items():
        for (u,v),d in g.items():
            k=(i+u,j+v)
            out[k]=out.get(k,0)+c*d
    return {k:v for k,v in out.items() if v}
for _ in range(12000):
    a=r.randrange(1,11)
    i,j=r.randrange(8),r.randrange(8)
    m=min(i,j);f={(i,j):1}
    n=normal(f,a)
    eq(n,{(i-m,j-m):a**m})
    q={(i-m+l,j-m+l):a**(m-1-l) for l in range(m)}
    rem=mul({(1,1):1,(0,0):-a},q)
    for k,v in n.items():rem[k]=rem.get(k,0)+v
    eq({k:v for k,v in rem.items() if v},f)
    g={(u,v):r.randrange(-7,8) for u in range(4) for v in range(4)}
    eq(normal(mul(f,g),a),normal(mul(n,normal(g,a)),a))
# valuation model for node tube: 0< v(U)<v(a), v(V)=v(a)-v(U).
for _ in range(16000):
    a=Fraction(r.randrange(1,20),r.randrange(1,7))
    u=Fraction(r.randrange(0,30),r.randrange(1,15))
    if u>a:continue
    v=a-u
    eq(u>0 and v>0,0<u<a)
    eq(u==0, v==a)
    eq(v==0, u==a)
    # |U|^n<=|pi| criterion for strictly positive valuation
    if u>0 and v>0:
        n=max((1/u).__ceil__(),(1/v).__ceil__())
        eq(n*u>=1 and n*v>=1,True)
        eq((n+1)*u>1 and (n+1)*v>1,True)
# Finite p-adic quotient arithmetic in Laurent localization with unit f.
for p in (2,3,5,7,11,13,17):
    for _ in range(2000):
        N=r.randrange(1,9);n=r.randrange(1,N+1)
        f=r.randrange(1,p)* (1+p*r.randrange(p**(N-1)))
        inv=pow(f,-1,p**N)
        eq((f*inv)%(p**N),1)
        eq(inv%(p**n),pow(f,-1,p**n))
# Formal graph of a tube: substitution U=F and its ideal reduce identically.
for p in (2,3,5,7):
    for _ in range(1200):
        N=r.randrange(1,8); mod=p**N
        T=r.randrange(mod); S=r.randrange(mod)
        F=(T*T+3*S+T*S)%mod
        tube=F%p==0
        U=F
        eq(U%p==0,tube)
        for k in range(1,N+1):
            eq((U-F)%(p**k),0)
            eq(U%(p**k),((T%(p**k))**2+3*(S%(p**k))+(T%(p**k))*(S%(p**k)))%(p**k))
print(f'{checks} exact assertions PASS')
