"""Exact Laurent level, determinant, and char-p wild shear fixtures."""
from fractions import Fraction as Q
import itertools,random
N=10
Z=(Q(0),)*N
def mono(k,c=1):return tuple(Q(c if i==k else 0) for i in range(N))
def sm(xs):
    a=Z
    for b in xs:a=tuple(x+y for x,y in zip(a,b))
    return a
def v(a):return next((i for i,x in enumerate(a) if x),float('inf'))
count=0
def check(x):
    global count
    assert x
    count+=1
rng=random.Random(4007)
def det(M):
    n=len(M)
    if n==0:return Q(1)
    if n==1:return M[0][0]
    return sum((-1)**j*M[0][j]*det([r[:j]+r[j+1:] for r in M[1:]]) for j in range(n))
def valuation_p(x,p):
    x=Q(x)
    if not x:return float('inf')
    a,b=abs(x.numerator),x.denominator;k=0
    while a%p==0:a//=p;k+=1
    while b%p==0:b//=p;k-=1
    return k
# Exact row pivot over Q for p-adic valuations, determinant factorization.
for p in (2,3,5,7):
    for n in (2,3,4):
        for _ in range(120):
            T=[[Q(rng.randrange(-7,8),p**rng.randrange(0,4)) for i in range(n)] for j in range(n)]
            d=det(T)
            if not d:continue
            for col in range(n):
                P=[r[:] for r in T]
                for r in P:r[0],r[col]=r[col],r[0]
                sign=1 if col==0 else -1
                k=min(range(n),key=lambda j:valuation_p(P[j][0],p))
                if k:P[0],P[k]=P[k],P[0];sign=-sign
                a=P[0][0]
                for j in range(1,n):
                    c=P[j][0]/a
                    check(valuation_p(c,p)>=0)
                    P[j]=[x-c*y for x,y in zip(P[j],P[0])]
                    check(P[j][0]==0)
                S=[r[1:] for r in P[1:]]
                check(det(P)==a*det(S)==sign*d)
                check(valuation_p(a,p)+valuation_p(det(S),p)==valuation_p(d,p))
# Exact outer t-adic coefficients for wild shear in F_p((t)); the finite
# field grid models the identities for coefficients and uniqueness, not Haar.
for p in (2,3,5,7):
    for _ in range(1000):
        x=[rng.randrange(p) for _ in range(5)]
        y={e:rng.randrange(p) for e in range(-2,6)}
        xp={i*p-1:pow(a,p,p) for i,a in enumerate(x)}
        diff={e:(y.get(e,0)-xp.get(e,0))%p for e in range(-2,6)}
        expected=(y[-2]==0 and y[-1]==pow(x[0],p,p))
        check((diff[-2]==diff[-1]==0)==expected)
        check(diff[0]==y[0])
        candidates=[a for a in range(p) if pow(a,p,p)==y[-1]]
        check(len(candidates)==1)
        if expected:check(x[0]==candidates[0])
# Composite lexicographic value and same t-adic cofinal topology.
for _ in range(1000):
    a,b,c,d=[rng.randrange(-10,11) for _ in range(4)]
    m={(a,b):Q(2)};n={(c,d):Q(3)}
    prod={(x[0]+y[0],x[1]+y[1]):u*v for x,u in m.items() for y,v in n.items()}
    check(min(prod)==(a+c,b+d) and prod[(a+c,b+d)]==6)
    w=(a+c,b+d)
    check(w==(c+a,d+b))
    check((a+1,-9999)>(a,b))
    check((a-1,9999)<(a,b))
# Generalized non-linear shear: coefficients over F_p, p^r-m>0.
for p in (2,3,5,7):
    for r in (1,2,3):
        q=p**r
        for m in {1,q-1,max(1,q//2)}:
            for _ in range(120):
                x=[rng.randrange(p) for _ in range(4)]
                xp={i*q-m:pow(a,q,p) for i,a in enumerate(x)}
                y={-m: rng.randrange(p), 0:rng.randrange(p)}
                if m>1: y[-1]=rng.randrange(p)
                neg=set(e for e in xp.keys()|y.keys() if e<0)
                diff={e:(y.get(e,0)-xp.get(e,0))%p for e in neg|{0}}
                check(all(diff[e]==0 for e in neg)==(y[-m]==x[0] and all(y.get(e,0)==0 for e in neg if e!=-m)))
                check(diff[0]==y[0])
                check(sum(pow(a,q,p)==y[-m] for a in range(p))==1)
print(f"{count} exact assertions PASS")
