"""Finite exact regressions; not a substitute for the general proofs."""
from fractions import Fraction as Q
from itertools import product
def vp(x,p):
    x=Q(x)
    if x==0: return None
    n,m=abs(x.numerator),x.denominator;k=0
    while n%p==0:n//=p;k+=1
    while m%p==0:m//=p;k-=1
    return k
def abs_p(x,p):
    k=vp(x,p)
    return 0 if k is None else Q(p)**(-k)
count=0
for p in (2,3,5):
    xs=range(p**3)
    for n in (1,2,3):
        parts=[{x for x in xs if abs_p(x-a,p)<Q(p)**(1-n)} for a in range(p**n)]
        assert all(parts[a]=={x for x in xs if x%p**n==a} for a in range(p**n))
        assert set.union(*parts)==set(xs)
        assert sum(map(len,parts))==len(xs)
        count+=len(parts)+2
    for n in range(1,11):
        x,y=p**n,p**(n+1)
        assert abs_p(x-y,p)==Q(p)**(-n)
        assert abs_p(Q(1,x)-Q(1,y),p)==p**(n+1)
        count+=2
    for x,y in product(range(-7,8),repeat=2):
        f=lambda t:1+p*t*t
        assert abs_p(f(x)-f(y),p)<=Q(1,p)*abs_p(x-y,p)
        count+=1
    seq=[0]
    for _ in range(7):seq.append(1+p*seq[-1]**2)
    for n,m in product(range(len(seq)),repeat=2):
        if m>n:
            assert abs_p(seq[m]-seq[n],p)<=abs_p(seq[n+1]-seq[n],p)<=Q(p)**(-n)
            count+=1
    if p==3:
        assert seq[:5]==[0,1,4,49,7204]
        assert seq[3]%27==22==seq[7]%27
        count+=2
# Nonuniform strict contractions: finite restrictions of explicit spaces.
def metric_max(x,y):return 0 if x==y else max(x,y)
X=[Q(0)]+[Q(1,n) for n in range(1,13)]
f=lambda x: 0 if x==0 else x/(1+x)
Y=list(range(1,13))
d=lambda m,n:metric_max(1+Q(1,m),1+Q(1,n))
for a,b,c in product(X,repeat=3):
    assert metric_max(a,c)<=max(metric_max(a,b),metric_max(b,c))
    if a!=b:assert metric_max(f(a),f(b))<metric_max(a,b)
    count+=1
for a,b,c in product(Y,repeat=3):
    assert d(a,c)<=max(d(a,b),d(b,c))
    if a!=b:assert d(a+1,b+1)<d(a,b)
    count+=1
# Exact a posteriori fixed-point error for affine contractions on Q_p.
for p in (2,3,5,7):
    for k in range(1,7):
        a=p**k
        for b in range(-4,5):
            fixed=Q(b,1-a)
            for x in range(-10,11):
                fx=a*x+b
                assert abs_p(x-fixed,p)==abs_p(x-fx,p)
                assert abs_p(fx-fixed,p)==Q(1,p)**k*abs_p(x-fixed,p)
                count+=2
print(count,'exact cases PASS')
