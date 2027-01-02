"""Exact Volkenborn moments, shift, Bernoulli recurrences and denominators."""
from fractions import Fraction as F
from math import comb
from itertools import product
from random import Random
rng=Random(2601)
checks=0
def check(c):
    global checks
    assert c
    checks+=1

def vp(x,p):
    t=0
    while x%p==0:x//=p;t+=1
    return t

def abs_p(x,p):
    if not x:return F(0)
    return F(p)**(vp(x.denominator,p)-vp(x.numerator,p))

def C(n,k):
    return comb(n,k) if 0<=k<=n else 0

def avg(f,p,n):
    N=p**n
    return sum((f(a) for a in range(N)),F(0))/N

for p in (2,3,5,7):
    for n in range(5):
        N=p**n
        for k in range(min(25,N+4)):
            direct=avg(lambda a:F(C(a,k)),p,n)
            check(direct==F(C(N,k+1),N)==F(C(N-1,k),k+1))
            check(abs_p(direct,p)<=k+1)
        for k in range(1,8):
            f=lambda a:F(a)**k
            check(avg(lambda a:f(a+1),p,n)-avg(f,p,n)==(f(N)-f(0))/N)
            for s in range(n+1):
                check(avg(f,p,n)==sum(avg(lambda a,b=b:f(b+p**s*a),p,n-s) for b in range(p**s))/p**s)
    # Exact non-Cauchy on the smaller weighted norms.
    for j in range(1,8):
        k=p**j-1
        check(abs_p(F((-1)**k,k+1),p)==p**j==k+1)

# Rational Bernoulli numbers and polynomials.
B=[F(1)]
for n in range(1,32):
    B.append(-sum(F(comb(n+1,j))*B[j] for j in range(n))/(n+1))
check(B[:5]==[1,F(-1,2),F(1,6),0,F(-1,30)])
def bern_poly(n,x):
    return sum(F(comb(n,j))*B[j]*x**(n-j) for j in range(n+1))
for n in range(1,31):
    if n>1 and n%2:check(B[n]==0)
    for x in (F(0),F(1,3),F(-2,5),F(3)):
        check(bern_poly(n,x+1)-bern_poly(n,x)==n*x**(n-1))
        check(bern_poly(n,1-x)==(-1)**n*bern_poly(n,x))
        for M in (2,3,5):
            check(bern_poly(n,M*x)==F(M)**(n-1)*sum(bern_poly(n,x+F(a,M)) for a in range(M)))
    for M in (1,2,7):
        check(sum(a**(n-1) for a in range(M))==(bern_poly(n,F(M))-B[n])/n)

def primes_to(n):
    return [p for p in range(2,n+1) if all(p%d for d in range(2,int(p**0.5)+1))]
for k in range(2,32,2):
    ps=[p for p in primes_to(k+1) if k%(p-1)==0]
    check((B[k]+sum((F(1,p) for p in ps),F(0))).denominator==1)
    prod=1
    for p in ps:prod*=p
    check(B[k].denominator==prod)
    for p in primes_to(k+7):
        check(abs_p(B[k],p)==p if k%(p-1)==0 else abs_p(B[k],p)<=1)
        t=p*B[k]
        check(t.denominator%p!=0)
        residue=t.numerator*pow(t.denominator,-1,p)%p
        check(residue==(p-1 if k%(p-1)==0 else 0))

for p in (2,3,5,7):
    for k in range(2,14,2):
        for n in range(2,5):
            a=sum(i**k for i in range(p**n))
            b=p*sum(i**k for i in range(p**(n-1)))
            check((a-b)%p**n==0)
            check(a%p**(n-1)==0)
            check(a//p**(n-1)%p==sum(i**k for i in range(p))%p)
# Exact uniform norm bounds for Volkenborn error, using doubled exponents.
for p in (2,3,5):
    for n in range(5):
        N=p**n
        for k in range(1,min(2*N+2,300)):
            e=F(comb(N-1,k)-(-1)**k,k+1)
            check(abs_p(e,p)<=(k+1)*min(1,F(k,N)))
            for R in (2,3,4,5,6):
                check(abs_p(e,p)**2 * N**min(R-2,2)<=(k+1)**R)
        k=p**(n+1)-1
        check(abs_p(F(comb(N-1,k)-(-1)**k,k+1),p)==k+1)
print(f"{checks} exact finite-model checks PASS")
