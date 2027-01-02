"""Finite exact regressions for LC weak convergence; infinite proofs in chapter."""
from fractions import Fraction as Q
import random
from itertools import product
rng=random.Random(27)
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
def mul(a,b):
    c={}
    for q,z in a.items():
        for r,w in b.items():
            c[q+r]=c.get(q+r,0)+z*w
    return {q:z for q,z in c.items() if z}
def p(a,s):
    return max((abs(z) for q,z in a.items() if q<=s),default=Q(0))
def v(a):
    return min(a,default=float("inf"))
def d(a,b,M=12):
    c=add(a,scale(b,-1))
    return sum(Q(1,2**m)*min(1,p(c,m)) for m in range(1,M+1))
def sample():
    return {q:z for i in range(10) if (z:=Q(rng.randrange(-7,8),rng.randrange(1,6))) and (q:=Q(rng.randrange(-15,16),rng.randrange(1,6))) is not None}
for _ in range(400):
    a,b,c=sample(),sample(),sample()
    scalar=Q(rng.randrange(-12,13),rng.randrange(1,10))
    ab=mul(a,b)
    for s in (Q(-3),Q(-1,2),Q(0),Q(2,3),Q(6)):
        check(p(add(a,b),s)<=p(a,s)+p(b,s))
        check(p(scale(a,scalar),s)==abs(scalar)*p(a,s))
        check(p(a,s)<=p(a,s+1))
        if a and b:
            E=[(q,r) for q in a for r in b if q+r<=s]
            check(p(ab,s)<=len(E)*p(a,s-v(b))*p(b,s-v(a)))
            check(p(ab,s)<=sum(map(abs,a.values()))*p(b,s-v(a)))
        for m in range(1,7):
            check(min(1,p(add(a,scale(b,-1)),m))<=2**m*d(a,b))
    check(d(a,b)==d(b,a))
    check(d(a,c)<=d(a,b)+d(b,c))
    check(d(add(a,c),add(b,c))==d(a,b))

# Strong stabilization, weak-but-not-strong, pointwise not weak.
for n in range(1,100):
    cn={Q(0):Q(1,n)}
    fn={Q(1,n):Q(1,n)}
    gn={Q(1,n):1}
    check(v(cn)==0 and p(cn,1)==Q(1,n))
    check(v(fn)==Q(1,n) and p(fn,1)==Q(1,n))
    check(p(gn,1)==1)
    check(p({Q(n):10**n},n-1)==0)
    # Weak field multiplication counterexample.
    x={Q(-n):Q(1,n)}
    y={Q(n):n}
    check(p(x,0)==Q(1,n) and p(y,n-1)==0)
    check(mul(x,y)=={Q(0):1})
    check(v(add({Q(0):1},x))==-n)
    # Exact weak Cauchy counterexample.
    seq={Q(1,j):Q(1,2**j) for j in range(1,n+1)}
    for m in (0,n//2,n-1):
        earlier={Q(1,j):Q(1,2**j) for j in range(1,m+1)}
        check(p(add(seq,scale(earlier,-1)),1)==Q(1,2**(m+1)))
    # Fixed series 1 + t + ... (only positive exponents), finite exact support needed.
    A={Q(j):1 for j in range(1,n+1)}
    h={Q(-j):Q(1,n) for j in range(1,n+1)}
    check(p(h,0)==Q(1,n) and mul(A,h)[Q(0)]==1)

# Multiplier witness with nontrivial signs and norm estimates.
for _ in range(150):
    a=sample()
    if not a: continue
    c=sum(abs(z) for z in a.values())
    h={-q:(1 if z>0 else -1)/c for q,z in a.items()}
    check(mul(a,h)[Q(0)]==1)
    check(p(h,max(h))==1/c)
    for s in (Q(-3),Q(1,2),Q(3)):
        shifted={s-q:Q(1 if z>0 else -1) for q,z in a.items()}
        check(p(shifted,s-v(a))==1)
        check(mul(a,shifted)[s]==c)

# Finite Cauchy product: all coefficients within convolution index cutoff.
for _ in range(50):
    a=[sample() for n in range(6)]
    b=[sample() for n in range(6)]
    sa={}
    sb={}
    conv={}
    for i in range(6):
        sa=add(sa,a[i])
        sb=add(sb,b[i])
    for n in range(11):
        z={}
        for j in range(6):
            if 0<=n-j<6:
                z=add(z,mul(a[j],b[n-j]))
        conv=add(conv,z)
    check(conv==mul(sa,sb))
# Explicit geometric / monomial coefficient formula.
for N in range(1,31):
    conv={}
    for n in range(N+1):
        z={Q(n-j):Q(1,2**j) for j in range(n+1)}
        conv=add(conv,z)
    for q in range(N+1):
        check(conv[Q(q)]==2-Q(1,2**(N-q)))
print(f"{checks} exact checks PASS")
