"""Finite models for translation residues, factorial valuations and truncated exp."""
from fractions import Fraction as Q
from math import factorial
from itertools import product
count=0
def check(c):
    global count
    assert c
    count+=1
def vp(n,p):
    assert n != 0
    n=abs(n);k=0
    while n%p==0:n//=p;k+=1
    return k
def digitsum(n,p):
    s=0
    while n:s+=n%p;n//=p
    return s
for p in (2,3,5,7,11):
    f=1
    for n in range(1,420):
        f*=n
        check(vp(f,p)*(p-1)==n-digitsum(n,p))
    for k in range(1,7):
        n=p**k
        check(n-digitsum(n,p)==n-1)
    for n in range(1,6):
        q=p**n
        for x,m in product(range(-25,26),range(-8,9)):
            t=q*m
            r=x%q
            check((x+t)%q==r)
            check((x-r)%q==0)
            if t:
                check(Q((x+t-r)-(x-r),t)==1)
# Truncated exp in algebra F_p[X]/(X^p), X corresponding to nilpotent A.
def polyadd(a,b,p):return tuple((x+y)%p for x,y in zip(a,b))
def polymul(a,b,p):
    return tuple(sum(a[i]*b[j-i] for i in range(j+1))%p for j in range(p))
def exp(t,p):return tuple(pow(t,j,p)*pow(factorial(j),-1,p)%p for j in range(p))
def derivative(a,p):return tuple((j*a[j])%p for j in range(1,len(a)))+(0,)
for p in (2,3,5,7,11,13):
    for s,t in product(range(p),repeat=2):
        check(polymul(exp(s,p),exp(t,p),p)==exp((s+t)%p,p))
    for t in range(p):
        check(polymul(exp(t,p),exp(-t,p),p)==(1,)+(0,)*(p-1))
        # Coefficients of t-derivative of exp in each power of A.
        for j in range(1,p):
            check(j*pow(t,j-1,p)*pow(factorial(j),-1,p)%p==exp(t,p)[j-1])
    # Block recurrence in E = F_p[X]/(X^p), A acts by multiplication by X.
    def A(v):return (0,)+v[:-1]
    def Ap(v,j):
        for _ in range(j):v=A(v)
        return v
    for v0,v1 in (((1,)+(0,)*(p-1),(0,)*(p-1)+(1,)),((1,)*p,tuple(range(p)))):
        coeff=[tuple(pow(factorial(j),-1,p)*a%p for a in Ap(v,j)) for v in (v0,v1) for j in range(p)]
        for n in range(len(coeff)-1):
            check(tuple((n+1)*a%p for a in coeff[n+1])==A(coeff[n]))
        check(A(coeff[-1])==(0,)*p)
    # Frobenius identity: over F_p[t], binomial middle terms vanish.
    from math import comb
    check(all(comb(p,k)%p==0 for k in range(1,p)))
# Exact exponents in the unbounded diagonal analytic-vector example.
for p in (2,3,5,7):
    for m in range(1,64):
        n=2*m
        e=min(i*i-n*i for i in range(1,3*m+1))
        check(e==-m*m)
        check(Q(p)**(-e)==Q(p)**(m*m))
# Lucas' digit rule and additive representation coefficient law.
from math import comb
for p in (2,3,5,7,11):
    for n in range(120):
        for m in range(n+1):
            a,b=n,m; c=1
            while a or b:
                ni,mi=a%p,b%p
                c=c*(comb(ni,mi) if mi<=ni else 0)%p
                a//=p;b//=p
            check(comb(n,m)%p==c)
    for k in range(1,8):
        n=p**k
        check(n-digitsum(n,p)==n-1)
print(f'{count} exact assertions PASS')
