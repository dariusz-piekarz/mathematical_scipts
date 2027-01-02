"""Finite exact regressions: evaluation separation, normalization modules,
nilpotents, and the Laurent quotient. Not substitutes for the proofs."""
from fractions import Fraction as Q
import random
checks=0
def ck(v):
    global checks
    assert v
    checks+=1
def vp(x,p):
    def v(n):
        k=0
        while n%p==0:n//=p;k+=1
        return k
    if not x:return float('inf')
    return v(abs(x.numerator))-v(x.denominator)
random.seed(1405)
for p in (2,3,5,7):
    for _ in range(500):
        d=random.randrange(5)
        c=[Q(0)]*d+[Q(random.choice([1,-1,2,-2,3]))*Q(p)**random.randint(-4,4)]
        c += [Q(random.randint(-5,5))*Q(p)**random.randint(-4,4) for _ in range(6)]
        a=Q(p)**(1+max(0,vp(c[d],p)-min(vp(x,p) for x in c if x)))
        leading=c[d]*a**d
        h=sum((x*a**i for i,x in enumerate(c)),Q(0))
        ck(h!=0)
        ck(vp(h,p)==vp(leading,p))
        ck(all(not x or vp(x*a**i,p)>vp(leading,p) for i,x in enumerate(c) if i>d))
# Finite free module of rank d over base F_p[Y] for a monic polynomial in X.
def trim(f,p): return {k:v%p for k,v in f.items() if v%p}
def add(f,g,p):return trim({k:f.get(k,0)+g.get(k,0) for k in f.keys()|g.keys()},p)
def mul(f,g,p):
    h={}
    for (i,j),c in f.items():
        for (u,v),e in g.items():h[i+u,j+v]=h.get((i+u,j+v),0)+c*e
    return trim(h,p)
def reduce(f,P,d,p):
    q={}
    f=trim(f,p)
    while f and max(j for i,j in f)>=d:
        k=max(j for i,j in f)
        b={(i,j-d):v for (i,j),v in f.items() if j==k}
        q=add(q,b,p)
        f=add(f,{k:-v for k,v in mul(b,P,p).items()},p)
    return q,f
for p in (2,3,5,7):
    for d in (1,2,3):
        for _ in range(60):
            P={(0,d):1,**{(i,j):random.randrange(p) for i in range(3) for j in range(d)}}
            f={(i,j):random.randrange(p) for i in range(3) for j in range(6)}
            q,h=reduce(f,P,d,p)
            ck(add(mul(q,P,p),h,p)==trim(f,p))
            ck(all(j<d for i,j in h))
            # shift by ideal element, residue invariant
            g=add(f,mul({(1,2):1,(0,1):2},P,p),p)
            ck(reduce(g,P,d,p)[1]==h)
# Nilpotents and powers of maximal ideal in F_p[T]/T^N.
for p in (2,3,5,7):
    for N in range(2,7):
        for _ in range(150):
            f=[random.randrange(p) for _ in range(N)]
            k=random.randrange(1,N+1)
            rem=f[:k]
            ck((not any(rem))==all(x==0 for x in f[:k]))
            if not f[0]:
                a={(0,j):x for j,x in enumerate(f)}
                u={(0,0):1}
                for _ in range(N):
                    u={k:v for k,v in mul(u,a,p).items() if k[1]<N}
                ck(not u)
# Laurent quotient monomial reduction: T^i S^j = U^(i-j).
for p in (2,3,5):
    for _ in range(1000):
        a={(i,j):random.randrange(p) for i in range(4) for j in range(4)}
        g={(i,j):random.randrange(p) for i in range(3) for j in range(3)}
        def phi(f):
            h={}
            for (i,j),v in f.items():h[0,i-j]=h.get((0,i-j),0)+v
            return trim(h,p)
        def section(h):
            return {(max(k,0),max(-k,0)):v for (_,k),v in h.items()}
        h=phi(a)
        ck(phi(section(h))==h)
        ck(phi(mul(a,g,p))==mul(phi(a),phi(g),p))
        ck(not phi(mul(g,{(1,1):1,(0,0):-1},p)))
        def difference_to_ideal(a):
            b={}
            for (i,j),v in a.items():
                m=min(i,j)
                for k in range(m):
                    idx=(i-m+k,j-m+k)
                    b[idx]=b.get(idx,0)+v
            return trim(b,p)
        remainder=add(a,{k:-v for k,v in section(h).items()},p)
        ck(mul(difference_to_ideal(a),{(1,1):1,(0,0):-1},p)==remainder)
# Quotient norm on K[T]/(T^2-p) and valuation of powers.
from fractions import Fraction as Q
for p in (2,3,5,7,11):
    for k in range(1,151):
        a,b=(p**(k//2),0) if k%2==0 else (0,p**(k//2))
        ck((a!=0)==(k%2==0))
        ck((b!=0)==(k%2==1))
        qnorm=Q(1,p)**(k//2)
        ck(qnorm*qnorm>=Q(1,p)**k)
        ck(qnorm*qnorm<=p*Q(1,p)**k)
print(f"{checks} exact assertions PASS")
