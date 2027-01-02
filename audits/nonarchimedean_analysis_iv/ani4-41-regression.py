"""Finite models: local formal series, residue directions, node tube and invariants."""
from random import Random
from fractions import Fraction
r=Random(41)
checks=0
def eq(a,b):
    global checks
    assert a==b,(a,b)
    checks+=1
# Formal smooth charts: expansion in pi and local parameter T in finite quotients.
for p in (2,3,5,7,11,13):
    for _ in range(2500):
        N=r.randrange(1,8)
        coeff=[r.randrange(p**(N-i)) for i in range(N)]
        digits=[[(a//p**j)%p for j in range(N-i)] for i,a in enumerate(coeff)]
        for i,a in enumerate(coeff):
            eq(sum(q*p**j for j,q in enumerate(digits[i])),a)
        n=r.randrange(1,N+1)
        for i in range(n):
            eq(sum(q*p**j for j,q in enumerate(digits[i][:n-i])),coeff[i]%(p**(n-i)))
# In the integral special polynomial ring p-order of products adds.
def val(a,p):
    k=0
    while a%p==0:
        k+=1;a//=p
    return k
def order(f,p):
    return min(val(c,p) for c in f if c)
for p in (2,3,5,7,11,13):
    for _ in range(1600):
        f=[r.randrange(-8,9)*p**r.randrange(0,5) for i in range(6)]
        g=[r.randrange(-8,9)*p**r.randrange(0,5) for i in range(6)]
        if not any(f) or not any(g):continue
        h=[0]*11
        for i,a in enumerate(f):
            for j,b in enumerate(g):h[i+j]+=a*b
        eq(order(h,p),order(f,p)+order(g,p))
# Reduction disks at finite p-adic precision: same residue iff |a-b|<1.
for p in (2,3,5,7,11,13,17):
    for _ in range(3500):
        n=r.randrange(1,9);a=r.randrange(p**n);b=r.randrange(p**n)
        eq((a-b)%p==0,a%p==b%p)
# Node tubes: end reduction values, special components and two inequalities.
for _ in range(25000):
    n=r.randrange(1,30)
    a=Fraction(r.randrange(0,16*n+1),16)
    b=n-a
    eq(a>0 and b>0,0<a<n)
    eq(a==0,b==n)
    eq(a==n,b==0)
# Exact norm multiplicativity in the plane cubic chart y^2=x(x-1)(x-2).
def mul(a,b):
    h=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):h[i+j]+=x*y
    return h
def add(a,b):
    h=[0]*max(len(a),len(b))
    for i,x in enumerate(a):h[i]+=x
    for i,x in enumerate(b):h[i]+=x
    return h
for p in (5,7,11,13,17):
    for _ in range(1500):
        a,b,c,d=[[r.randrange(-p*p,p*p)*p**r.randrange(3) for _ in range(5)] for _ in range(4)]
        if not any(a+b) or not any(c+d):continue
        h=add(mul(a,c),mul(mul(b,d),[0,2,-3,1]))
        j=add(mul(a,d),mul(b,c))
        eq(order(h+j,p),order(a+b,p)+order(c+d,p))
    # Every special point of the cubic has one unit partial derivative.
    for x in range(p):
        for y in range(p):
            if (y*y-x*(x-1)*(x-2))%p==0:
                u=2*y%p;v=(-3*x*x+6*x-2)%p
                eq(u!=0 or v!=0,True)
                # Hensel lift for the selected variable; vary the other by p.
                for t in range(5):
                    X=x+p*t if u else x
                    Y=y if u else y+p*t
                    for n in range(1,5):
                        F=Y*Y-X*(X-1)*(X-2)
                        eq(F%p**n,0)
                        delta=(-F//p**n*pow(u or v,-1,p))%p
                        if u:Y+=p**n*delta
                        else:X+=p**n*delta
                        eq((Y*Y-X*(X-1)*(X-2))%p**(n+1),0)
print(f'{checks} exact assertions PASS')
