"""Finite exact checks of Eisenstein cyclotomic coefficients and tame lifts."""
from math import comb,gcd
from random import Random
rng=Random(20)
checks=0
for p in (2,3,5,7,11,13):
    for r in range(1,5):
        d=p**(r-1)*(p-1)
        if d>500: continue
        c=[0]*(d+1)
        for j in range(p):
            k=j*p**(r-1)
            for i in range(k+1):
                c[i]+=comb(k,i)
        assert c[0]==p;checks+=1
        assert c[-1]==1;checks+=1
        for a in c[:-1]:
            assert a%p==0;checks+=1
    for degree in range(1,14):
        if gcd(p,degree)!=1: continue
        for _ in range(20):
            N=6
            target=1+p*rng.randrange(p**(N-1))
            x=1
            for j in range(1,N):
                candidates=[x+k*p**j for k in range(p)]
                roots=[r for r in candidates if (pow(r,degree,p**(j+1))-target)%p**(j+1)==0]
                assert len(roots)==1;checks+=1
                x=roots[0]
                assert x%p==1;checks+=1
            assert pow(x,degree,p**N)==target%p**N;checks+=1
print(f'{checks} exact polynomial and congruence checks PASS')
