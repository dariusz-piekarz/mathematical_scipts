"""Finite exact polynomial models for Weierstrass division/preparation."""
from itertools import product
from math import comb
from fractions import Fraction as Q
import random
checks=0
def ck(x):
    global checks
    assert x
    checks+=1
# Polynomials in Y,X over Z/mZ: dictionary indexed (deg_Y,deg_X)
def clean(a,m):return {i:v%m for i,v in a.items() if v%m}
def add(a,b,m):return clean({i:a.get(i,0)+b.get(i,0) for i in a.keys()|b.keys()},m)
def neg(a,m):return clean({i:-v for i,v in a.items()},m)
def mul(a,b,m):
    r={}
    for (i,j),v in a.items():
        for (k,l),w in b.items():
            t=(i+k,j+l);r[t]=r.get(t,0)+v*w
    return clean(r,m)
def monic_div(g,P,d,m):
    ck(P.get((0,d),0)==1)
    ck(all(j<d or (i,j)==(0,d) for (i,j) in P))
    q={};h=clean(g,m)
    while h and max(j for i,j in h)>=d:
        k=max(j for i,j in h)
        a={(i,j-d):v for (i,j),v in h.items() if j==k}
        q=add(q,a,m)
        h=add(h,neg(mul(a,P,m),m),m)
        ck(not h or max(j for i,j in h)<k)
    ck(add(mul(q,P,m),h,m)==clean(g,m))
    ck(all(j<d for i,j in h))
    return q,h
random.seed(147)
for p in (2,3,5,7):
    for d in (1,2,3):
        for _ in range(60):
            P={(0,d):1}
            P.update(clean({(i,j):random.randrange(p) for i in range(3) for j in range(d)},p))
            g=clean({(i,j):random.randrange(p) for i in range(3) for j in range(7)},p)
            monic_div(g,P,d,p)
# Contraction over truncated p-adic coefficient rings, H in pA.
for p in (2,3,5):
    m=p**4
    for d in (1,2,3):
        for _ in range(24):
            P={(0,d):1}
            P.update(clean({(i,j):random.randrange(m) for i in range(2) for j in range(d)},m))
            H=clean({(i,j):p*random.randrange(m//p) for i in range(2) for j in range(d+1,d+3)},m)
            f=add(P,H,m)
            g=clean({(i,j):random.randrange(m) for i in range(2) for j in range(6)},m)
            u={}
            for k in range(1,5):
                v,_=monic_div(add(g,neg(mul(H,u,m),m),m),P,d,m)
                diff=add(v,neg(u,m),m)
                ck(all(x%p**(k-1)==0 for x in diff.values()))
                u=v
            v,h=monic_div(add(g,neg(mul(H,u,m),m),m),P,d,m)
            ck(u==v)
            ck(add(mul(f,u,m),h,m)==g)
# Explicit preparation f=(1+pX)(X^2+Y) modulo p^4.
for p in (2,3,5,7,11):
    m=p**4
    P={(0,2):1,(1,0):1}
    U={(0,0):1,(0,1):p}
    Ui=clean({(0,k):(-p)**k for k in range(4)},m)
    ck(mul(U,Ui,m)=={(0,0):1})
    f=mul(P,U,m)
    ck(mul(f,Ui,m)==P)
# Triangular coordinate change; check top exponent and scalar leading coefficient.
for p in (2,3,5,7):
    for _ in range(150):
        f=clean({(i,j):random.randrange(p) for i in range(4) for j in range(4)},p)
        if not f:continue
        N=5
        weights=[j+N*i for i,j in f]
        ck(len(weights)==len(set(weights)))
        im={}
        for (i,j),v in f.items():
            for k in range(i+1):
                t=(k,j+N*(i-k));im[t]=(im.get(t,0)+v*comb(i,k))%p
        im=clean(im,p)
        w=max(weights)
        ck(max(j for i,j in im)==w)
        ck([(i,x) for (i,j),x in im.items() if j==w]==[(0,f[max(f,key=lambda ij:ij[1]+N*ij[0])])])
# Norm maximum index in the coefficient algebra: finite p-adic polynomial models.
def vp(x,p):
    if x==0:return Q(0)
    x=abs(x);v=0
    while x%p==0:x//=p;v+=1
    return Q(1,p**v)
def max_norm_index(f,p,r):
    a=[(vp(v,p)*r**j,j) for (i,j),v in f.items() if v]
    if not a:return Q(0),0
    return max(a)
def mul_z(a,b):
    h={}
    for (i,j),v in a.items():
        for (k,l),w in b.items():h[i+k,j+l]=h.get((i+k,j+l),0)+v*w
    return {i:v for i,v in h.items() if v}
for p in (2,3,5):
    for r in (Q(1,p),Q(1),Q(3,2)):
        for _ in range(160):
            a={(i,j):random.randrange(-4,5) for i in range(2) for j in range(3)}
            b={(i,j):random.randrange(-4,5) for i in range(2) for j in range(3)}
            na,da=max_norm_index(a,p,r);nb,db=max_norm_index(b,p,r)
            if na and nb:
                nc,dc=max_norm_index(mul_z(a,b),p,r)
                ck(nc==na*nb)
                ck(dc==da+db)
# Exact perturbation of division on finite p-power coefficient quotients.
for p in (2,3,5):
    m=p**4
    for d in (1,2,3):
        P={(0,d):1,(1,0):1}
        for _ in range(25):
            H=clean({(0,d+1):p*random.randrange(m//p),(1,d+2):p*random.randrange(m//p)},m)
            J=clean({(0,0):p*p*random.randrange(m//(p*p)),(1,d+1):p*p*random.randrange(m//(p*p))},m)
            a=clean({(0,j):random.randrange(m) for j in range(6)},m)
            def divide(h,z):
                q={}
                for k in range(5):q,_=monic_div(add(z,neg(mul(h,q,m),m),m),P,d,m)
                q2,r=monic_div(add(z,neg(mul(h,q,m),m),m),P,d,m)
                ck(q==q2)
                return q,r
            qf,rf=divide(H,a)
            qg,rg=divide(add(H,J,m),a)
            dq,dr=divide(add(H,J,m),neg(mul(J,qf,m),m))
            ck(add(qg,neg(qf,m),m)==dq)
            ck(add(rg,neg(rf,m),m)==dr)
            ck(all(x%(p*p)==0 for x in dq.values()))
            ck(all(x%(p*p)==0 for x in dr.values()))
print(f"ANI4-03: {checks} exact assertions PASS")
