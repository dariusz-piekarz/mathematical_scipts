"""Finite exact regressions for modular operations and linear congruences."""
from itertools import product
from math import gcd,lcm
from fractions import Fraction
import random

count=0
def check(a,b):
    global count
    assert a==b,(a,b)
    count+=1
def modpow(a,n,m):
    r,s,e=1,a%m,n
    k=0
    while e:
        if e%2:r=r*s%m;k+=1
        s=s*s%m;k+=1
        e//=2
        check((r*pow(s,e,m))%m,pow(a,n,m))
    check(k<=2*n.bit_length(),True)
    return r
for m in range(1,51):
    for a,b in product(range(-20,21),repeat=2):
        check((a-b)%m==0,a%m==b%m)
        check((a+b)%m,(a%m+b%m)%m)
        check((a*b)%m,(a%m*(b%m))%m)
        c=a*a-6
        check((c*(a-b))%m==0,(a-b)%(m//gcd(c,m))==0)
        if m>=2:
            d=gcd(a,m)
            if d==1:check(a*pow(a,-1,m)%m,1)
            elif a%m:check((a*(m//d))%m,0)
    for a,b in product(range(-10,11),repeat=2):
        d=gcd(a,m);sol=[x for x in range(m) if (a*x-b)%m==0]
        if b%d: check(sol,[])
        else:
            mp=m//d;ap=a//d;bp=b//d
            x0=0 if mp==1 else (pow(ap,-1,mp)*bp)%mp
            check(sol,[x0+j*mp for j in range(d)])
for m,n,a,b in product(range(1,12),range(1,12),range(-8,9),range(-8,9)):
    check((a-b)%m==0 and (a-b)%n==0,(a-b)%lcm(m,n)==0)
rng=random.Random(4)
for _ in range(1000):
    m=rng.randrange(2,200);a=rng.randrange(-1000,1000);n=rng.randrange(0,2000)
    check(modpow(a,n,m),pow(a,n,m))
    b=rng.randrange(2,40);x=rng.randrange(0,10**9);t=x;ds=[]
    while t:
        t,r=divmod(t,b);ds.append(r)
    check(x%(b-1),sum(ds)%(b-1))
    check(x%(b+1),sum((-1)**i*r for i,r in enumerate(ds))%(b+1))
    h=rng.randrange(1,7)
    check(x%(b**h),sum(r*b**i for i,r in enumerate(ds[:h])))
for m in range(2,31):
    def rho(q):
        return q.numerator*pow(q.denominator,-1,m)%m
    for _ in range(100):
        a,b,c,d=[rng.randrange(1,200) for _ in range(4)]
        if gcd(b*d,m)==1:
            x,y=Fraction(a,b),Fraction(c,d)
            check(rho(x+y),(rho(x)+rho(y))%m)
            check(rho(x*y),rho(x)*rho(y)%m)
            check(rho(x)==0,x.numerator%m==0)
check(pow(37,-1,101),71);check(pow(3,101,17),5)
print(f"TL-04: {count} exact checks PASS")
