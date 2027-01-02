"""Finite models for relative reduction, diagonal tensors, idempotents and
the two disjoint disks. These are regressions, not the general proofs."""
from fractions import Fraction as Q
import random

checks=0
def ck(v):
    global checks
    assert v
    checks+=1
random.seed(1411)
# Idempotent ideals and diagonal tensor in a product of local rings.
for p in (2,3,5,7):
    m=p**3
    for _ in range(1200):
        # choose an ideal of (Z/p^3)^3 by componentwise powers
        powers=[random.randrange(4) for _ in range(3)]
        square=[min(3,2*k) for k in powers]
        ck((powers==square)==all(k in (0,3) for k in powers))
        if powers==square:
            e=[int(k==0) for k in powers]
            ck(all(x*x%m==x for x in e))
            a=[p**k*random.randrange(m)%m for k in powers]
            ck(all(x*y%m==y for x,y in zip(e,a)))
        # A tensor of two product-field coordinate idempotents reduces diagonally
        a=[random.randrange(p) for _ in range(4)]
        b=[random.randrange(p) for _ in range(4)]
        e=[[x*y%p for y in b] for x in a]
        diag=[e[i][i] for i in range(4)]
        ck(diag==[x*y%p for x,y in zip(a,b)])
        unit=[1]*4
        ck([x*y%p for x,y in zip(a,unit)]==a)

# Truncated coefficient ring polynomial model for the Hensel contraction a=a²-cU.
def add(a,b,m):return [(x+y)%m for x,y in zip(a,b)]
def neg(a,m):return [-x%m for x in a]
def mul(a,b,m):
    r=[0]*len(a)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            if i+j<len(a):r[i+j]=(r[i+j]+x*y)%m
    return r
for p in (2,3,5,7):
    for _ in range(120):
        k=5;m=p**k;N=10
        c=p*random.randrange(1,p)
        d=[0,c]+[0]*(N-2)
        a=[0]*N
        for j in range(k+1):
            b=add(mul(a,a,m),neg(d,m),m)
            ck(all((x-y)%p**min(j+1,k)==0 for x,y in zip(a,b)))
            a=b
        ck(add(mul(a,a,m),neg(a,m),m)==d)
        one=[1]+[0]*(N-1)
        ck(mul(a,add(one,neg(a,m),m),m)==neg(d,m))
        diff=add(one,neg(add(a,a,m),m),m)
        # Inverse of 1-2a by a finite geometric sum modulo p^k.
        z=add(a,a,m);u=one;v=one
        for i in range(1,k):
            u=mul(u,z,m);v=add(v,u,m)
        ck(mul(diff,v,m)==one)
# Relative reduction on finite p-adic coefficient sets: max norm equals max over factors.
for p in (2,3,5):
    m=p**5
    def norm(x):
        x%=m
        if not x:return Q(0)
        k=0
        while x%p==0:x//=p;k+=1
        return Q(1,p**k)
    for _ in range(2000):
        a=[[random.randrange(m) for _ in range(3)] for _ in range(6)]
        ck(max(max(norm(x) for x in v) for v in a)
           ==max(max(norm(a[i][j]) for i in range(len(a))) for j in range(3)))
        # On product of local p-adic reductions, perturbations by p shrink to zero.
        b=[[x+p*random.randrange(m) for x in v] for v in a]
        ck(all(x%p==y%p for v,w in zip(a,b) for x,y in zip(v,w)))
# Direct contracted division: relations S_i^N = p*u_i modulo p^k.
from itertools import product
for p in (2,3,5,7):
    N,k=3,5
    modulus=p**k
    for _ in range(300):
        u=[p*random.randrange(1,p) for j in range(2)]
        F={a:random.randrange(modulus) for a in product(range(8),repeat=2)}
        def accumulate(d,a,c):d[a]=(d.get(a,0)+c)%modulus
        direct={}
        for a,c in F.items():
            accumulate(direct,tuple(i%N for i in a),c*u[0]**(a[0]//N)*u[1]**(a[1]//N))
        result={}
        for step in range(k):
            H={}
            for a,c in F.items():
                if all(i<N for i in a):
                    accumulate(result,a,c)
                else:
                    j=next(j for j in range(2) if a[j]>=N)
                    b=list(a);b[j]-=N
                    accumulate(H,tuple(b),c*u[j])
            ck(all(c%(p**(step+1))==0 for c in H.values()))
            F=H
        ck(all(c==0 for c in F.values()))
        ck(all(result.get(a,0)==direct.get(a,0) for a in direct.keys()|result.keys()))
print(f"{checks} exact assertions PASS")
