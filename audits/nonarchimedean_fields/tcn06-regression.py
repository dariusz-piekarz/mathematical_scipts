"""Finite exact tests of rational digit recurrence and minimal periods."""
from fractions import Fraction as F
from math import gcd
from itertools import product
count=0
for p in (2,3,5,7,11):
    for a,b in product(range(-25,26),range(1,26)):
        q=F(a,b);a0,b0=q.numerator,q.denominator
        if b0%p==0:continue
        inv=pow(b0,-1,p)
        states={};digits=[];state=a0
        while state not in states:
            states[state]=len(digits)
            d=(state*inv)%p
            assert (state-b0*d)%p==0
            assert 0<=d<p
            state=(state-b0*d)//p
            assert abs(state)<=max(abs(a0),b0)
            assert gcd(state,b0)==1
            digits.append(d)
            count+=4
        N=states[state];ell=len(digits)-N
        A=sum(d*p**j for j,d in enumerate(digits[:N]))
        B=sum(d*p**j for j,d in enumerate(digits[N:]))
        assert q==A+F(p**N*B,1-p**ell)
        assert (N==0)==(F(-1)<=q<=0)
        if b0==1:
            assert ell==1
        else:
            assert pow(p,ell,b0)==1 and all(pow(p,k,b0)!=1 for k in range(1,ell))
        count+=3
        # reconstruction from successive finite residues
        def digit(j):
            return digits[j] if j<N else digits[N+(j-N)%ell]
        for n in range(1,8):
            s=sum(digit(j)*p**j for j in range(n))
            assert 0<=s<p**n
            assert (s*b0-a0)%p**n==0
            count+=2
print(count,'exact checks passed')
