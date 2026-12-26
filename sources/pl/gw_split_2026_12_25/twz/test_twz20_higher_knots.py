"""Finite model checks for complement dimensions, spinning group and normal coordinates."""
from itertools import permutations
from math import sqrt
from random import Random
rng=Random(2001)
for p in range(1,11):
    for q in range(1,11):
        n=p+q
        assert [i for i in range(n+1) if n-i-1==p]==[q-1]
        for j in range(1,q-1):
            assert j+1+p-n<0
# Standard exterior parametrization and its inverse.
for _ in range(500):
    p,q=rng.randrange(1,8),rng.randrange(1,8)
    eps=rng.uniform(.05,.95); r=sqrt(1-eps*eps)
    u=[rng.uniform(-1,1) for i in range(p+1)]
    scale=rng.random()/sqrt(sum(a*a for a in u)); u=[a*scale for a in u]
    v=[rng.uniform(-1,1) for i in range(q)]
    norm=sqrt(sum(a*a for a in v));v=[a/norm for a in v]
    x=[r*a for a in u]
    y=[sqrt(1-r*r*sum(a*a for a in u))*a for a in v]
    assert abs(sum(a*a for a in x+y)-1)<1e-12
    yn=sqrt(sum(a*a for a in y))
    assert yn>=eps-1e-12
    assert max(abs(a/r-b) for a,b in zip(x,u))<1e-12
    assert max(abs(a/yn-b) for a,b in zip(y,v))<1e-12
# Trefoil relation has noncommuting image in S3, preserved by t=1.
def mul(a,b):return tuple(a[b[i]] for i in range(3))
a,b=(1,0,2),(0,2,1);one=(0,1,2)
assert mul(mul(a,b),a)==mul(mul(b,a),b)
assert mul(a,b)!=mul(b,a)
seen={one}; prev=set()
while seen!=prev:
    prev=set(seen);seen|={mul(x,y) for x in prev for y in (a,b)}
assert seen==set(permutations(range(3)))
# Module quotient by t−1 in specific finite Laurent ring examples:
# f=t²-t+1, f(1)=1 and f=1+t(t−1).
# Therefore t−1 inverse is -t modulo f.
for p in (2,3,5,7,11,101):
    for u in range(p):
        for v in range(p):
            def times_t(x):return (-x[1]%p,(x[0]+x[1])%p)
            T=times_t((u,v))
            w=((T[0]-u)%p,(T[1]-v)%p)
            z=times_t(w)
            assert (-z[0]%p,-z[1]%p)==(u,v)
print("TWZ20 100 dimension pairs, 500 exterior coordinates, S3 and Laurent-module finite models PASS")
