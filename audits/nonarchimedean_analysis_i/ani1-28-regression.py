"""Finite exact regressions; no finite check is used as a proof of convergence."""
from fractions import Fraction as Q
from math import comb,isqrt
from itertools import product
import random
rng=random.Random(28)
checks=0
def check(ok):
    global checks
    assert ok
    checks+=1
def add(a,b):
    c=a.copy()
    for q,z in b.items():
        c[q]=c.get(q,0)+z
    return {q:z for q,z in c.items() if z}
def scale(a,c):
    return {q:z*c for q,z in a.items() if z*c}
def mul(a,b,cut=None):
    c={}
    for q,z in a.items():
        for r,w in b.items():
            if cut is None or q+r<=cut:
                c[q+r]=c.get(q+r,0)+z*w
    return {q:z for q,z in c.items() if z}
one={Q(0):Q(1)}
def trunc(a,s):
    return {q:z for q,z in a.items() if q<=s}
def power(a,n,cut=None):
    b=one.copy()
    for _ in range(n):
        b=mul(b,a,cut)
    return b
def v(a):
    return min(a,default=float("inf"))
def p(a,s):
    return max((abs(z) for q,z in a.items() if q<=s),default=Q(0))
def sample_pos():
    d={}
    for j in range(5):
        q=Q(rng.randrange(1,15),rng.randrange(1,6))
        z=Q(rng.randrange(-4,5),rng.randrange(1,5))
        if z:d[q]=z
    return d or {Q(1):1}
# Positive additive monoid under finite cutoff; exact positive power and inverse
# via binomial expansion, with all exponents <=cut preserved.
for _ in range(100):
    h=sample_pos()
    delta=v(h)
    cut=Q(rng.randrange(1,8))
    J=int(cut//delta)
    hp=[one]
    for j in range(J):
        hp.append(mul(hp[-1],h,cut))
    for j,B in enumerate(hp):
        check(all(q>=j*delta and q<=cut for q in B))
    z=add(one,h)
    for n in range(0,9):
        positive={}
        negative={}
        for j in range(J+1):
            if j<=n:
                positive=add(positive,scale(hp[j],comb(n,j)))
            if n>0:
                negative=add(negative,scale(hp[j],(-1)**j*comb(n+j-1,j)))
            elif j==0:
                negative=one.copy()
        check(positive==power(z,n,cut))
        check(mul(positive,negative,cut)==one)
        check(all(q>=0 for q in negative))
        for j in range(J+1):
            k1=comb(n,j) if n>=j else 0
            k2=comb(n+j-1,j) if n else int(j==0)
            bound=(1+j)**j*(1+n)**j
            check(k1<=bound and k2<=bound)
# General finite truncated constant-center expansion, including negative
# exponents of b_n. For truncation during multiplication, all h exponent
# increments are nonnegative, so cutoff for h powers is s-min S.
for _ in range(100):
    b=[]
    for n in range(8):
        d={}
        for j in range(4):
            q=Q(rng.randrange(-6,13),rng.randrange(1,5))
            z=Q(rng.randrange(-5,6),rng.randrange(1,5))
            if z:d[q]=z
        b.append(d)
    m=min(v(B) for B in b)
    if m==float("inf"):continue
    h=sample_pos()
    c=Q(rng.randrange(-3,4),rng.randrange(1,5))
    z=add(scale(one,c),h)
    s=Q(rng.randrange(0,6))
    cap=s-m
    lhs={}
    for n,B in enumerate(b):
        Z=power(z,n,cap)
        lhs=add(lhs,mul(B,Z,s))
    rhs={}
    for j in range(len(b)):
        bj={}
        for n in range(j,len(b)):
            bj=add(bj,scale(b[n],comb(n,j)*c**(n-j)))
        rhs=add(rhs,mul(bj,power(h,j,cap),s))
    check(lhs==rhs)
    # Exact extraction of scalar derivative sums assuming lower rows given.
    alpha=[Q(rng.randrange(-4,5),rng.randrange(1,6)) for n in range(8)]
    sums=[sum(comb(n,j)*alpha[n]*c**(n-j) for n in range(j,len(alpha))) for j in range(len(alpha))]
    delt=v(h)
    cap=(len(alpha)-1)*delt
    powers=[power(h,j,cap) for j in range(len(alpha))]
    result={}
    for n,x in enumerate(alpha):
        result=add(result,scale(power(z,n,cap),x))
    for j,D in enumerate(sums):
        q=j*delt
        remainder=result.get(q,0)-sum(sums[i]*powers[i].get(q,0) for i in range(j))
        check(powers[j].get(q,0)==h[delt]**j)
        check(remainder==D*h[delt]**j)
# Counterexamples: telescoping weak sum beyond strong radius, and boundary
# ordinary summability does not imply summability at 1+t.
total=one.copy()
for n in range(1,201):
    an={Q(-n):Q(1,2**n),Q(-(n-1)):-Q(1,2**(n-1))}
    check(v(an)==-n)
    bn=mul(an,{Q(n):1})
    check(set(bn)=={Q(0),Q(1)})
    total=add(total,an)
    check(total=={Q(-n):Q(1,2**n)})
    check(p(total,0)==Q(1,2**n))
    check(Q(n,(n+1)**2)>=Q(1,4*n))
    check(isqrt(n)**2<=n<(isqrt(n)+1)**2)
# Nonattained supremum at weak radius 1: every finite cutoff
# has a strictly smaller coefficient growth bound.
for J in range(1,21):
    theta=Q(J,J+1)
    check(theta<1)
    for n in range(1,21):
        coeffs={Q(j):Q(j,j+1)**n for j in range(1,n+1)}
        check(p(coeffs,J)<=theta**n)
        check(v(coeffs)==1)
print(f"{checks} exact checks PASS")
