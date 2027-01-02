"""Finite exact arithmetic regressions, not a proof of the analytic theorems."""
from fractions import Fraction as Q
from itertools import product
def abs_p(x,p):
    x=Q(x)
    if not x:return Q(0)
    a,b=abs(x.numerator),x.denominator;k=0
    while a%p==0:a//=p;k+=1
    while b%p==0:b//=p;k-=1
    return Q(p)**(-k)
count=0
for p in (2,3,5):
    xs=range(p**3)
    proj=lambda f,n,x:f(x%p**n)
    for f in (lambda x:x,lambda x: x*x+2*x-1,lambda x: (x%p**2)*p-1):
        for m,n in product(range(4),repeat=2):
            for x in xs:
                assert proj(lambda y:proj(f,n,y),m,x)==proj(f,min(m,n),x)
                count+=1
        for n in range(4):
            groups=[[f(x) for x in xs if x%p**n==r] for r in range(p**n)]
            osc=max(abs_p(x-y,p) for group in groups for x in group for y in group)
            err=max(abs_p(f(x)-proj(f,n,x),p) for x in xs)
            assert osc==err
            for k in (-1,0,1,2):
                g=lambda x:proj(f,n,x)+k*p**n
                gerr=max(abs_p(f(x)-g(x),p) for x in xs)
                assert gerr>=osc
                assert (gerr==osc)==all(abs_p(g(a)-f(a),p)<=osc for a in range(p**n))
                count+=1
    for n in range(3):
        assert max(abs_p(x-x%p**n,p) for x in xs)==Q(p)**(-n)
        count+=1
    for N in range(8):
        def f(m):return p**max(0,m)
        vals=range(-3,12)
        assert max(abs_p(f(m),p) for m in vals if m>N)==Q(p)**(-N-1)
        assert all((abs_p(f(m),p)>=Q(p)**(-N))==(m<=N) for m in vals)
        count+=2
for q in (2,3,4,5):
    for n in range(1,5):
        for i in range(n+1):
            # All words of length n with a fixed prefix of length i.
            prefix=(q-1,)*i
            words=[prefix+tail for tail in product(range(q),repeat=n-i)]
            assert len(set(words))==q**(n-i) and all(w[:i]==prefix for w in words)
            count+=1
assert [1,2,4,0]*2==[([1,2,4,0])[i%4] for i in range(8)]
count+=1
print(count,'exact cases PASS')
