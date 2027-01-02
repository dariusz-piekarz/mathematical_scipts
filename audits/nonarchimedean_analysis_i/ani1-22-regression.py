"""Exact finite checks for Hasse identities and parameter operators."""
from math import comb
from fractions import Fraction
from random import Random
from itertools import product

checks=0
def check(c):
    global checks
    assert c
    checks+=1
def B(m,n):
    if n<0:return 0
    if m>=0:return comb(m,n) if n<=m else 0
    return (-1)**n*comb(-m+n-1,n)
def padic_digits(n,p):
    out=[]
    while n:out.append(n%p);n//=p
    return out
def lucas(m,n,p):
    b=1
    while n or m:
        b=b*B(m%p,n%p)%p
        m//=p;n//=p
    return b
def trim(a,p):return {k:c%p for k,c in a.items() if c%p}
def add(a,b,p):
    c=dict(a)
    for k,v in b.items():c[k]=c.get(k,0)+v
    return trim(c,p)
def scale(a,c,p):return trim({k:v*c for k,v in a.items()},p)
def mul(a,b,p):
    C={}
    for i,x in a.items():
        for j,y in b.items():C[i+j]=C.get(i+j,0)+x*y
    return trim(C,p)
def power(a,n,p):
    if n==0:return {0:1}
    b={0:1}
    for _ in range(n):b=mul(b,a,p)
    return b
def deriv(a,n,p):return trim({m-n:c*B(m,n) for m,c in a.items()},p)
def compose(a,b,p):
    out={}
    for i,c in a.items():
        out=add(out,scale(power(b,i,p),c,p),p)
    return out
def ordered_parts(n,k):
    if k==0:
        if n==0:yield ()
        return
    for j in range(1,n-k+2):
        for tail in ordered_parts(n-j,k-1):yield (j,)+tail

# Integers, including negative exponents: Vandermonde and iterativity.
for m in range(-19,25):
    for k in range(-12,13):
        for n in range(13):
            check(B(m+k,n)==sum(B(m,i)*B(k,n-i) for i in range(n+1)))
    for i,j in product(range(13),repeat=2):
        check(B(m,j)*B(m-j,i)==B(i+j,i)*B(m,i+j))

rng=Random(22)
for p in (2,3,5,7,11):
    for m in range(250):
        for n in range(45):
            check(B(m,n)%p==lucas(m,n,p))
    for s in range(1,4):
        P=p**s
        for m in range(-2*P,2*P+1):
            for n in range(min(P,20)):
                check(B(m,n)%p==B(m%P,n)%p)
            for i in range(s):
                check(B(m,p**i)%p==(m%P//p**i)%p)
    # Polynomial and Laurent polynomial identities.
    for _ in range(40):
        A=trim({i:rng.randrange(p) for i in range(-4,7)},p)
        C=trim({i:rng.randrange(p) for i in range(-4,7)},p)
        for n in range(7):
            rhs={}
            for k in range(n+1):rhs=add(rhs,mul(deriv(A,k,p),deriv(C,n-k,p),p),p)
            check(deriv(mul(A,C,p),n,p)==rhs)
            for j in range(5):
                check(deriv(deriv(A,j,p),n,p)==scale(deriv(A,n+j,p),B(n+j,n),p))
            if A and deriv(A,n,p):check(min(deriv(A,n,p))>=min(A)-n)
    for _ in range(20):
        F=trim({i:rng.randrange(p) for i in range(6)},p)
        G=trim({i:rng.randrange(p) for i in range(1,5)},p)
        for n in range(6):
            rhs={}
            for k in range(n+1):
                tail={}
                for js in ordered_parts(n,k):
                    term={0:1}
                    for j in js:term=mul(term,deriv(G,j,p),p)
                    tail=add(tail,term,p)
                rhs=add(rhs,mul(compose(deriv(F,k,p),G,p),tail,p),p)
            check(deriv(compose(F,G,p),n,p)==rhs)
    # Parameter digit reduction, and two explicit difference quotients.
    for n in range(21):
        coefficients={i:rng.randrange(p) for i in range(30)}
        d=deriv(trim(coefficients,p),n,p)
        check(all(i>=0 for i in d))
        check(d.get(0,0)==coefficients[n])
        for k in range(1,7):
            if p**k>n>0:
                check(B(p**k,n)%p==0)
                check(B(p**k+n,n)%p==1)
    # Formal Taylor for negative powers: (1+Z)^m * (1+Z)^(-m)=1.
    for m in range(-12,13):
        for n in range(30):
            check(sum(B(m,i)*B(-m,n-i) for i in range(n+1))%p==(n==0))

# Mixed-variable Hasse identities, exact product and iterativity.
def madd(a,b,p):
    c=dict(a)
    for k,v in b.items():c[k]=c.get(k,0)+v
    return trim(c,p)
def mmul(a,b,p):
    c={}
    for i,v in a.items():
        for j,w in b.items():
            k=tuple(x+y for x,y in zip(i,j));c[k]=c.get(k,0)+v*w
    return trim(c,p)
def md(a,alpha,p):
    C={}
    for beta,v in a.items():
        if all(x>=y for x,y in zip(beta,alpha)):
            c=v
            for x,y in zip(beta,alpha):c*=B(x,y)
            C[tuple(x-y for x,y in zip(beta,alpha))]=c
    return trim(C,p)
for p in (2,3,5):
    for _ in range(20):
        A=trim({k:rng.randrange(p) for k in product(range(4),repeat=2)},p)
        C=trim({k:rng.randrange(p) for k in product(range(3),repeat=2)},p)
        for alpha in product(range(4),repeat=2):
            rhs={}
            for eta in product(*(range(i+1) for i in alpha)):
                nu=tuple(x-y for x,y in zip(alpha,eta))
                rhs=madd(rhs,mmul(md(A,eta,p),md(C,nu,p),p),p)
            check(md(mmul(A,C,p),alpha,p)==rhs)
            for gamma in product(range(3),repeat=2):
                k=tuple(x+y for x,y in zip(alpha,gamma))
                c=1
                for x,y in zip(k,alpha):c*=B(x,y)
                check(md(md(A,gamma,p),alpha,p)==scale(md(A,k,p),c,p))
for p in (2,3,5,7):
    N=12
    for _ in range(20):
        parameter={1:1, **{i:rng.randrange(p) for i in range(2,N)}}
        target=trim({i:rng.randrange(p) for i in range(N)},p)
        rem=dict(target)
        curpower={0:1}
        coeffs={}
        for j in range(N):
            coeffs[j]=rem.get(j,0)
            rem=add(rem,scale(curpower,-coeffs[j],p),p)
            check(all(i>j for i in rem))
            curpower={i:v for i,v in mul(curpower,parameter,p).items() if i<N}
        check(not rem)
        check({i:v for i,v in compose(trim(coeffs,p),parameter,p).items() if i<N}==target)
print(f"{checks} exact checks PASS")
