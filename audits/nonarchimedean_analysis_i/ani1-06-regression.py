"""Finite exact arithmetic checks for ANI1-06; not proofs."""
from fractions import Fraction as Q
from math import prod
from itertools import product
def absp(x,p):
    x=Q(x)
    if not x:return Q(0)
    a,b=abs(x.numerator),x.denominator;k=0
    while a%p==0:a//=p;k+=1
    while b%p==0:b//=p;k-=1
    return Q(p)**(-k)
def s(z):return 3*z*z-2*z*z*z
count=0
for p in (2,3,5,7):
    for k,j,b in product(range(1,5),range(-12,13),(0,1)):
        z=b+j*p**k
        assert absp(s(z)-b,p)<=absp(z-b,p)**2
        count+=1
    for z,b in product(range(-20,21),(0,1)):
        if (z-b)%p: continue
        r=absp(z-b,p)
        for k in range(4):
            assert absp(z-b,p)<=r**(2**k)
            count+=1
            if k<3:z=s(z)
    # First diameter split; compare all sample points, exact fractions.
    for S in ([Q(-1),Q(0),Q(1),Q(p),Q(p*p),Q(2*p)],
              [Q(1,p),Q(1,p)+1,Q(0),Q(2),Q(p),Q(p**2)],
              [Q(0),Q(p),Q(p*p),Q(p**2+p**3)]):
        S=set(S)
        D=max(absp(x-y,p) for x,y in product(S,repeat=2))
        parts={frozenset(y for y in S if absp(x-y,p)<D) for x in S}
        assert len(parts)>=2 and set.union(*(set(C) for C in parts))==S
        r=max(absp(x-y,p)/D for C in parts for x,y in product(C,repeat=2))
        assert r<1
        for C in parts:
            a=min(C); others=[min(B) for B in parts if B!=C]
            for x in S:
                h=prod((x-b)/(a-b) for b in others)
                target=int(x in C)
                assert absp(h-target,p)<=r
                assert absp(s(h)-target,p)<=r*r
                count+=2
    for a0,a1 in product(range(-3,4),repeat=2):
        for n in range(2,6):
            x=Q(p)**(-n); a2=Q(1)
            assert absp(a0+a1*x+a2*x*x,p)==absp(x,p)**2
            count+=1
# The exact supremum error is attained at x=2 at every refinement.
z=2
for j in range(7):
    assert absp(z,2)==Q(2)**(-2**j)
    count+=1
    if j<6:z=s(z)
# Localization: use integer-valued approximants on a finite sample in Z_2.
S=range(16)
for j in range(3):
    sharpen=lambda z: s(z) if j==0 else s(s(z)) if j==1 else s(s(s(z)))
    for x in S:
        g=sharpen(1-x) # even residue class
        h=sharpen(1-Q(x,2)) # divisible by four among even x
        V=int(x%2==0); U=int(x%4==0)
        error=absp(g*h-U,2)
        assert error<=max(absp(g-V,2)*absp(h,2),absp(V*(h-U),2))
        count+=1
# F_2[t] represented by bit strings; squaring doubles exponents.
def sq(x):return sum(1<<(2*i) for i in range(x.bit_length()) if x>>i&1)
def val_t(x):return (x&-x).bit_length()-1 if x else float('inf')
for x in range(1,64):
    y=x
    v=val_t(x)
    for n in range(5):
        assert val_t(y)==v*2**n
        count+=1
        y=sq(y)
print(count,"exact cases PASS")
