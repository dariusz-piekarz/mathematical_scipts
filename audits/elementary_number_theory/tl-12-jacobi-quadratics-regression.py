from math import gcd, prod
from collections import defaultdict, Counter
from functools import lru_cache

checks=0

def check(condition):
    global checks
    assert condition
    checks+=1

@lru_cache(maxsize=None)
def factor(n):
    out=[]
    k=2
    while k*k<=n:
        v=0
        while n%k==0:
            n//=k
            v+=1
        if v:
            out.append((k,v))
        k+=1
    if n>1:
        out.append((n,1))
    return tuple(out)

@lru_cache(maxsize=None)
def squares(p):
    return {x*x%p for x in range(1,p)}

def legendre(a,p):
    return 0 if a%p==0 else (1 if a%p in squares(p) else -1)

def jacobi_ref(a,n):
    return prod(legendre(a,p)**e for p,e in factor(n))

def jacobi(a,n):
    a%=n
    eps=1
    while a:
        t=0
        while a%2==0:
            t+=1
            a//=2
        eps*=(-1)**(t*((n*n-1)//8))
        if a%4==n%4==3:
            eps=-eps
        a,n=n%a,a
    return eps if n==1 else 0

def root_map(q):
    result=defaultdict(set)
    for x in range(q):
        result[x*x%q].add(x)
    return result

def unit_roots(u,p,k):
    if p==2:
        if k<=3:
            return {x for x in range(1,2**k,2) if x*x%2**k==u%2**k}
        roots=unit_roots(u,2,k-1)
        return {x for r in roots for x in (r,r+2**(k-1)) if x*x%2**k==u%2**k}
    roots={x for x in range(1,p) if x*x%p==u%p}
    for l in range(1,k):
        q=p**l
        roots={r+q*(((u-r*r)//q)*pow(2*r,-1,p)%p) for r in roots}
    return roots

def square_roots(a,p,e):
    q=p**e
    a%=q
    if a==0:
        return set(range(0,q,p**((e+1)//2)))
    v=0
    u=a
    while u%p==0:
        u//=p
        v+=1
    if v%2:
        return set()
    s=v//2
    k=e-v
    return {p**s*(y+p**k*j) for y in unit_roots(u,p,k) for j in range(p**s)}

for n in range(1,302,2):
    check(jacobi(-1,n)==(-1)**((n-1)//2))
    check(jacobi(2,n)==(-1)**((n*n-1)//8))
    for a in range(-n,n+1):
        j=jacobi(a,n)
        check(j==jacobi_ref(a,n))
        check((j==0)==(gcd(a,n)>1))
        if gcd(a,n)==1:
            check(jacobi(a*a,n)==1)
    for m in range(1,302,2):
        if gcd(m,n)==1:
            check(jacobi(m,n)*jacobi(n,m)==(-1)**(((m-1)//2)*((n-1)//2)))

for p in (2,3,5,7,11,13):
    e=1
    while p**e<=1800:
        q=p**e
        rm=root_map(q)
        for a in range(q):
            predicted=square_roots(a,p,e)
            check(predicted==rm[a])
            if a%p:
                if p==2:
                    count=1 if e==1 else 2*(a%4==1) if e==2 else 4*(a%8==1)
                else:
                    count=1+legendre(a,p)
                check(len(predicted)==count)
        e+=1

for m in range(2,151):
    r=root_map(m)
    for a in range(m):
        check(len(r[a])==prod(len(square_roots(a,p,e)) for p,e in factor(m)))
    if m%2:
        for a in range(m):
            if gcd(a,m)==1 and r[a]:
                check(jacobi(a,m)==1)

for m in range(2,21):
    for A in range(-3,4):
        if A==0:
            continue
        for B in range(-4,5):
            for C in range(-4,5):
                expected={x for x in range(m) if (A*x*x+B*x+C)%m==0}
                a,b,c=(A,B,C) if A>0 else (-A,-B,-C)
                D=b*b-4*a*c
                q=4*a*m
                ys=[y for y in range(q) if (y*y-D)%q==0 and (y-b)%(2*a)==0]
                xs=Counter(((y-b)//(2*a))%m for y in ys)
                check(set(xs)==expected and all(v==2 for v in xs.values()))
                if gcd(2*A,m)==1:
                    check({pow(2*A,-1,m)*(y-B)%m for y in range(m) if (y*y-(B*B-4*A*C))%m==0}==expected)

check(jacobi(37,95)==1)
check(jacobi(2,15)==1 and not root_map(15)[2])
check(square_roots(36,2,6)=={6,10,22,26,38,42,54,58})
print(f"TL-12: {checks} exact checks PASS")
