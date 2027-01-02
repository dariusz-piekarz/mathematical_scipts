"""Finite exact regressions; not a substitute for proof."""
from fractions import Fraction as Q
from itertools import product, combinations
from math import prod

def val(x,p):
    x=Q(x)
    if not x: return float('inf')
    a,b=abs(x.numerator),x.denominator
    v=0
    while a%p==0: a//=p; v+=1
    while b%p==0: b//=p; v-=1
    return v

def norm(x,p):
    return Q(0) if not x else Q(p)**(-val(x,p))

def dd(vals,nodes):
    if len(nodes)==1: return vals[0]
    return (dd(vals[1:],nodes[1:])-dd(vals[:-1],nodes[:-1]))/(nodes[-1]-nodes[0])

def comps(n,j):
    if j==1:
        yield (n,)
    else:
        for i in range(n+1):
            for tail in comps(n-i,j-1):
                yield (i,)+tail

count=0
for p in (2,3,5,7):
    s=Q(1,p if p!=2 else 4)
    L=Q(2); q=s/norm(L,p)
    xs=[Q(1)+s.denominator*i for i in range(-9,10)]
    for x,y in product(xs,repeat=2):
        assert norm(x*x-y*y,p)==norm(L,p)*norm(x-y,p)
        assert norm(x*x-y*y-L*(x-y),p)<=q*norm(L,p)*norm(x-y,p)
        z=Q(1)+s.denominator**2
        T=lambda u:u+(z-u*u)/L
        assert norm(T(x)-T(y),p)<=q*norm(x-y,p)
        assert norm(T(x)-1,p)<=s
        count+=4
    for n in range(2,20):
        u=p**n; v=u+p**(2*n-1)
        assert val(u,p)==val(v,p)==n
        assert val(v-u,p)<3*n
        assert u+p**(2*n-1)==v
        assert val(p**(2*n+1),p)%2==1
        count+=4
# Finite congruence images: domain mod p^m modulo the correct
# period for the square-root branch at p=2.
for p,m in [(2,9),(3,5),(5,4),(7,3)]:
    M=p**m
    step=4 if p==2 else p
    period=M//2 if p==2 else M
    roots=range(1,period,step)
    vals=[r*r%M for r in roots]
    wanted=set(range(1,M,8 if p==2 else p))
    assert set(vals)==wanted and len(vals)==len(wanted)
    count+=len(vals)
# Newton inverse coefficient identity for polynomial f, using
# exact rational nodes z_i=f(x_i) and sample g(z_i)=x_i.
for n in range(2,6):
    for nodes in combinations(range(1,9),n+1):
        x=list(map(Q,nodes))
        for f in (lambda t:t+t*t,lambda t:t*t*t,lambda t:2*t+t**4):
            z=[f(t) for t in x]
            c=[dd(z[:j+1],x[:j+1]) for j in range(n+1)]
            C=sum(c[j]*prod(x[n]-x[i] for i in range(1,j)) for j in range(1,n+1))
            assert C==(z[-1]-z[0])/(x[-1]-x[0]) and C!=0
            S=Q(0)
            for j in range(1,n+1):
                for ks in comps(n,j):
                    if max(ks)==n: continue
                    m=0; term=c[j]
                    for ell,k in enumerate(ks):
                        term*=dd([t-x[ell] for t in x[m:m+k+1]],z[m:m+k+1])
                        m+=k
                    S+=term
            assert -S/C==dd(x,z)
            count+=2
print(count,'exact regression cases PASS')
