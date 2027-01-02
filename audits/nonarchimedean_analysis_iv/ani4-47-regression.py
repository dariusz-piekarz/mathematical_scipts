"""Finite exact regressions for min-plus, Laurent weights and multiplicities."""
from random import Random
from itertools import product

rng=Random(4701)
checks=0


def check(c):
    global checks
    assert c
    checks+=1


def v(a,p):
    if not a:
        return float("inf")
    a=abs(a)
    k=0
    while a%p==0:
        k+=1
        a//=p
    return k


def tr(f,w,p):
    return min(v(a,p)+sum(i*j for i,j in zip(m,w)) for m,a in f.items() if a)


def minimizers(f,w,p):
    r=tr(f,w,p)
    return {m for m,a in f.items() if a and v(a,p)+sum(i*j for i,j in zip(m,w))==r}


def mul(f,g):
    h={}
    for m,a in f.items():
        for n,b in g.items():
            k=tuple(i+j for i,j in zip(m,n))
            h[k]=h.get(k,0)+a*b
    return {m:a for m,a in h.items() if a}


def add(f,g):
    h=f.copy()
    for m,a in g.items():
        h[m]=h.get(m,0)+a
    return {m:a for m,a in h.items() if a}


for p,n in product([2,3,5,7,11],range(1,5)):
    for _ in range(600):
        f={tuple(rng.randrange(-3,4) for _ in range(n)):
           rng.choice([-1,1])*rng.randrange(1,20)*p**rng.randrange(4)
           for _ in range(6)}
        g={tuple(rng.randrange(-3,4) for _ in range(n)):
           rng.choice([-1,1])*rng.randrange(1,20)*p**rng.randrange(4)
           for _ in range(6)}
        w=tuple(rng.randrange(-5,6) for _ in range(n))
        h=mul(f,g)
        check(tr(h,w,p)==tr(f,w,p)+tr(g,w,p))
        A,B,C=minimizers(f,w,p),minimizers(g,w,p),minimizers(h,w,p)
        check(max(C)==tuple(i+j for i,j in zip(max(A),max(B))))
        check(min(C)==tuple(i+j for i,j in zip(min(A),min(B))))
        check((len(A)>1 or len(B)>1)==(len(C)>1))
        z=add(f,g)
        if z:
            check(tr(z,w,p)>=min(tr(f,w,p),tr(g,w,p)))
            if tr(f,w,p)!=tr(g,w,p):
                check(tr(z,w,p)==min(tr(f,w,p),tr(g,w,p)))
        # Every initial form has a nonzero term; weights of t-scaled terms
        # at a weight in the value group are nonnegative after normalization.
        for m,a in f.items():
            d=v(a,p)+sum(i*j for i,j in zip(m,w))-tr(f,w,p)
            check(d>=0)
            check((d==0)==(m in A))

# Tropical line rays and balancing.
f={(0,0):1,(1,0):1,(0,1):1}
for a,b in product(range(-20,21),repeat=2):
    actual=len(minimizers(f,(a,b),2))>1
    expected=(a==0 and b>=0) or (b==0 and a>=0) or (a==b and a<=0)
    check(actual==expected)
check(tuple(sum(x) for x in zip((0,1),(1,0),(-1,-1)))==(0,0))

# A strict prevariety example for any nontrivial value group.
f1={(1,0,0):1,(0,1,0):1,(0,0,0):1}
f2={(1,0,0):1,(0,1,0):1,(0,0,1):1}
z={(0,0,1):1,(0,0,0):-1}
for s,p in product(range(1,101),[2,3,5,7]):
    w=(0,0,s)
    check(len(minimizers(f1,w,p))>1)
    check(len(minimizers(f2,w,p))>1)
    check(len(minimizers(z,w,p))==1)

# In characteristic p the support of (Y-X)^p collapses to two terms.
from math import comb
for p in [2,3,5,7,11,13,17,19,23,29,31]:
    coefficients=[((-1)**i*comb(p,i))%p for i in range(p+1)]
    check(sum(c!=0 for c in coefficients)==2)
    for a,b in product(range(p),repeat=2):
        check((a-b)**p%p==(a**p-b**p)%p)
# Pivot-normalized bases over a valuation ring: the maximum norm
# of a linear combination is exactly the maximum coefficient norm.
for p in (2,3,5,7,11,13):
    for _ in range(1200):
        d=rng.randrange(1,7); n=d+rng.randrange(1,6)
        M=[[int(i==j) if j<d else rng.randrange(-p*p,p*p)
            for j in range(n)] for i in range(d)]
        c=[rng.randrange(-p*p,p*p)*p**rng.randrange(4) for _ in range(d)]
        if not any(c):continue
        z=[sum(c[i]*M[i][j] for i in range(d)) for j in range(n)]
        check(min(v(x,p) for x in z)==min(v(x,p) for x in c))
        check(z[:d]==c)
# Weighted lattice normals of random convex polygons sum to zero.
from math import gcd
def cross(o,a,b):return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
def hull(points):
    ps=sorted(set(points)); lo=[];hi=[]
    for p in ps:
        while len(lo)>=2 and cross(lo[-2],lo[-1],p)<=0:lo.pop()
        lo.append(p)
    for p in reversed(ps):
        while len(hi)>=2 and cross(hi[-2],hi[-1],p)<=0:hi.pop()
        hi.append(p)
    return lo[:-1]+hi[:-1]
for _ in range(5000):
    H=hull([(rng.randrange(-20,21),rng.randrange(-20,21)) for _ in range(15)])
    if len(H)<3:continue
    weighted=[]
    for a,b in zip(H,H[1:]+H[:1]):
        x=b[0]-a[0];y=b[1]-a[1];m=gcd(abs(x),abs(y))
        u=(-y//m,x//m)
        check(gcd(abs(u[0]),abs(u[1]))==1)
        weighted.append((m*u[0],m*u[1]))
    check(tuple(map(sum,zip(*weighted)))==(0,0))
print(f"{checks} exact assertions PASS")
