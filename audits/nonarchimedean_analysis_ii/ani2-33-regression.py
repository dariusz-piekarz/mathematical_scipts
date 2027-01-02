"""Finite exact Laurent-polynomial tests for analytic interval integration and partitions."""
from fractions import Fraction as Q
import random,itertools
N=10
Z=(Q(0),)*N
def mono(k,c=1):return tuple(Q(c if i==k else 0) for i in range(N))
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def sc(a,c):return tuple(c*x for x in a)
def mul(a,b):return tuple(sum(a[j]*b[i-j] for j in range(i+1)) for i in range(N))
def power(a,k):
    r=mono(0)
    for _ in range(k):r=mul(r,a)
    return r
def sm(xs):
    s=Z
    for x in xs:s=add(s,x)
    return s
def prim(x,p):return sm(sc(power(x,i+1),Q(c,i+1)) for i,c in enumerate(p))
def integ(a,b,p):return sub(prim(b,p),prim(a,p))
def v(x):return next((i for i,c in enumerate(x) if c),float('inf'))
rng=random.Random(3302)
count=0
def check(x):
    global count
    assert x
    count+=1
# Exact truncated coefficient equality; all full Laurent identities also
# valid modulo t^N. Bounds use polynomials of degree 1 or 2 with inputs
# of order zero and sufficiently sparse tails.
for _ in range(500):
    ends=sorted(set(add(mono(0,Q(rng.randrange(0,20),10)),mono(1,Q(rng.randrange(-3,4),7))) for j in range(8)))
    if len(ends)<2:continue
    intervals=list(zip(ends,ends[1:]))
    p=[Q(rng.randrange(-5,6),4) for j in range(4)]
    q=[Q(rng.randrange(-5,6),3) for j in range(4)]
    a,b=ends[0],ends[-1]
    check(sm(integ(x,y,p) for x,y in intervals)==integ(a,b,p))
    check(integ(a,b,[x+y for x,y in zip(p,q)])==add(integ(a,b,p),integ(a,b,q)))
    vals=[integ(x,y,p) for x,y in intervals]
    weights=[sub(y,x) for x,y in intervals]
    universe=set(range(len(intervals)))
    def d(s):return sm(weights[i] for i in s)
    def J(s):return sm(vals[i] for i in s)
    def rs():return {i for i in universe if rng.getrandbits(1)}
    A,B,X=rs(),rs(),rs()
    check(add(J(A|B),J(A&B))==add(J(A),J(B)))
    check(J(X)==add(J(X&A),J(X-A)))
    K=Q(100)
    for i,(x,y) in enumerate(intervals):
        check(sc(weights[i],-K)<=vals[i]<=sc(weights[i],K))
    E=X|A;H=X|B
    diff=sub(J(E),J(H)); length=sub(add(d(E),d(H)),sc(d(E&H),2))
    check(sc(length,-K)<=diff<=sc(length,K))
    # Piecewise constant lower and upper sums, refinement by two masks.
    lower=[Q(rng.randrange(-5,4),3) for _ in intervals]
    upper=[l+Q(rng.randrange(1,6),3) for l in lower]
    L=sm(sc(w,c) for w,c in zip(weights,lower))
    U=sm(sc(w,c) for w,c in zip(weights,upper))
    check(L<=U)
    parts=[A&B,A-B,B-A,universe-(A|B)]
    check(sm(sm(sc(weights[i],lower[i]) for i in part) for part in parts)==L)
    check(sm(sm(sc(weights[i],upper[i]) for i in part) for part in parts)==U)
    check(sub(U,L)==sm(sc(w,h-l) for w,h,l in zip(weights,upper,lower)))
for n in range(1,N-1):
    a=mono(n)
    check(integ(Z,a,[0,0,1])==sc(power(a,3),Q(1,3)))
    terms=[sub(mono(k),mono(k+1)) for k in range(n)]
    check(sm(terms)==sub(mono(0),mono(n)))
    check(all(v(x)==k for k,x in enumerate(terms)))
# Generalized powers t^(n/2): work with s=t^(1/2), so t=s^2.
for n in range(1,N-2):
    terms=[sub(mono(k),mono(k+2)) for k in range(n)]
    check(sm(terms)==sub(add(mono(0),mono(1)),add(mono(n),mono(n+1))))
    check(v(terms[-1])==n-1)
    # g=t^-n has each shell integral 1-t exactly.
    check(v(sub(mono(0),mono(2)))==0)
# Normalization of finite exact generalized powers: a_n has
# exponent -n*alpha and the normalized b_n = t^(n*alpha)*a_n
# has exponent zero (exp(x/t^alpha)).
from math import factorial
for alpha in (Q(1,3),Q(1),Q(3,2),Q(-1,2)):
    raw={n: {-n*alpha:Q(1,factorial(n))} for n in range(25)}
    for n,terms in raw.items():
        check({e+n*alpha:c for e,c in terms.items()}=={Q(0):Q(1,factorial(n))})
        for beta in (alpha,alpha+Q(1,3),alpha+2):
            scaled={e+n*beta:c for e,c in terms.items()}
            check(min(scaled)>=0)
            check(scaled=={n*(beta-alpha):Q(1,factorial(n))})
# Monoid support for powers of a unit with positive-valuation tail.
for alpha,beta in itertools.product((1,2,3),repeat=2):
    u=add(mono(0,2),add(mono(alpha,Q(1,3)),mono(beta,Q(1,5))))
    S={0}
    for n in range(15):
        w=power(u,n)
        check(all(not x or i in S for i,x in enumerate(w)))
        S={i+j for i in S for j in (0,alpha,beta) if i+j<N}
# Exact finite partition: global extremum from local endpoint/critical values
# and sign-change crossing between partition nodes.
for n in range(2,20):
    nodes=[Q(j,n) for j in range(n+1)]
    for a,b in itertools.product((Q(-1,2),Q(1,3),Q(2,3)),repeat=2):
        f=lambda x:a*x+b
        vals=[f(x) for x in nodes]
        for j in range(n):
            check(min(vals)<=f((nodes[j]+nodes[j+1])/2)<=max(vals))
        if min(vals)<0<max(vals):
            check(any(x==0 for x in vals) or any(vals[j]*vals[j+1]<0 for j in range(n)))
# Closed interval covers may contain redundant degenerate intervals
# strictly inside a positive-length component. Keep nondegenerate
# components first, and assign only their shared endpoints.
for n in range(2,12):
    closed=[(Q(j),Q(j+1)) for j in range(n)]
    points=[Q(j,2) for j in range(2*n+1)]+[Q(n+1),Q(n+1)]
    singles=[x for x in set(points) if not any(a<=x<=b for a,b in closed)]
    check(singles==[Q(n+1)])
    owners=lambda x: [i for i,(a,b) in enumerate(closed)
          if a<=x<b or (i==n-1 and x==b)]
    for x in points:
        check(len(owners(x))+int(x in singles)==1)
    check(sum(b-a for a,b in closed)==n)
print(f"{count} exact assertions PASS")
