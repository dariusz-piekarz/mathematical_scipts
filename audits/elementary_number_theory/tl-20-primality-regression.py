from math import gcd,isqrt,prod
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

def prime(n):
    return n>=2 and not any(n%d==0 for d in range(2,isqrt(n)+1))

def jacobi(a,n):
    r=1
    for p,e in factor(n):
        if a%p==0:
            return 0
        z=pow(a,(p-1)//2,p)
        r*=(-1 if z==p-1 else 1)**e
    return r

def oddsplit(n):
    s=0
    while n%2==0:
        n//=2
        s+=1
    return s,n

def strong(a,n):
    if gcd(a,n)!=1:
        return False
    s,d=oddsplit(n-1)
    v=pow(a,d,n)
    if v==1:
        return True
    for j in range(s):
        if v==n-1:
            return True
        v=v*v%n
    return False

def strong_formula(n):
    s,d=oddsplit(n-1)
    ss=[]
    D=1
    for p,e in factor(n):
        si,ui=oddsplit(p**(e-1)*(p-1))
        ss.append(si)
        D*=gcd(d,ui)
    r=len(ss)
    t=min(s,*ss)
    return D*(1+sum(2**(r*j) for j in range(t)))

def korselt(n):
    return (not prime(n) and all(e==1 and (n-1)%(p-1)==0 for p,e in factor(n)))

for n in range(2,1201):
    U=[a for a in range(1,n) if gcd(a,n)==1]
    F=[a for a in U if pow(a,n-1,n)==1]
    if not prime(n):
        check((F==U)==korselt(n))
        check((all(pow(a,n,n)==a for a in range(n)))==korselt(n))
        if F!=U:
            check(2*len(F)<=len(U))
    else:
        check(F==U)
    if n%2 and n>=3:
        E=[a for a in U if pow(a,(n-1)//2,n)==jacobi(a,n)%n]
        L=[a for a in U if strong(a,n)]
        check(len(L)==strong_formula(n))
        check(set(L)<=set(F))
        if prime(n):
            check(E==U and L==U)
        else:
            check(2*len(E)<=len(U))
            check(4*len(L)<=n-1)
            if n!=9:
                check(4*len(L)<=len(U))
for n in range(2,151):
    ps=[p for p,e in factor(n-1)]
    cert=any(pow(a,n-1,n)==1 and
             all(pow(a,(n-1)//p,n)!=1 for p in ps)
             for a in range(1,n))
    check(cert==prime(n))
    for F in range(1,n):
        if (n-1)%F or F*F<=n:
            continue
        cert=all(any(pow(a,n-1,n)==1 and gcd(pow(a,(n-1)//p,n)-1,n)==1
                     for a in range(1,n)) for p,e in factor(F))
        if cert:
            check(prime(n))
        if prime(n):
            check(cert)
check(pow(2,340,341)==1 and not strong(2,341))
check(korselt(561) and korselt(1105))
check(pow(2,100,101)==1 and gcd(pow(2,20,101)-1,101)==1)
print(f"TL-20: {checks} exact checks PASS")
