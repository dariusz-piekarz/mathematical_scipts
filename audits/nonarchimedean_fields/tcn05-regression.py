"""Finite exact checks for congruences, units, and inverse-limit arithmetic."""
from math import gcd
from fractions import Fraction as F
def residue(x,p,n):
    m=p**n
    assert gcd(x.denominator,m)==1
    return x.numerator*pow(x.denominator,-1,m)%m
count=0
for p in (2,3,5,7):
    for n in range(1,5):
        mod=p**n
        units=[a for a in range(mod) if gcd(a,mod)==1]
        assert len(units)==(p-1)*p**(n-1)
        count+=1
        for a in units:
            assert a*pow(a,-1,mod)%mod==1 and a%p!=0
            count+=1
        for x in range(-10,11):
            for b in range(1,12):
                if b%p==0:continue
                q=F(x,b)
                a=residue(q,p,n)
                assert ((q-a).numerator)%mod==0
                assert residue(q,p,n+1)%mod==a
                count+=2
                for c in range(-5,6):
                    z=F(c,1)
                    assert residue(q+z,p,n)==(a+c)%mod
                    assert residue(q*z,p,n)==a*c%mod
                    count+=2
assert [residue(F(5,2),3,n) for n in (1,2,3)]==[1,7,16]
count+=1
print(count,'exact checks passed')
