"""Finite exact checks for Hensel steps, nonmonic transform and strong condition."""
from itertools import product
from fractions import Fraction as F

def ev(cs,x):return sum(c*x**i for i,c in enumerate(cs))
def der(cs,x):return sum(i*c*x**(i-1) for i,c in enumerate(cs) if i)
def v(x,p):
    x=F(x)
    if not x:return float('inf')
    a,b=abs(x.numerator),x.denominator;e=0
    while a%p==0:a//=p;e+=1
    while b%p==0:b//=p;e-=1
    return e
count=0
for p in (2,3,5,7):
    for cs in product(range(-2,3),repeat=3):
        for a in range(p):
            if ev(cs,a)%p or der(cs,a)%p==0:continue
            r=a
            for n in range(1,5):
                mod=p**n
                roots=[r+k*mod for k in range(p) if ev(cs,r+k*mod)%(p*mod)==0]
                assert len(roots)==1
                r=roots[0]
                assert r%p==a
                count+=2
    for k in range(3,10):
        R=1+p**k
        f=[-(R**2),0,1]
        a=F(1);s=v(der(f,a),p)
        d=v(ev(f,a),p)
        assert d>2*s and v(R-a,p)==d-s
        count+=1
        for n in range(3):
            new=a-ev(f,a)/der(f,a)
            assert v(der(f,new),p)==s
            assert v(ev(f,new),p)>=2*(v(ev(f,a),p)-s)
            a=new;count+=2
for p in (2,3,5,7):
    for c0,c1,c2,c3 in product(range(-3,4),repeat=4):
        if not c0 or c0%p or c1%p:continue
        d=3
        for z in range(1,5):
            if z%p==0:continue
            cs=(c0,c1,c2,c3)
            g=z**d+c1*z**2+c2*c0*z+c3*c0**2
            assert g==F(z**d,c0)*ev(cs,F(c0,z))
            count+=1
print(count,'exact checks passed')
