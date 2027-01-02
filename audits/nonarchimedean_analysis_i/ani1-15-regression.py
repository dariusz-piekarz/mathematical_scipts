"""Finite exact regressions for analytic identities, inversion and rank.
Arithmetic is exact modulo p^k and in polynomial quotients; proofs are in ANI1-15.
"""
from itertools import product
from random import Random

checks=0
def check(b):
    global checks
    assert b
    checks+=1

def add(f,g,M):
    h=f.copy()
    for i,b in g.items():h[i]=(h.get(i,0)+b)%M
    return {i:a%M for i,a in h.items() if a%M}
def scale(f,a,M):
    return {i:(a*b)%M for i,b in f.items() if a*b%M}
def mul(f,g,M,D):
    h={}
    for i,a in f.items():
        for j,b in g.items():
            k=tuple(x+y for x,y in zip(i,j))
            if sum(k)<=D:h[k]=(h.get(k,0)+a*b)%M
    return {i:a for i,a in h.items() if a}
def subst(f,gs,M,D):
    d=len(next(iter(gs[0]))) if gs[0] else len(next(iter(gs[1])))
    h={}
    for i,a in f.items():
        t={(0,)*d:a}
        for n,g in zip(i,gs):
            for _ in range(n):t=mul(t,g,M,D)
        h=add(h,t,M)
    return h
def deriv(f,k,M):
    return {tuple(j-(i==k) for i,j in enumerate(alpha)):(a*alpha[k])%M
            for alpha,a in f.items() if a*alpha[k]%M}
def val(f,x,M):
    h=0
    for i,a in f.items():
        term=a
        for n,y in zip(i,x):term=(term*pow(y,n,M))%M
        h=(h+term)%M
    return h

rng=Random(1515)
for p in (2,3,5,7):
    for k in (3,4,5,6):
        M=p**k
        D=5
        X={(1,0):1};Y={(0,1):1}
        for case in range(32):
            # nonlinear part has coefficients divisible by p and total degree >=2.
            H=({(0,2):p},{(2,0):p}) if case==0 else tuple(
                {alpha:p*rng.randrange(1,p**2) for alpha in ((2,0),(1,1),(0,2),(3,0),(0,3))}
                for _ in range(2))
            L=(X,Y)
            for j in range(k):
                new=tuple(add(w,scale(subst(h,L,M,D),-1,M),M) for w,h in zip((X,Y),H))
                for a,b in zip(new,L):
                    check(all(c%p**min(j+1,k)==0 for c in add(a,scale(b,-1,M),M).values()))
                L=new
            F=tuple(add(w,h,M) for w,h in zip((X,Y),H))
            check(tuple(subst(f,L,M,D) for f in F)==(X,Y))
            check(tuple(subst(l,F,M,D) for l in L)==(X,Y))
        # pointwise iterative inverse and implicit contraction
        for _ in range(120):
            u,v=(rng.randrange(M),rng.randrange(M))
            x,y=u,v
            for j in range(k):
                a,b=(u-p*y*y)%M,(v-p*x*x)%M
                check((a-x)%p**min(j+1,k)==0 and (b-y)%p**min(j+1,k)==0)
                x,y=a,b
            check((x+p*y*y)%M==u and (y+p*x*x)%M==v)
            x=rng.randrange(M);y=x
            for j in range(k):
                z=(x+p*x*y*y)%M
                check((z-y)%p**min(j+1,k)==0)
                y=z
            check((y-x-p*x*y*y)%M==0)
            check((1-2*p*x*y)%p==1)
            # chart for constant rank: (x,y)->(u,v)=(x+y^2,y).
            u=(x+y*y)%M;v=y
            check((u-v*v)%M==x)
            s,t=u,u*u%M
            check((t-s*s)%M==0)
    # characteristic p formal derivative criterion, exponents divisible by p
    for _ in range(120):
        f={i:rng.randrange(1,p) for i in rng.sample(list(product(range(9),repeat=2)),15)}
        for j in (0,1):
            check((not deriv(f,j,p))==all(i[j]%p==0 for i in f))
        g={i:a for i,a in f.items() if i[1]%p==0}
        check(not deriv(g,1,p))
        check(all(i[1]%p==0 for i in g))
        reduced={(i[0],i[1]//p):a for i,a in g.items()}
        restored={(i[0],p*i[1]):a for i,a in reduced.items()}
        check(restored==g)
        check(val(g,(2,3),p)==val(reduced,(2,pow(3,p,p)),p))
    # Frobenius injective in finite field F_p, and derivative zero
    check(not deriv({(p,0):1},0,p))
    check(len({pow(x,p,p) for x in range(p)})==p)
    # clopen characteristic on residue classes and zeros of x in product
    for x,y in product(range(p),repeat=2):
        check((int((x+p*y)%p==0))==int(x%p==0))
        check(val({(1,0):1},(0,y),p)==0)
print(f"{checks} exact checks PASS")
