"""Finite exact regressions for ANI1-37; no finite test proves spherical completeness."""
from fractions import Fraction
from random import Random
from itertools import product

rng = Random(371226)
N = 9
count = 0

def check(cond):
    global count
    assert cond
    count += 1

def add_exp(a,b): return (a[0]+b[0], a[1]+b[1])
def neg_exp(a): return (-a[0],-a[1])
def sc(n,a): return (n*a[0],n*a[1])
def clean(a,p): return {e:c%p if p else c for e,c in a.items() if (c%p if p else c)}
def add(a,b,p):
    c=dict(a)
    for e,x in b.items(): c[e]=c.get(e,0)+x
    return clean(c,p)
def neg(a,p): return clean({e:-c for e,c in a.items()},p)
def sub(a,b,p): return add(a,neg(b,p),p)
def mul(a,b,p):
    c={}
    for e,x in a.items():
        for f,y in b.items():
            k=add_exp(e,f); c[k]=c.get(k,0)+x*y
    return clean(c,p)
one={(0,0):1}
def powh(a,n,p):
    r=one
    for _ in range(n): r=mul(r,a,p)
    return r
def vh(a): return min(a) if a else None
def ge(a,b): return a is None or a>=b
def gt(a,b): return a is None or a>b
def smul(A,B,p):
    out=[{} for _ in range(N+1)]
    for i,a in enumerate(A):
        for j,b in enumerate(B):
            if i+j<=N: out[i+j]=add(out[i+j],mul(a,b,p),p)
    return out
def sadd(A,B,p): return [add(a,b,p) for a,b in zip(A,B)]
def compose(A,B,p):
    assert not B[0]
    out=[{} for _ in range(N+1)]
    power=[one]+[{} for _ in range(N)]
    for a in A:
        out=sadd(out,[mul(a,b,p) for b in power],p)
        power=smul(power,B,p)
    return out
X=[{},one]+[{} for _ in range(N-1)]

for p in (0,2,3,5):
    for alpha in ((0,1),(1,0),(1,-2)):
        for _ in range(18):
            P=[{},one]+[{} for _ in range(N-1)]
            for j in range(2,5):
                lower=sc(j-1,alpha)
                P[j]=clean({lower:rng.randrange(-3,4),add_exp(lower,(0,1)):rng.randrange(-2,3)},p)
            Q=[{},one]+[{} for _ in range(N-1)]
            for n in range(2,N+1):
                Q[n]=neg(compose(P,Q,p)[n],p)
                check(ge(vh(Q[n]),sc(n-1,alpha)))
            check(compose(P,Q,p)==X)
            check(compose(Q,P,p)==X)
            for n in range(2,N+1):
                check(all(e>(0,0) for e in Q[n]))

# Quadratic inverse over characteristic zero: Catalan recursion and exact valuations.
c={(0,1):1}
P=[{},one,c]+[{} for _ in range(N-2)]
Q=[{},one]+[{} for _ in range(N-1)]
cat=[1]
for n in range(2,N+1):
    cat.append(sum(cat[i]*cat[n-2-i] for i in range(n-1)))
    Q[n]=neg(compose(P,Q,0)[n],0)
    check(Q[n]=={(0,n-1):(-1)**(n-1)*cat[n-1]})
    check(vh(Q[n])<(1,0))
check(compose(P,Q,0)==X)

# Finite verification of affine iteration exact error via clearing denominator.
for p in (0,2,3,5):
    for ae in ((0,1),(1,0),(2,-5)):
        a={ae:1}; b=one
        xn={}
        for n in range(25):
            residual=sub(b,mul(sub(one,a,p),xn,p),p)
            check(residual==powh(a,n,p))
            check(vh(residual)==sc(n,ae))
            xn=add(b,mul(a,xn,p),p)

# Exact posterior residual for a strict contraction, with a known
# fixed point and arbitrary finite Hahn inputs.
for p in (0,2,3,5):
    for ae in ((0,1),(1,0),(2,-5)):
        a={ae:1}
        for z,x in product(({},one,{(0,1):1},{(1,0):2}),repeat=2):
            z=clean(z,p);x=clean(x,p)
            Tx=add(z,mul(a,sub(x,z,p),p),p)
            check(vh(sub(x,Tx,p))==vh(sub(x,z,p)))
# Multivariate estimate: exact Hahn polynomials over F_p (or rational).
def randh(base,p):
    return clean({base:rng.randrange(1,7),add_exp(base,(0,2)):rng.randrange(-3,4)},p)
def mono(z,nu,p):
    r=one
    for x,n in zip(z,nu): r=mul(r,powh(x,n,p),p)
    return r
def evalpoly(coeff,z,p):
    r={}
    for nu,a in coeff.items(): r=add(r,mul(a,mono(z,nu,p),p),p)
    return r
def vvec(z):
    vals=[vh(x) for x in z if x]
    return min(vals) if vals else None

for p in (0,2,3,5):
    for beta,delta in (((0,-2),(0,1)),((0,0),(1,-1)),((1,-3),(1,-3))):
        for _ in range(80):
            b=(0,rng.randrange(-3,4))
            coeff={}
            for nu in product(range(4),repeat=2):
                degree=sum(nu)
                if 2<=degree<=4:
                    coeff[nu]=randh(add_exp(b,sc(-degree,beta)),p)
            z=[randh(add_exp(delta,(0,rng.randrange(4))),p) for i in range(2)]
            w=[randh(add_exp(delta,(0,rng.randrange(4))),p) for i in range(2)]
            q=vvec([sub(x,y,p) for x,y in zip(z,w)])
            if q is None: continue
            bound=add_exp(add_exp(b,sc(-2,beta)),add_exp(delta,q))
            check(ge(vh(sub(evalpoly(coeff,z,p),evalpoly(coeff,w,p),p)),bound))
            # Normalize at delta so R gain >= alpha; scalar P=linear plus R.
            A=one
            alpha=(0,1)
            delta2=max(delta,add_exp(add_exp(sc(2,beta),neg_exp(b)),alpha))
            z=randh(delta2,p)
            w=randh(add_exp(delta2,(0,1)),p)
            q=vh(sub(z,w,p))
            if q is None: continue
            G={(n,):a for (n,m),a in coeff.items() if m==0}
            Rdiff=sub(evalpoly(G,[z],p),evalpoly(G,[w],p),p)
            check(ge(vh(Rdiff),add_exp(q,alpha)))
            check(vh(add(sub(z,w,p),Rdiff,p))==q)

print(f"{count} exact checks PASS")
