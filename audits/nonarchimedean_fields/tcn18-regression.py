"""Finite exact arithmetic checks for digit expansion and local bases."""
from random import Random
rng=Random(18)
def vp(a,p):
    if not a:
        return float('inf')
    a=abs(a);j=0
    while a%p==0:
        a//=p;j+=1
    return j
def value(a,p,e):
    return min((e*vp(x,p)+i for i,x in enumerate(a)),default=float('inf'))
def mul(a,b,p,e):
    c=[0]*e
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            q,r=divmod(i+j,e)
            c[r]+=p**q*x*y
    return c
n=0
for p in (2,3,5,7):
    for e in range(1,7):
        N=5
        mod=p**N
        for _ in range(160):
            a=[rng.randrange(mod) for i in range(e)]
            b=[rng.randrange(mod) for i in range(e)]
            remaining=a.copy();digits=[]
            for m in range(e*N):
                k,i=divmod(m,e)
                digit=(remaining[i]//p**k)%p
                remaining[i]-=digit*p**k
                assert value(remaining,p,e)>=m+1;n+=1
                digits.append(digit)
            rebuilt=[sum(digits[e*k+i]*p**k for k in range(N)) for i in range(e)]
            assert a==rebuilt;n+=1
            if any(a) and any(b):
                assert value(mul(a,b,p,e),p,e)==value(a,p,e)+value(b,p,e);n+=1
            assert value(a,p,e)==next((i for i,x in enumerate(digits) if x),float('inf'));n+=1
print(f'{n} exact local digit and basis checks PASS')
