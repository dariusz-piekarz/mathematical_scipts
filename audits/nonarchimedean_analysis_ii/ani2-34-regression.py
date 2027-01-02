"""Exact finite checks for envelope inequalities, partitions and limit counterexamples."""
from fractions import Fraction as Q
import itertools,random
N=10
Z=(Q(0),)*N
def mono(k,c=1):return tuple(Q(c if i==k else 0) for i in range(N))
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def neg(a):return tuple(-x for x in a)
def abs_(a):return max(a,neg(a))
def sc(a,c):return tuple(c*x for x in a)
def mul(a,b):return tuple(sum(a[j]*b[i-j] for j in range(i+1)) for i in range(N))
def sm(xs):
    s=Z
    for x in xs:s=add(s,x)
    return s
def v(x):return next((i for i,c in enumerate(x) if c),float('inf'))
count=0
def check(x):
    global count
    assert x
    count+=1
# Exact scalar envelope inequality on finite ordered Laurent polynomials
rng=random.Random(3401)
vals=[mono(k,c) for k in range(5) for c in (-3,-1,0,1,3)]
vals += [add(mono(0,Q(rng.randrange(-3,4),2)),mono(1,rng.randrange(-3,4))) for _ in range(60)]
for _ in range(6000):
    u,f,h=sorted(rng.sample(vals,3))
    p=max(Z,u,neg(h));q=max(h,neg(u))
    check(Z<=p<=abs_(f)<=q)
    check(Z<=sub(q,p)<=sub(h,u))
    check(q<=add(abs_(u),abs_(h)))
# Products of bounded clipped positive envelopes.
for u,vv,p,q in itertools.product(range(5),repeat=4):
    if u>vv or p>q:continue
    for f in range(u,vv+1):
        for g in range(p,q+1):
            check(u*p<=f*g<=vv*q)
            check(0<=vv*q-u*p<=4*(vv-u)+4*(q-p))
# All partition pieces: exact sums and bound for nonnegative simple values.
for _ in range(1000):
    ws=[mono(rng.randrange(0,5),rng.randrange(0,5)) for _ in range(8)]
    xs=[Q(rng.randrange(-8,9),3) for _ in ws]
    f=sm(sc(w,c) for w,c in zip(ws,xs))
    af=sm(sc(w,abs(c)) for w,c in zip(ws,xs))
    check(abs_(f)<=af)
    k=rng.randrange(1,len(ws))
    check(add(sm(sc(w,c) for w,c in zip(ws[:k],xs[:k])),sm(sc(w,c) for w,c in zip(ws[k:],xs[k:])))==f)
    pos=sm(sc(w,max(c,0)) for w,c in zip(ws,xs)); negv=sm(sc(w,max(-c,0)) for w,c in zip(ws,xs))
    check(sub(pos,negv)==f)
    check(add(pos,negv)==af)
    thresh=Q(2,3)
    check(sc(sm(w for w,x in zip(ws,xs) if abs(x)>=thresh),thresh)<=af)
# Uniform error bound, geometric budgets in the valuation topology.
for n in range(1,N-1):
    eps=mono(n)
    M=mono(0,5)
    delta=sc(eps,Q(1,24))
    check(sc(mul(delta,M),2)<sc(eps,Q(1,2)))
    check(sm(mono(k) for k in range(1,n+1))<mono(0))
    check(v(mono(n))==n)
# FTC difference quotient fixture P(x)=x^3, exact at a=1/3 and h=t^k.
for k in range(1,N//2):
    a=mono(0,Q(1,3));h=mono(k)
    quotient=add(sc(mul(a,a),3),add(sc(mul(a,h),3),mul(h,h)))
    check(sub(mul(mul(add(a,h),add(a,h)),add(a,h)),mul(mul(a,a),a))==mul(h,quotient))
    check(v(sub(quotient,sc(mul(a,a),3)))==k)
for m,n in itertools.combinations(range(1,40),2):
    # Constant term of integral differences for C_n and complement.
    check(Q(1,m)!=Q(1,n));check(1-Q(1,m)!=1-Q(1,n))
# Exceptional sets: integral error <= uniform scale on complement plus
# integral of the dominating function on the exceptional part.
for _ in range(500):
    ws=[mono(rng.randrange(0,5),rng.randrange(0,5)) for _ in range(8)]
    eta=Q(rng.randrange(1,5),7)
    G=[Q(rng.randrange(1,10),3) for _ in ws]
    E={i for i in range(len(ws)) if rng.randrange(2)}
    errs=[G[i] if i in E else min(G[i],eta) for i in range(len(ws))]
    check(sm(sc(w,e) for w,e in zip(ws,errs))<=add(sc(sm(ws),eta),sm(sc(ws[i],G[i]) for i in E)))
print(f"{count} exact assertions PASS")
