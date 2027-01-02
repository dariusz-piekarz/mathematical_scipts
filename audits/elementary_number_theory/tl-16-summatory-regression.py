from math import gcd,isqrt,prod
from fractions import Fraction
from functools import lru_cache

checks=0

def check(condition):
    global checks
    assert condition
    checks+=1

@lru_cache(maxsize=None)
def divs(n):
    return tuple(d for d in range(1,n+1) if n%d==0)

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

def jordan(k,n):
    return prod(p**(k*e)-p**((e-1)*k) for p,e in factor(n))

def f(a):
    return a%5-2

def g(b):
    return Fraction(b%7-3,2)

def pref(fun,N):
    out=[0]
    for n in range(1,N+1):
        out.append(out[-1]+fun(n))
    return out

N=500
F,G=pref(f,N),pref(g,N)
T=pref(lambda n:sum(f(d)*g(n//d) for d in divs(n)),N)
D=pref(lambda n:len(divs(n)),N)
for x in range(1,N+1):
    for y in range(1,isqrt(x)+2):
        z=x//y
        if z>=1 and y*z<=x<(y+1)*(z+1):
            v=sum(f(a)*G[x//a] for a in range(1,y+1))
            v+=sum(g(b)*F[x//b] for b in range(1,z+1))
            v-=F[y]*G[z]
            check(v==T[x])
    y=isqrt(x)
    check(D[x]==2*sum(x//d for d in range(1,y+1))-y*y)
    check(sum(mu(d)*(x//d) for d in range(1,x+1))==1)
check(D[100]==482)

for k in range(1,6):
    S=pref(lambda n:n**k,N)
    sig=pref(lambda n:sum(d**k for d in divs(n)),N)
    J=pref(lambda n:jordan(k,n),N)
    for x in range(1,121):
        for b in range(1,x+1):
            t=Fraction(x,b)
            n=x//b
            check(abs(S[n]-t**(k+1)/(k+1))<=2**k*t**k)
        check(sig[x]==sum(S[x//b] for b in range(1,x+1)))
        check(J[x]==sum(mu(b)*S[x//b] for b in range(1,x+1)))
        # Signed summands bounded by exact rational power-sum error.
        z=Fraction(x**(k+1),k+1)
        err=2**k*sum(Fraction(x,b)**k for b in range(1,x+1))
        check(abs(sig[x]-z*sum(Fraction(1,b**(k+1)) for b in range(1,x+1)))<=err)
        check(abs(J[x]-z*sum(Fraction(mu(b),b**(k+1)) for b in range(1,x+1)))<=err)
for n in range(1,101):
    check(sum(gcd(a,b)==1 for a in range(1,n+1) for b in range(1,n+1))==
          2*sum(jordan(1,b) for b in range(1,n+1))-1)
    check(sum(Fraction(sum(divs(a)),a) for a in range(1,n+1))==
          sum(Fraction(n//d,d) for d in range(1,n+1)))
# Exact tail comparison using telescoping rational bound for s=2.
for n in range(1,101):
    check(sum(Fraction(1,j*j) for j in range(n+1,3*n+1))<=Fraction(1,n))
print(f"TL-16: {checks} exact checks PASS")
