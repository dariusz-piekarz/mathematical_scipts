"""Finite exact arithmetic checks for TL-03."""
from math import gcd,lcm,comb,factorial,isqrt,prod
from fractions import Fraction as F
from collections import Counter
from itertools import product
import random

count=0
def check(a,b):
    global count
    assert a==b,(a,b)
    count+=1
def isprime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def trial(n):
    r=n;d=2;out=[]
    while d*d<=r:
        if r%d: d+=1
        else: out.append(d);r//=d
    if r>1:out.append(r)
    return out
def vp(n,p):
    if not n:return float('inf')
    n=abs(n);v=0
    while n%p==0:
        n//=p;v+=1
    return v
def vq(q,p):return float('inf') if not q else vp(q.numerator,p)-vp(q.denominator,p)
def legendre(n,p):
    t=n;v=0
    while t:
        t//=p;v+=t
    return v
def digits(n,p):
    s=0
    while n:
        n,r=divmod(n,p);s+=r
    return s
for n in range(1,20001):
    factors=trial(n)
    check(prod(factors),n)
    check(all(isprime(p) for p in factors),True)
    check(factors,sorted(factors))
    for p,e in Counter(factors).items():check(vp(n,p),e)
    if n>1 and not isprime(n):check(min(factors)<=isqrt(n),True)
for a,b,c in product(range(-6,7),repeat=3):
    check(gcd(a,lcm(b,c)),lcm(gcd(a,b),gcd(a,c)))
    check(lcm(a,gcd(b,c)),gcd(lcm(a,b),lcm(a,c)))
for a,b in product(range(-45,46),repeat=2):
    for p in (2,3,5,7,11,13):
        check(vp(a*b,p),vp(a,p)+vp(b,p))
        check(vp(gcd(a,b),p),min(vp(a,p),vp(b,p)))
        check(vp(lcm(a,b),p),max(vp(a,p),vp(b,p)))
        check(vp(a+b,p)>=min(vp(a,p),vp(b,p)),True)
        if vp(a,p)!=vp(b,p):check(vp(a+b,p),min(vp(a,p),vp(b,p)))
        if a*b and a%b==0:check(vp(b,p)<=vp(a,p),True)
rng=random.Random(3)
for _ in range(1000):
    x=F(rng.randint(-1000,1000),rng.randint(1,100))
    y=F(rng.randint(-1000,1000),rng.randint(1,100))
    for p in (2,3,5,7,11):
        check(vq(x*y,p),vq(x,p)+vq(y,p))
        if y:check(vq(x/y,p),vq(x,p)-vq(y,p))
        check(vq(x+y,p)>=min(vq(x,p),vq(y,p)),True)
        if vq(x,p)!=vq(y,p):check(vq(x+y,p),min(vq(x,p),vq(y,p)))
for n in range(301):
    f=factorial(n)
    for p in (2,3,5,7,11,13,17,19):
        check(vp(f,p),legendre(n,p))
        check(legendre(n,p),F(n-digits(n,p),p-1))
        if n<=80:
            for k in range(n+1):
                check(vp(comb(n,k),p),legendre(n,p)-legendre(k,p)-legendre(n-k,p))
check(59*509,30031)
check(gcd(756,840),84);check(lcm(756,840),7560)
check(vp(factorial(100),5),24)
print(f"TL-03: {count} exact checks PASS")
