from math import gcd,isqrt,prod
from fractions import Fraction
from itertools import product
from functools import lru_cache

checks=0

def check(condition):
    global checks
    assert condition
    checks+=1

@lru_cache(maxsize=None)
def factor(n):
    k=2
    out=[]
    while k*k<=n:
        v=0
        while n%k==0:
            n//=k
            v+=1
        if v:
            out.append((k,v))
        k+=1
    if n>1:
        out.append((n,1))
    return tuple(out)

@lru_cache(maxsize=None)
def divs(n):
    return tuple(d for d in range(1,n+1) if n%d==0)

def sigma(n,s):
    return prod(sum(Fraction(p)**(j*s) for j in range(e+1)) for p,e in factor(n))

def mu(n):
    fs=factor(n)
    return 0 if any(e>=2 for _,e in fs) else (-1)**len(fs)

def liouville(n):
    return (-1)**sum(e for _,e in factor(n))

def jordan(k,n):
    return prod(p**(k*e)-p**(k*(e-1)) for p,e in factor(n))

def omega(n):
    return len(factor(n))

def Omega(n):
    return sum(e for _,e in factor(n))

def rad(n):
    return prod(p for p,_ in factor(n))

for n in range(1,801):
    D=divs(n)
    for s in (-2,-1,0,1,2,3):
        check(sigma(n,s)==sum(Fraction(d)**s for d in D))
        check(sigma(n,-s)==sigma(n,s)*Fraction(n)**(-s))
    check(prod(D)**2==n**len(D))
    check((len(D)%2==1)==(isqrt(n)**2==n))
    check(sum(mu(d) for d in D)==(n==1))
    check(sum(liouville(d) for d in D)==(isqrt(n)**2==n))
    for r in range(2,6):
        check(sum(mu(d) for d in D if n%(d**r)==0)==all(e<r for _,e in factor(n)))
    check(mu(n)**2==all(e==1 for _,e in factor(n)))
    for k in (1,2,3,4):
        check(sum(jordan(k,d) for d in D)==n**k)
    check(jordan(1,n)==sum(gcd(a,n)==1 for a in range(n)))
for n in range(1,31):
    for k in (1,2,3):
        check(jordan(k,n)==sum(gcd(n,*xs)==1 for xs in product(range(n),repeat=k)))
for m in range(1,81):
    for n in range(1,81):
        check(liouville(m*n)==liouville(m)*liouville(n))
        check(Omega(m*n)==Omega(m)+Omega(n))
        if gcd(m,n)==1:
            check(mu(m*n)==mu(m)*mu(n))
            check(rad(m*n)==rad(m)*rad(n))
            check(omega(m*n)==omega(m)+omega(n))
            for s in (-1,0,1,2):
                check(sigma(m*n,s)==sigma(m,s)*sigma(n,s))
            for k in (1,2,3):
                check(jordan(k,m*n)==jordan(k,m)*jordan(k,n))
check(sigma(360,1)==1170)
check(sigma(360,-1)==Fraction(13,4))
check(jordan(2,12)==96)
print(f"TL-14: {checks} exact checks PASS")
