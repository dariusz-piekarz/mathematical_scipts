"""Finite exact arithmetic regressions, not proofs of infinite-series statements."""
from fractions import Fraction as Q
from itertools import product
from math import comb, isqrt
from random import Random

checks = 0
def check(condition):
    global checks
    assert condition
    checks += 1

def norm(x, p):
    x = Q(x)
    if not x:
        return Q(0)
    a,b=abs(x.numerator),x.denominator
    e=0
    while a%p==0:
        a//=p
        e+=1
    while b%p==0:
        b//=p
        e-=1
    return Q(p)**(-e)

def weight(alpha, r):
    w=Q(1)
    for i, ri in zip(alpha,r):
        w*=ri**i
    return w

def gauss(f, r, p):
    return max((norm(a,p)*weight(i,r) for i,a in f.items()),default=Q(0))

def clean(f):
    return {i:a for i,a in f.items() if a}

def mul(f,g):
    h={}
    for i,a in f.items():
        for j,b in g.items():
            k=tuple(x+y for x,y in zip(i,j))
            h[k]=h.get(k,0)+a*b
    return clean(h)

def add(f,g):
    h=f.copy()
    for i,a in g.items():
        h[i]=h.get(i,0)+a
    return clean(h)

def scale(f,a):
    return clean({i:a*b for i,b in f.items()})

def val(f,x):
    return sum(a*weight(i,x) for i,a in f.items())

def deriv(f,k):
    return clean({tuple(j-(i==k) for i,j in enumerate(alpha)):a*alpha[k]
                   for alpha,a in f.items() if alpha[k]})

def subst(f,gs,e):
    h={}
    for i,a in f.items():
        term={(0,)*e:a}
        for n,g in zip(i,gs):
            for _ in range(n):
                term=mul(term,g)
        h=add(h,term)
    return h

rng=Random(1313)
for p in (2,3,5,7):
    for d in (1,2,3):
        inds=list(product(range(3),repeat=d))
        for _ in range(90):
            r=tuple(rng.choice([Q(1,p),Q(3,4),Q(1),Q(p),Q(5,3)]) for i in range(d))
            f=clean({i:Q(rng.randrange(-6,7),rng.choice([1,p,p*p])) for i in rng.sample(inds,min(6,len(inds)))})
            g=clean({i:Q(rng.randrange(-6,7),rng.choice([1,p,p*p])) for i in rng.sample(inds,min(6,len(inds)))})
            h=mul(f,g)
            check(gauss(h,r,p)==gauss(f,r,p)*gauss(g,r,p))
            if f and g:
                lead=lambda u:max(i for i,a in u.items() if norm(a,p)*weight(i,r)==gauss(u,r,p))
                check(lead(h)==tuple(a+b for a,b in zip(lead(f),lead(g))))
            for k in range(d):
                check(deriv(h,k)==add(mul(deriv(f,k),g),mul(f,deriv(g,k))))
                check(gauss(deriv(f,k),r,p)<=gauss(f,r,p)/r[k])
            c=tuple(Q(rng.randrange(-p,p+1)*p*p) for i in range(d))
            assert all(norm(v,p)<=ri for v,ri in zip(c,r))
            # translation, inverse, value equality and norm
            units=[tuple(int(i==j) for j in range(d)) for i in range(d)]
            shifts=[clean({(0,)*d:a,i:Q(1)}) for a,i in zip(c,units)]
            inv=[clean({(0,)*d:-a,i:Q(1)}) for a,i in zip(c,units)]
            translated=subst(f,shifts,d)
            check(gauss(translated,r,p)==gauss(f,r,p))
            check(subst(translated,inv,d)==f)
            x=tuple(Q(p*p*rng.randrange(-4,5)) for i in range(d))
            check(val(translated,x)==val(f,tuple(a+b for a,b in zip(c,x))))
            check(norm(val(f,x),p)<=gauss(f,r,p))
            y=tuple(Q(p*p*rng.randrange(-4,5)) for i in range(d))
            delta=max(norm(a-b,p) for a,b in zip(x,y))
            check(norm(val(f,x)-val(f,y),p)<=gauss(f,r,p)*delta/min(r))
            # substitution one variable into d variables with bounded linear series
            gs=[clean({(0,):a,(1,):Q(p*p)}) for a in c]
            composed=subst(f,gs,1)
            check(gauss(composed,(Q(1),),p)<=gauss(f,r,p))
            check(val(composed,(Q(2),))==val(f,tuple(a+2*p*p for a in c)))
    for n in range(1,51):
        check(norm(Q(p)**(isqrt(n)),p)==Q(1,p)**isqrt(n))
        check(norm(Q(p)**(-n*n),p)==Q(p)**(n*n))
        check(norm(Q(p)**(n*n),p)==Q(1,p)**(n*n))
        # diagonal divided differences = shifted coefficient
        for j in range(n+1):
            c=p
            check(comb(n,j)*c**(n-j)==subst({(n,):Q(1)},[{(0,):Q(c),(1,):Q(1)}],1).get((j,),0))
    check(all(comb(p,j)%p==0 for j in range(1,p)))
    for n in range(12):
        # geometric series finite residual
        f={(j,j):Q(1) for j in range(n+1)}
        check(mul(f,{(0,0):Q(1),(1,1):Q(-1)})=={(0,0):Q(1),(n+1,n+1):Q(-1)})
        # derivative of finite geometric sum and residual identity
        g={(j,):Q(1) for j in range(n+1)}
        check(mul(g,{(0,):Q(1),(1,):Q(-1)})=={(0,):Q(1),(n+1,):Q(-1)})
f={(1,):Q(1),(2,):Q(2)}
g={(0,):Q(1),(1,):Q(1)}
check(gauss(f,(Q(3,4),),2)==Q(3,4))
check(gauss(mul(f,g),(Q(3,4),),2)==Q(3,4))
check(norm(val(f,(Q(2),)),2)==Q(1,2))
print(f"{checks} exact checks PASS")
