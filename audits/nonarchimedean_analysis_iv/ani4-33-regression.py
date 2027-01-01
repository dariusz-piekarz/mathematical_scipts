"""Finite models: adic truncations, Neumann inverses, and formal modules."""
from random import Random
r=Random(33)
checks=0
def eq(a,b):
    global checks
    assert a==b,(a,b)
    checks+=1
# In Z/p^n, kernel of truncation and inverse of 1-e for e divisible by p.
for p in (2,3,5,7,11,13,17):
    for _ in range(5000):
        N=r.randrange(1,13); n=r.randrange(0,N+1)
        mod=p**N
        a=r.randrange(mod)
        eq(a%(p**n)==0,a//(p**n)*(p**n)==a)
        a=p*r.randrange(mod)
        accum=0;term=1
        for k in range(N):
            accum=(accum+term)%mod
            term=term*a%mod
        eq((1-a)*accum%mod,1)
        eq(term,0)
        # Truncation commutes with reduction of the inverse.
        eq(accum%(p**n),pow((1-a)%(p**n),-1,p**n) if n else 0)
# Truncated formal series multiplication and reductions modulo (p,T)^N.
def prod(a,b,N,p):
    return [sum(a[j]*b[k-j] for j in range(k+1))%p**(N-k) for k in range(N)]
for p in (2,3,5,7):
    for _ in range(1800):
        N=r.randrange(2,12);n=r.randrange(1,N+1)
        a=[r.randrange(p**(N-k)) for k in range(N)]
        b=[r.randrange(p**(N-k)) for k in range(N)]
        c=prod(a,b,N,p)
        eq([c[k]%p**(n-k) for k in range(n)],prod(a[:n],b[:n],n,p))
        # Compatibility of additive coefficient lift along truncations.
        extra=[r.randrange(p**(N-k)) for k in range(n,N)]
        lifted=[a[k]%p**(n-k)+p**(n-k)*r.randrange(p**(N-n)) for k in range(n)]+extra
        eq([a[k]%p**(n-k) for k in range(n)],[lifted[k]%p**(n-k) for k in range(n)])
print(f'{checks} exact assertions PASS')
