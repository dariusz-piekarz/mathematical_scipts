"""Finite models: Laurent splitting, geometric correction, fibers and line bundles."""
from itertools import product
from random import Random
r=Random(17); n=0
def check(b):
    global n
    assert b
    n+=1
def add(a,b,m):
    return {i:(a.get(i,0)+b.get(i,0))%m for i in a.keys()|b.keys() if (a.get(i,0)+b.get(i,0))%m}
def neg(a,m):return {i:-v%m for i,v in a.items() if v%m}
def mul(a,b,m):
    out={}
    for i,x in a.items():
        for j,y in b.items():out[i+j]=(out.get(i+j,0)+x*y)%m
    return {i:v for i,v in out.items() if v}
for p in (2,3,5,7):
    N=4;m=p**N
    for _ in range(500):
        u={i:r.randrange(1,m) for i in range(-4,5) if r.randrange(2)}
        # Multiply the negative part by an approximation c'=1+p h of c=1.
        cprime=add({0:1},{r.randrange(-2,3):p*r.randrange(m//p)},m)
        rest=u;v={};w={}
        for k in range(N):
            vp={i:x for i,x in rest.items() if i>=0}
            wm=mul({i:x for i,x in rest.items() if i<0},cprime,m)
            v=add(v,vp,m);w=add(w,wm,m)
            nextrest=add(rest,neg(add(vp,wm,m),m),m)
            check(all(x%p**(k+1)==0 for x in nextrest.values()))
            check(add(add(v,w,m),nextrest,m)==u)
            rest=nextrest
        check(not rest)
        check(add(v,w,m)==u)
# L_n on the projective line: exact overlap comparison for bounded polynomials.
for p in (2,3,5,7):
    for deg in range(-5,8):
        for _ in range(250):
            a=[r.randrange(p) for _ in range(9)]
            b=[r.randrange(p) for _ in range(9)]
            if r.randrange(3)==0 and deg>=0:
                a=[r.randrange(p) if j<=deg else 0 for j in range(9)]
                b=[a[deg-j] if 0<=deg-j<len(a) else 0 for j in range(9)]
            left={i:v for i,v in enumerate(a) if v}
            right={deg-j:v for j,v in enumerate(b) if v}
            criterion=(not any(a) and not any(b)) if deg<0 else (not any(a[deg+1:]) and not any(b[deg+1:]) and a[:deg+1]==b[:deg+1][::-1])
            check((left==right)==criterion)
# Nakayama model for rank two over Z/p^2: generators lift a basis modulo p.
for p in (2,3,5):
    m=p*p
    for _ in range(250):
        a,b,c,d=[r.randrange(m) for i in range(4)]
        det=(a*d-b*c)%m
        if det%p==0: continue
        di=pow(det,-1,m)
        for i,j in product(range(m),repeat=2):
            x=(di*(d*i-b*j))%m;y=(di*(-c*i+a*j))%m
            check(((a*x+b*y)%m,(c*x+d*y)%m)==(i,j))
# Finite projection/base-change model over A=Z/p², B=A[t]/(t²).
# Passing to C=A/(p) commutes with the B-action and the coefficient quotient.
for p in (2,3,5,7,11):
    modulus=p*p
    for _ in range(600):
        a,b,c,d=[r.randrange(modulus) for j in range(4)]
        productB=((a*c)%modulus,(a*d+b*c)%modulus)
        productC=((a%p)*(c%p)%p,((a%p)*(d%p)+(b%p)*(c%p))%p)
        check(tuple(z%p for z in productB)==productC)
        # Tensoring with A/(p) annihilates p-times every vector.
        check(all((p*z)%p==0 for z in productB))
print(f"{n} exact finite assertions PASS")
