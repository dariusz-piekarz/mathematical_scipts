from math import gcd,isqrt,prod
from collections import defaultdict
from functools import lru_cache

checks=0

def check(condition):
    global checks
    assert condition
    checks+=1

@lru_cache(maxsize=None)
def factor(n):
    k=2
    factors=[]
    while k*k<=n:
        v=0
        while n%k==0:
            n//=k
            v+=1
        if v:
            factors.append((k,v))
        k+=1
    if n>1:
        factors.append((n,1))
    return tuple(factors)

def unit_count(a,p,e,k):
    q=p**e
    if a%p==0:
        return 0
    if p>2:
        N=p**(e-1)*(p-1)
        d=gcd(k,N)
        return d if pow(a,N//d,q)==1 else 0
    if k%2 or e==1:
        return 1
    r=0
    while k%2==0:
        k//=2
        r+=1
    if a%2**min(e,r+2)!=1:
        return 0
    return 2 if e==2 else 2**(1+min(r,e-2))

def count(a,p,e,k):
    q=p**e
    a%=q
    if a==0:
        return p**(e-(e+k-1)//k)
    v=0
    u=a
    while u%p==0:
        u//=p
        v+=1
    if v%k:
        return 0
    s=v//k
    return p**((k-1)*s)*unit_count(u,p,e-v,k)

def root_map(q,k):
    r=defaultdict(set)
    for x in range(q):
        r[pow(x,k,q)].add(x)
    return r

def log_discrete(a,g,N,q):
    b=isqrt(N-1)+1
    T={pow(g,j,q):j for j in range(b)}
    y=a
    step=pow(pow(g,b,q),-1,q)
    for i in range(b):
        if y in T:
            return (i*b+T[y])%N
        y=y*step%q
    raise AssertionError("not found")

for p in (2,3,5,7,11,13,17,19):
    e=1
    while p**e<=1300:
        q=p**e
        if p>2:
            N=p**(e-1)*(p-1)
            g=next(g for g in range(1,q) if gcd(g,q)==1 and
                   all(pow(g,N//l,q)!=1 for l,_ in factor(N)))
            for h in range(N):
                a=pow(g,h,q)
                check(log_discrete(a,g,N,q)==h)
        else:
            N=2**max(0,e-2)
            g=5%q
            for h in range(N):
                check(log_discrete(pow(g,h,q),g,N,q)==h)
        for k in range(1,13):
            roots=root_map(q,k)
            for a in range(q):
                check(len(roots[a])==count(a,p,e,k))
                if gcd(a,q)==1:
                    check(len(roots[a])==unit_count(a,p,e,k))
                if a and a%p==0:
                    u=a
                    v=0
                    while u%p==0:
                        v+=1
                        u//=p
                    if v%k==0:
                        s=v//k
                        l=e-v
                        Y=root_map(p**l,k)[u%(p**l)]
                        predicted={p**s*(y+p**l*j) for y in Y for j in range(p**((k-1)*s))}
                        check(predicted==roots[a])
        e+=1

for m in range(2,151):
    for k in range(1,9):
        R=root_map(m,k)
        for a in range(m):
            check(len(R[a])==prod(count(a,p,e,k) for p,e in factor(m)))
for N in range(1,81):
    for k in range(1,15):
        d=gcd(k,N)
        exps=defaultdict(list)
        for t in range(N):
            exps[k*t%N].append(t)
        for h in range(N):
            check(bool(exps[h])==(h%d==0)==(h*(N//d)%N==0))
            check(len(exps[h])==(d if h%d==0 else 0))
            if exps[h]:
                check(set(exps[h])=={(exps[h][0]+j*N//d)%N for j in range(d)})
check(root_map(35,3)[8]=={2,22,32})
check(root_map(27,3)[8]=={2,11,20})
check(root_map(17,4)[13]=={3,5,12,14})
print(f"TL-13: {checks} exact checks PASS")
