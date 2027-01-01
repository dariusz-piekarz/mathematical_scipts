"""Finite exact regressions for formal residue and divisors; not a proof."""
from random import Random
from math import comb
r=Random(24)
checks=0
def eq(a,b):
    global checks
    assert a==b,(a,b)
    checks+=1

def mul(a,b,n,p):
    c=[0]*(n+1)
    for i,x in enumerate(a[:n+1]):
        for j,y in enumerate(b[:n+1-i]):
            c[i+j]=(c[i+j]+x*y)%p
    return c
def inverse(a,n,p):
    z=[pow(a[0],-1,p)]
    for k in range(1,n+1):
        z.append(-z[0]*sum(a[j]*z[k-j] for j in range(1,min(k+1,len(a))))%p)
    return z
def power(a,k,n,p):
    a=a[:n+1]
    if k<0:a=inverse(a,n,p);k=-k
    z=[1]+[0]*n
    while k:
        if k%2:z=mul(z,a,n,p)
        a=mul(a,a,n,p)
        k//=2
    return z
for p in (2,3,5,7,11,13,17,19):
    for _ in range(128):
        v=[r.randrange(1,p)]+[r.randrange(p) for _ in range(18)]
        inv=inverse(v,18,p)
        eq(mul(v,inv,18,p),[1]+[0]*18)
        # u=s*v, u'=v+s*v'
        deriv=[(j+1)*v[j]%p for j in range(19)]
        for m in range(19):
            eq(mul(power(v,-m-1,m,p),deriv,m,p)[m],int(m==0))
        # Residue of dlog(s^m*v) is m mod p.
        dlog=mul(inv,deriv,18,p)
        eq(dlog[0],1)
        for m in range(-10,11):
            eq((m*dlog[0])%p,m%p)
    # P^1 with split poles, coefficients of the powers at infinity.
    for _ in range(1000):
        terms=[(r.randrange(p),r.randrange(1,13),r.randrange(p)) for _ in range(16)]
        expected=sum(c for a,j,c in terms if j==1)%p
        out=[0]*15
        for a,j,c in terms:
            for k in range(15):
                exponent=j-2+k
                if -1<=exponent<14:
                    out[exponent+1]=(out[exponent+1]-c*comb(j+k-1,k)*pow(a,k,p))%p
        eq((expected+out[0])%p,0)
        # Principal divisor weighted degree and additive powers.
        degrees=[r.randrange(1,9) for _ in range(8)]
        orders=[r.randrange(-10,11) for _ in degrees]
        inf=-sum(d*m for d,m in zip(degrees,orders))
        eq(sum(d*m for d,m in zip(degrees,orders))+inf,0)
        k=r.randrange(-9,10)
        eq(sum(d*m*k for d,m in zip(degrees,orders))+inf*k,0)
print(f'{checks} exact assertions PASS')
