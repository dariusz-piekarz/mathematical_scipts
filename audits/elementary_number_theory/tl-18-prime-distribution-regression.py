from math import comb,isqrt,prod,lcm
from collections import Counter

checks=0

def check(condition):
    global checks
    assert condition
    checks+=1

LIMIT=20000
is_prime=[True]*(LIMIT+1)
is_prime[0]=is_prime[1]=False
for p in range(2,isqrt(LIMIT)+1):
    if is_prime[p]:
        for n in range(p*p,LIMIT+1,p):
            is_prime[n]=False
P=[n for n in range(2,LIMIT+1) if is_prime[n]]
pi=[0]*(LIMIT+1)
for n in range(1,LIMIT+1):
    pi[n]=pi[n-1]+is_prime[n]

def vp(n,p):
    v=0
    while n%p==0:
        n//=p
        v+=1
    return v

prime_product=1
for n in range(1,1001):
    if is_prime[n]:
        prime_product*=n
    check(prime_product<=4**n)
for n in range(1,301):
    B=comb(2*n,n)
    check(B<=4**n and B*(2*n+1)>=4**n)
    check(comb(2*n+1,n)<=4**n)
    M=lcm(*range(1,2*n+1))
    check(M%B==0)
    for p in P:
        if p>2*n:
            break
        q=p
        v=0
        while q<=2*n:
            r=2*n//q-2*(n//q)
            check(r in (0,1))
            v+=r
            q*=p
        check(v==vp(B,p))
        check(p**v<=2*n)
        if p*p>2*n and 3*p>2*n and p<=n:
            check(v==0)

chain=[2,3,5,7,13,23,43,83,163,317,631]
for p in chain:
    check(is_prime[p])
    check(all(p%d for d in P if d<=isqrt(p)))
for p,r in zip(chain,chain[1:]):
    check(r<2*p)
for n in range(2,512):
    check(any(n<p<2*n for p in chain))
# exact logarithmic comparison at n=512 in units of log(2)
check(3*331<2*512)
check(1025<2**11 and 2*512==2**10 and isqrt(2*512)==32)
for n in range(2,10001):
    check(pi[2*n-1]-pi[n]>0)

# Exact Mangoldt/omega/Omega sums, comparing prime exponents of products.
for x in range(1,201):
    fac=Counter()
    for n in range(1,x+1):
        m=n
        for p in P:
            if p*p>m:
                break
            while m%p==0:
                fac[p]+=1
                m//=p
        if m>1:
            fac[m]+=1
    layer=Counter()
    omega=0
    for p in P:
        if p>x:
            break
        omega+=x//p
        q=p
        while q<=x:
            layer[p]+=x//q
            q*=p
    check(fac==layer)
    check(sum(layer.values())>=omega)
    check(sum(layer.values())-omega<=x)
print(f"TL-18: {checks} exact checks PASS")
