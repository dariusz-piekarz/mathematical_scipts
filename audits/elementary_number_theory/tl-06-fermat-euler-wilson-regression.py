"""Finite exact regressions for Euler, Fermat, Wilson and unit products."""
from math import gcd,isqrt,prod,factorial
from itertools import product
import random

count=0
def check(a,b):
    global count
    assert a==b,(a,b)
    count+=1
def isprime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def fac(n):
    ds={};d=2
    while d*d<=n:
        while n%d==0:ds[d]=ds.get(d,0)+1;n//=d
        d+=1
    if n>1:ds[n]=ds.get(n,0)+1
    return ds
def phi(n):
    return prod(p**(e-1)*(p-1) for p,e in fac(n).items())
def vp(x,p):
    x=abs(x);v=0
    while x and x%p==0:x//=p;v+=1
    return v if x else float('inf')
for m in range(2,1001):
    units=[a for a in range(1,m) if gcd(a,m)==1]
    check(len(units),phi(m))
    for a in units[:min(20,len(units))]:
        check(pow(a,len(units),m),1)
    f=fac(m);e=f.get(2,0);r=len(f)-(2 in f)
    expected=(1 if e<=1 else 2 if e==2 else 4)*2**r
    H=[a for a in units if a*a%m==1]
    check(len(H),expected)
    direct=1
    for a in units:direct=direct*a%m
    wanted=-1 if m in (2,4) or (r==1 and e<=1) else 1
    check(direct,wanted%m)
    w=1
    for a in range(1,m):w=w*a%m
    check(w==m-1,isprime(m))
    if m>4 and not isprime(m):check(w,0)
    if isprime(m):
        for k in range(min(m,40)):
            check(factorial(m-1-k)%m,((-1)**(k+1)*pow(factorial(k),-1,m))%m)
        for a,b in product(range(-4,5),repeat=2):
            check(pow(a,m,m),a%m)
            check(pow(a+b,m,m),(pow(a,m,m)+pow(b,m,m))%m)

for m,n in product(range(1,80),repeat=2):
    if gcd(m,n)==1:check(phi(m*n),phi(m)*phi(n))

rng=random.Random(6)
for p in (2,3,5,7,11,13):
    for e in range(1,8):
        modulus=p**e
        for _ in range(200):
            a=rng.randrange(-2000,2000);n=rng.randrange(1,101)
            if not a:expected=0
            else:
                r=vp(a,p)
                if r*n>=e:expected=0
                else:
                    u=a//(p**r);s=n%phi(p**(e-r*n))
                    expected=(p**(r*n))*pow(u,s,p**(e-r*n))%modulus
            check(pow(a,n,modulus),expected)
for e in range(1,12):
    m=2**e
    roots=[x for x in range(m) if x*x%m==1]
    expected=[1] if e==1 else [1,3] if e==2 else sorted({1,m-1,1+m//2,(-1+m//2)%m})
    check(roots,expected)
check(pow(7,1001,40),7);check(pow(6,101,100),56)
print(f"TL-06: {count} exact checks PASS")
