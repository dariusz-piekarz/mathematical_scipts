from math import isqrt, prod

checks=0

def check(condition):
    global checks
    assert condition
    checks+=1

PRIMES=[p for p in range(3,350,2) if all(p%d for d in range(2,isqrt(p)+1))]
Q={p:{x*x%p for x in range(1,p)} for p in PRIMES}

def chi(a,p):
    return 0 if a%p==0 else (1 if a%p in Q[p] else -1)

def signed_residue_count(a,p):
    return sum(a*j%p>p//2 for j in range(1,(p+1)//2))

def permutation_sign(a,p):
    seen=set()
    cycles=0
    for x in range(p):
        if x not in seen:
            cycles+=1
            while x not in seen:
                seen.add(x)
                x=a*x%p
    return (-1)**(p-cycles)

def factor(n):
    k=2
    while k*k<=n:
        v=0
        while n%k==0:
            n//=k
            v+=1
        if v:
            yield k,v
        k+=1
    if n>1:
        yield n,1

for p in PRIMES:
    for a in range(-2*p,2*p+1):
        if a%p:
            n=signed_residue_count(a,p)
            check(chi(a,p)==(-1)**n)
            if a%2:
                check(n%2==sum(a*j//p for j in range(1,(p+1)//2))%2)
            if 0<a<p:
                check(chi(a,p)==permutation_sign(a,p))
    check(chi(2,p)==(-1)**((p*p-1)//8))
    check(chi(-2,p)==(1 if p%8 in (1,3) else -1))
    if p!=3:
        check(chi(3,p)==(1 if p%12 in (1,11) else -1))
    if p!=5:
        check(chi(5,p)==(1 if p%5 in (1,4) else -1))
    for q in PRIMES:
        if p==q:
            continue
        m,n=(p-1)//2,(q-1)//2
        check(sum(q*i//p for i in range(1,m+1))+sum(p*j//q for j in range(1,n+1))==m*n)
        check(chi(p,q)*chi(q,p)==(-1)**(m*n))
for a in range(-200,201):
    if not a:
        continue
    fs=list(factor(abs(a)))
    M=8*prod(l for l,e in fs if l!=2 and e%2)
    classes={}
    for p in PRIMES:
        if a%p==0:
            check(chi(a,p)==0)
            continue
        r=chi(-1 if a<0 else 1,p)
        for l,e in fs:
            if l==2:
                r*=chi(2,p)**e
            elif e%2:
                r*=(-1)**(((l-1)//2)*((p-1)//2))*chi(p,l)
        check(r==chi(a,p))
        check(classes.setdefault(p%M,r)==r)
check(chi(19,43)==-1)
check(chi(-42,73)==-1)
print(f"TL-11: {checks} exact checks PASS")
