"""Finite exact regressions for AP-25 (not substitutes for algebraic proofs)."""
from itertools import product
from random import Random
from math import comb

checks=0
def check(ok):
    global checks
    assert ok
    checks+=1

# In the p-basis {t} of F_p(t), group any polynomial by its exponents
# modulo p^n, take coefficient p^n roots, and compare the induced lift
# t -> t+x in F_p[t,x]/(x^(p^n)).
rng=Random(25)
def subst_poly(coeff,p,N):
    res={}
    for i,c in enumerate(coeff):
        for j in range(min(i+1,N)):
            key=(i-j,j)
            res[key]=(res.get(key,0)+c*comb(i,j))%p
    return {k:v for k,v in res.items() if v}
def lifted_group(coeff,p,n):
    q=p**n
    res={}
    # (sum c_r t^r + x)^(q) mod x^q has x term killed.
    for i,c in enumerate(coeff):
        r,b=divmod(i,q)
        for j in range(min(b+1,q)):
            key=(r*q+b-j,j)
            res[key]=(res.get(key,0)+c*comb(b,j))%p
    return {k:v for k,v in res.items() if v}
for p in (2,3,5,7):
    for n in (1,2,3):
        q=p**n
        for _ in range(60):
            coeff=[rng.randrange(p) for _ in range(min(65,3*q+4))]
            check(lifted_group(coeff,p,n)==subst_poly(coeff,p,q))
            v=lifted_group(coeff,p,n+1)
            check({k:c for k,c in v.items() if k[1]<q}==lifted_group(coeff,p,n))
# Distinguish residue field section t->t from chosen lift t->t+x.
for p in (2,3,5,7):
    check(subst_poly([0,1],p,p)=={(1,0):1,(0,1):1})
    check({(t,x):v for (t,x),v in subst_poly([0,1],p,p).items() if x==0}=={(1,0):1})

# Characteristic p^m coefficient rings: kernel of Z/p^N -> Z/p^m is p^m,
# verify residue and each unit when N>=m.
for p in (2,3,5):
    for N in range(1,5):
        mod=p**N
        for m in range(1,N+1):
            q=p**m
            check({a for a in range(mod) if a%q==0}==set(range(0,mod,q)))
            for a in range(mod):
                if a%p:check(a%q!=0)

# In Z/p^m[X]/(X^2-p), X^2=p; powers of X and p are compatible.
for p in (2,3,5,7):
    for m in range(1,5):
        mod=p**m
        def mul(x,y):
            a,b=x;c,d=y
            return ((a*c+p*b*d)%mod,(a*d+b*c)%mod)
        x=(0,1);a=(1,0)
        for n in range(2*m+1):
            j,r=divmod(n,2)
            v=pow(p,j,mod)
            check(a==((v,0) if r==0 else (0,v)))
            a=mul(a,x)
print(f"AP-25: {checks} exact checks PASS")
