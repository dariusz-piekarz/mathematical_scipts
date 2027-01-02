"""Finite exact regressions; full general assertions are proved in the chapter."""
from fractions import Fraction as F
from random import Random
from math import comb

checks=0
def check(c):
    global checks
    assert c
    checks+=1
def vp(x,p):
    x=F(x)
    if not x:return float('inf')
    a,b=abs(x.numerator),x.denominator
    v=0
    while a%p==0:a//=p;v+=1
    while b%p==0:b//=p;v-=1
    return v
def norm(x,p):
    v=vp(x,p)
    return F(0) if v==float('inf') else F(p)**(-v)
def polmul(a,b,N=None):
    k=len(a)+len(b)-1
    if N is not None:k=min(k,N+1)
    c=[F(0)]*k
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            if i+j<k:c[i+j]+=x*y
    return c
def scale(a,c):return [x*c for x in a]
def shift(a,z):
    return [sum((a[n]*comb(n,j)*z**(n-j) for n in range(j,len(a))),F(0))
            for j in range(len(a))]
def gauss(a,r,p):return max(norm(c,p)*r**i for i,c in enumerate(a))
def extremal(a,r,p):
    M=gauss(a,r,p)
    return tuple(i for i,c in enumerate(a) if norm(c,p)*r**i==M)
def ord0(a):return next(i for i,x in enumerate(a) if x)
rng=Random(20)
# Rouché: exact coefficient maxima preserved even on unrealized radii.
# Jensen formula for known factorization, including repeated zeros/zero root.
for p in (2,3,5,7):
    for _ in range(75):
        c=F(rng.choice((1,2,-3,5)))*F(p)**rng.randint(-3,3)
        m=rng.randint(0,3)
        roots=[F(rng.choice((1,2,-3,5)))*F(p)**rng.randint(-3,4)
               for j in range(rng.randint(0,7))]
        a=[F(0)]*m+[c]
        for z in roots:a=polmul(a,[F(1),-1/z])
        check(ord0(a)==m)
        for r in [F(p)**j for j in range(-4,5)]+[F(3,2),F(2,3)]:
            E=extremal(a,r,p)
            expected=norm(c,p)*r**m
            for z in roots:
                if norm(z,p)<=r:expected*=r/norm(z,p)
            check(gauss(a,r,p)==expected)
            check(min(E)==m+sum(norm(z,p)<r for z in roots))
            check(max(E)==m+sum(norm(z,p)<=r for z in roots))
            # Perturb arbitrary coefficient slots by sufficiently small
            # p-adic numbers; pad polynomial with high degree terms.
            b=a+[F(0),F(0)]
            for j in rng.sample(range(len(b)),min(3,len(b))):
                delta=F(1)
                while norm(delta,p)*r**j>=expected:delta*=p
                b[j]+=delta
            check(gauss([b[i]-(a[i] if i<len(a) else 0)
                         for i in range(len(b))],r,p)<expected)
            check(extremal(b,r,p)==E)

# Clusters of F(T)=(T-1)^2(T-p) at radius p^-2.
for p in (2,3,5,7,11):
    f=polmul(polmul([-1,F(1)],[-1,F(1)]),[-p,F(1)])
    r=F(p)**(-2)
    for k in range(5,14):
        g=f.copy();g[0]+=p**k
        for z,mu in ((F(1),2),(F(p),1)):
            a=shift(f,z);b=shift(g,z)
            check(gauss(a,r,p)==r**mu)
            check(extremal(a,r,p)==(mu,))
            check(extremal(b,r,p)==(mu,))
        check(max(extremal(g,F(1),p))==3)

# Formal local normal form: binomial root V(T)=(1+pT)^(1/m)
# truncated at degree 10, V^m=1+pT mod T^11, even p divides m.
for p in (2,3,5,7):
    for m in (1,2,p,2*p,p*p):
        V=[F(1)]
        for j in range(1,11):
            V.append(V[-1]*(F(1,m)-(j-1))*p/j)
        P=[F(1)]
        for _ in range(m):P=polmul(P,V,10)
        check(P==[F(1),F(p)]+[F(0)]*9)
        check(V[0]==1)

# Product P_N=prod(1-p^n T) on realized radii.
for p in (2,3,5):
    P=[F(1)]
    for n in range(1,16):
        Q=polmul(P,[F(1),F(-p**n)])
        for k in range(0,10):
            r=F(p)**k
            expected=F(p)**sum(max(0,k-j) for j in range(1,n+1))
            check(gauss(Q,r,p)==expected)
            diff=[Q[j]-(P[j] if j<len(P) else 0) for j in range(len(Q))]
            check(gauss(diff,r,p)==gauss(P,r,p)*F(p)**(k-n))
        P=Q

# Work with rational exponents of p in the open-disk infinite-zero example.
# For r=p^(-s), the nth factor's nonconstant term has log_p norm
# -s*n+1/n^2 and the sum of positive log_p factors is <=2.
for s in (F(1,100),F(1,20),F(1,3),F(1),F(3)):
    total=F(0)
    for n in range(1,501):
        e=-s*n+F(1,n*n)
        total+=max(F(0),e)
        check(total<=2)
        if n>=2:
            check(F(1,n*n)<=F(1,(n-1)*n))
        if n>=20:check(e<0)
# Essential singularity: unique dominating exponent at n=k,
# and every fixed multiplier T^N still exhibits divergent modulus.
for k in range(1,101):
    exponents=[-n*n+2*k*n for n in range(2*k+3)]
    check(max(exponents)==k*k)
    check(exponents.count(k*k)==1)
    check(max(v for i,v in enumerate(exponents) if i!=k)==k*k-1)
    for N in range(11):
        if k>2*N:check(k*k-2*k*N>0)
for p in (2,3,5,7):
    for k in range(2,20):
        w=F(1+p**k)
        check(norm((w-1)**2*(w-p),p)==norm(w-1,p)**2)
        w=F(p+p**k)
        check(norm((w-1)**2*(w-p),p)==norm(w-p,p))
print(f"{checks} exact checks PASS")
