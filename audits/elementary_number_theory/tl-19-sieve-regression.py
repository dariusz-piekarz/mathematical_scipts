from math import gcd,isqrt,prod,lcm
from fractions import Fraction
from itertools import combinations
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

def mu(n):
    fs=factor(n)
    return 0 if any(e>=2 for _,e in fs) else (-1)**len(fs)

@lru_cache(maxsize=None)
def divs(n):
    return tuple(d for d in range(1,n+1) if n%d==0)

def rfree(n,r):
    return all(e<r for _,e in factor(n))

def sieve(N):
    marked=[False]*(N+1)
    for p in range(2,isqrt(N)+1):
        if not marked[p]:
            for n in range(p*p,N+1,p):
                marked[n]=True
    return [n for n in range(2,N+1) if not marked[n]]

def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

P=sieve(10000)
check(P==[n for n in range(2,10001) if prime(n)])
for N in range(2,301):
    check(sieve(N)==[p for p in P if p<=N])
    Ps=[p for p in P if p<=isqrt(N)]
    q=prod(Ps)
    # Use subset products rather than enumerate all integers to primorial.
    D=[(prod(c),(-1)**len(c)) for j in range(len(Ps)+1) for c in combinations(Ps,j)]
    S=sum(gcd(n,q)==1 for n in range(1,N+1))
    check(S==sum(sign*(N//d) for d,sign in D))
    check(S+len(Ps)-1==sum(p<=N for p in P))

for size in range(6):
    ps=P[:size]
    q=prod(ps)
    D=[(prod(c),len(c)) for j in range(size+1) for c in combinations(ps,j)]
    for x in range(1,151):
        A=[n for n in range(1,x+1) if (n%7 in (1,2,4))]
        S=sum(gcd(n,q)==1 for n in A)
        check(sum((-1)**j*sum(n%d==0 for n in A) for d,j in D)==S)
        for k in range(size+2):
            T=sum((-1)**j*sum(n%d==0 for n in A) for d,j in D if j<=k)
            check(T>=S if k%2==0 else T<=S)
        exact=sum(gcd(n,q)==1 for n in range(1,x+1))
        density=prod(Fraction(p-1,p) for p in ps)
        check(abs(exact-x*density)<=2**size)

for r in range(2,6):
    for x in range(1,501):
        ds=[]
        d=1
        while d**r<=x:
            ds.append(d)
            d+=1
        check(sum(rfree(n,r) for n in range(1,x+1))==sum(mu(d)*(x//d**r) for d in ds))
    for q in range(1,17):
        for a in range(q):
            for x in (20,50,100,200):
                actual=sum(n%q==a and rfree(n,r) for n in range(1,x+1))
                ds=[d for d in range(1,x+1) if d**r<=x]
                value=0
                finite=Fraction(0)
                for d in ds:
                    if a%gcd(q,d**r)==0:
                        count=sum(n%q==a and n%d**r==0 for n in range(1,x+1))
                        check(abs(Fraction(count)-Fraction(x,lcm(q,d**r)))<=1)
                        value+=mu(d)*count
                        finite+=mu(d)*Fraction(x,lcm(q,d**r))
                check(value==actual)
                check(abs(value-finite)<=len(ds))
                if any(q%(p**r)==0 and a%(p**r)==0 for p,_ in factor(q)):
                    check(actual==0)
            ps=P[:7]
            D=[prod(c) for j in range(len(ps)+1) for c in combinations(ps,j)]
            A=sum(Fraction(mu(d)*gcd(q,d**r),d**r)
                  for d in D if a%gcd(q,d**r)==0)
            B=prod(1-Fraction(gcd(p**r,q),p**r) if a%gcd(p**r,q)==0 else 1 for p in ps)
            check(A==B)
check(sum(rfree(n,2) for n in range(1,101))==61)
print(f"TL-19: {checks} exact checks PASS")
