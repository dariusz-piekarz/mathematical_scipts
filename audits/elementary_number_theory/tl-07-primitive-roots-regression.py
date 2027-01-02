"""Finite exact regressions for primitive roots and unit groups."""
from math import gcd,lcm,prod,isqrt
from itertools import product
import random

count=0
def check(a,b):
    global count
    assert a==b,(a,b)
    count+=1
def isprime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def fac(n):
    ds={};d=2
    while d*d<=n:
        while n%d==0:ds[d]=ds.get(d,0)+1;n//=d
        d+=1
    if n>1:ds[n]=ds.get(n,0)+1
    return ds
def phi(n):return prod(p**(e-1)*(p-1) for p,e in fac(n).items())
def ordm(a,m):
    assert gcd(a,m)==1
    t=1;x=a%m
    while x!=1:
        x=x*a%m;t+=1
    return t
def order_factor(a,m):
    d=phi(m)
    for p in fac(d):
        while d%p==0 and pow(a,d//p,m)==1:d//=p
    return d
def vp(n,p):
    if n==0:return float('inf')
    v=0
    while n%p==0:n//=p;v+=1
    return v
def lam_pk(p,e):
    return 2**(e-2) if p==2 and e>=3 else p**(e-1)*(p-1)

for m in range(2,401):
    u=[a for a in range(1,m) if gcd(a,m)==1]
    N=phi(m)
    orders=[ordm(a,m) for a in u]
    lam=lcm(*orders)
    check(lam,max(orders));check(lam,lcm(*(lam_pk(p,e) for p,e in fac(m).items())))
    check(N%lam,0)
    f=fac(m);e=f.get(2,0);r=len(f)-(2 in f)
    expected=m in (2,4) or (r==1 and e<=1)
    check(N in orders,expected)
    check(orders.count(N),phi(N) if expected else 0)
    for a,o in zip(u,orders):
        check(N%o,0)
        check(order_factor(a,m),o)
        check(o==N,all(pow(a,N//q,m)!=1 for q in fac(N)))
        for k in (0,1,2,7):
            check(order_factor(pow(a,k,m),m),o//gcd(o,k))
    for a,b in zip(u[:10],reversed(u[-10:])):
        da,db=ordm(a,m),ordm(b,m)
        if gcd(da,db)==1:check(ordm(a*b%m,m),da*db)

for p in range(3,62):
    if not isprime(p):continue
    for h in range(1,p):
        if ordm(h,p)!=p-1:continue
        g=h if pow(h,p-1,p*p)!=1 else h+p
        check(vp(g**(p-1)-1,p),1)
        for e in range(1,5):
            check(order_factor(g,p**e),p**(e-1)*(p-1))
        for t in (1,2,3,p,p*p):
            check(vp(pow(g,(p-1)*t)-1,p),1+vp(t,p))
        break
    else: raise AssertionError(p)

for e in range(3,13):
    m=2**e
    reps={((-1)**s*pow(5,j,m))%m for s in (0,1) for j in range(2**(e-2))}
    check(reps,set(range(1,m,2)))
    check(order_factor(5,m),2**(e-2))
    check(order_factor(m-1,m),2)
for t in range(1,241):
    check(vp(5**t-1,2),2+vp(t,2))
check(ordm(3,17),16);check(ordm(2,17),8);check(ordm(29,72),6)
print(f"TL-07: {count} exact checks PASS")
