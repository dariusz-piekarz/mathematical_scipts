"""Finite models for classical conjugacy, orbit ultrametrics, fibers, and inequalities."""
from fractions import Fraction as Q
import random
checks=0
def ck(v):
    global checks
    assert v
    checks+=1
random.seed(1409)
for p in (3,5,7,11):
    d=next(x for x in range(1,p) if pow(x,(p-1)//2,p)==p-1)
    def add(a,b):return ((a[0]+b[0])%p,(a[1]+b[1])%p)
    def neg(a):return (-a[0]%p,-a[1]%p)
    def mul(a,b):return ((a[0]*b[0]+d*a[1]*b[1])%p,(a[0]*b[1]+a[1]*b[0])%p)
    def conj(a):return a[0],-a[1]%p
    def powr(a,k):
        v=(1,0)
        for _ in range(k):v=mul(v,a)
        return v
    for i in range(p):
        for j in range(p):
            x=(i,j);y=conj(x)
            ck(powr(x,p)==y)
            tr=add(x,y);nm=mul(x,y)
            ck(tr[1]==0 and nm[1]==0)
            ck(add(add(mul(x,x),neg(mul(tr,x))),nm)==(0,0))
            ck((x==y)==(j==0))
    def point():
        return tuple(tuple((random.randrange(p),random.randrange(p)) for _ in range(4)) for _ in range(2))
    def con(a):return tuple(tuple(conj(x) for x in coord) for coord in a)
    def dist(a,b):
        for k in range(4):
            if any(x[k]!=y[k] for x,y in zip(a,b)):return Q(1,p**k)
        return Q(0)
    def quot(a,b):return min(dist(a,b),dist(a,con(b)))
    for _ in range(1600):
        a,b,c=point(),point(),point()
        if _%3==0:
            b=con(a)
        ck(dist(a,b)==dist(con(a),con(b)))
        ck(quot(a,b)==quot(b,a)==quot(con(a),b)==quot(a,con(b)))
        ck(quot(a,c)<=max(quot(a,b),quot(b,c)))
        ck((quot(a,b)==0)==(a==b or a==con(b)))
# Finite fiber algebra F_p[T]/prod(T-a_i): explicit CRT idempotents.
for p in (3,5,7,11,13,17):
    for _ in range(100):
        a=random.sample(range(p),random.randint(1,p))
        for i,x in enumerate(a):
            denom=1
            for y in a:
                if x!=y:denom=denom*(x-y)%p
            for j,z in enumerate(a):
                num=1
                for y in a:
                    if y!=x:num=num*(z-y)%p
                ck(num*pow(denom,-1,p)%p==int(i==j))
# Algebraic reformulation of strict norm inequalities by rational powers.
for p in (2,3,5):
    for k in range(-9,10):
        for m in range(1,6):
            for e in range(-9,10):
                # |f|=p^k, |a|=p^e; |a/f^m|<=1 iff |f|^m>=|a|.
                ck((e-m*k<=0)==(m*k>=e))
                ck((m*k-e<=0)==(m*k<=e))
# Multiplicity model: independent primary factors and exact CRT projections.
import sympy as sp
x=sp.Symbol('x')
for p in (3,5,7,11):
    for _ in range(25):
        a=random.sample(range(p),random.randint(1,min(p,4)))
        exponents=[random.randint(1,4) for _ in a]
        factors=[sp.Poly((x-i)**e,x,modulus=p) for i,e in zip(a,exponents)]
        M=sp.Poly(1,x,modulus=p)
        for f in factors:M*=f
        ids=[]
        for i,f in enumerate(factors):
            g=M.exquo(f)
            u=sp.invert(g,f)
            e=(g*u).rem(M);ids.append(e)
            ck((e*e-e).rem(M).is_zero)
            for j,h in enumerate(factors):
                ck((e-sp.Poly(int(i==j),x,modulus=p)).rem(h).is_zero)
        ck((sum(ids,sp.Poly(0,x,modulus=p))-sp.Poly(1,x,modulus=p)).rem(M).is_zero)
        ck(M.degree()==sum(exponents))
print(f"{checks} exact assertions PASS")
