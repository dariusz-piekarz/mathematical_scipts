"""Finite exact regressions; general theorems are proved in ANI1-36."""
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial

checks=0
def check(ok):
    global checks
    assert ok
    checks+=1

# Hahn polynomials with lex Z² exponents over finite prime fields.
def ibinom(m,n):
    if n==0: return 1
    if m>=0: return comb(m,n)
    return (-1)**n*comb(-m+n-1,n)

def add(a,b,p,sgn=1):
    return {k:c for k in a.keys()|b.keys()
            if (c:=(a.get(k,0)+sgn*b.get(k,0))%p)}

def mul(a,b,p):
    c={}
    for x,u in a.items():
        for y,v in b.items():
            r=(x[0]+y[0],x[1]+y[1])
            c[r]=(c.get(r,0)+u*v)%p
    return {k:v for k,v in c.items() if v}
def H(f,r,p):
    return {(a,b-r):d for (a,b),c in f.items()
            if (d:=c*ibinom(b,r)%p)}
def D(f,p,sigma):
    return {(a+sigma[0],b+sigma[1]):d for (a,b),c in f.items()
            if (d:=c*(a+2*b)%p)}
def scale(f,n,p):
    return {k:d for k,c in f.items() if (d:=c*n%p)}
def val(f): return min(f) if f else None
keys=[(-1,-2),(0,-3),(0,0),(0,1),(1,3)]
samples=[{}]+[{k:1} for k in keys]+[{a:1,b:2} for a,b in product(keys,repeat=2) if a<b]
for p in (2,3,5):
    for f,g in product(samples,repeat=2):
        for r in range(5):
            out={}
            for i in range(r+1):
                out=add(out,mul(H(f,i,p),H(g,r-i,p),p),p)
            check(H(mul(f,g,p),r,p)==out)
        for sigma in [(0,-1),(1,0)]:
            check(D(mul(f,g,p),p,sigma)==add(mul(D(f,p,sigma),g,p),mul(f,D(g,p,sigma),p),p))
    for f in samples:
        for r,s in product(range(5),repeat=2):
            check(H(H(f,s,p),r,p)==scale(H(f,r+s,p),comb(r+s,r),p))
        for r in range(5):
            h=H(f,r,p)
            if h: check(val(h)>=(val(f)[0],val(f)[1]-r))
    check(H({(0,p):1},1,p)=={})
    check(H({(0,p):1},p,p)=={(0,0):1})

# First nonzero Hasse derivative and finite-level kernel, including
# negative exponents (the exact generalized binomial is integral).
for p in (2,3,5):
    for e in range(1,4):
        for m in range(-60,61):
            check(all(ibinom(m,r)%p==0 for r in range(1,p**e))==(m%p**e==0))
            if m:
                a=abs(m);s=0
                while a%p==0:
                    s+=1;a//=p
                r=p**s
                check(ibinom(m,r)%p!=0)
                check(all(ibinom(m,i)%p==0 for i in range(1,r)))

# Rational-coefficient formal power series truncated at degree M.
M=18
zero=Q(0)
one={0:Q(1)}
def qadd(a,b,sgn=1):
    return {i:d for i in a.keys()|b.keys()
            if (d:=a.get(i,zero)+sgn*b.get(i,zero))}
def qmul(a,b):
    c={}
    for i,x in a.items():
        for j,y in b.items():
            if i+j<=M: c[i+j]=c.get(i+j,zero)+x*y
    return {i:c0 for i,c0 in c.items() if c0}
def qscale(a,k):
    return {i:c*k for i,c in a.items() if c*k}
def qpow(a,n):
    b=one
    for _ in range(n): b=qmul(b,a)
    return b
def evalp(coeff,x):
    s={}
    for c in reversed(coeff): s=qadd({0:c} if c else {},qmul(s,x))
    return s
def exp(x): return evalp([Q(1,factorial(n)) for n in range(M+1)],x)
def log1(x): return evalp([zero]+[Q((-1)**(n+1),n) for n in range(1,M+1)],x)
def deriv(f): return {i-1:i*c for i,c in f.items() if i and i<=M}
def cut(f,n=M-1): return {i:c for i,c in f.items() if i<=n}
def geom(x): return evalp([Q((-1)**n) for n in range(M+1)],x)
pts=[{}, {1:Q(1)}, {2:Q(-2),3:Q(1)}, {3:Q(2,3),5:Q(1)}]
for h in pts:
    e=exp(h); l=log1(h)
    check(log1(qadd(e,one,-1))==h)
    check(exp(l)==qadd(one,h))
    check(cut(deriv(e))==cut(qmul(e,deriv(h))))
    check(cut(deriv(l))==cut(qmul(geom(h),deriv(h))))
    if h:
        a=min(h)
        for N in range(M//a):
            t1=evalp([Q(1,factorial(n)) for n in range(N+1)],h)
            t2=evalp([zero]+[Q((-1)**(n+1),n) for n in range(1,N+1)],h)
            check(min(qadd(e,t1,-1))==(N+1)*a)
            check(min(qadd(l,t2,-1))==(N+1)*a)
for h,u in product(pts,repeat=2):
    check(exp(qadd(h,u))==qmul(exp(h),exp(u)))
    if u:
        a=min(u)
        if 2*a<=M:
            de=qadd(qadd(exp(qadd(h,u)),exp(h),-1),qmul(exp(h),u),-1)
            dl=qadd(qadd(log1(qadd(h,u)),log1(h),-1),qmul(geom(h),u),-1)
            check(min(de)==2*a)
            check(min(dl)==2*a)

# Finite Taylor shifts with arbitrary Hahn-polynomial increments.
for coeff in product([Q(0),Q(1),Q(-2)],repeat=4):
    for x,h in product(pts,repeat=2):
        if not h: continue
        direct=evalp(coeff,qadd(x,h))
        pieces={}
        for j in range(len(coeff)):
            bj={}
            for n in range(j,len(coeff)):
                bj=qadd(bj,qscale(qpow(x,n-j),coeff[n]*comb(n,j)))
            pieces=qadd(pieces,qmul(bj,qpow(h,j)))
        check(pieces==direct)

print(f"{checks} exact checks PASS")
