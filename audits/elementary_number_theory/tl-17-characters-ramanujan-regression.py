from math import gcd,lcm,prod
from itertools import product
from collections import Counter
from functools import lru_cache

checks=0

def check(condition):
    global checks
    assert condition
    checks+=1

@lru_cache(maxsize=None)
def divs(n):
    return tuple(d for d in range(1,n+1) if n%d==0)

@lru_cache(maxsize=None)
def factor(n):
    k=2
    out=[]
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

def mu(n):
    fs=factor(n)
    return 0 if any(e>=2 for _,e in fs) else (-1)**len(fs)

@lru_cache(maxsize=None)
def units(q):
    return tuple(a for a in range(q) if gcd(a,q)==1)

def phi(q):
    return len(units(q))

def divide(A,B):
    A=list(A)
    C=[0]*(len(A)-len(B)+1)
    for i in range(len(C)-1,-1,-1):
        C[i]=A[i+len(B)-1]
        for j,c in enumerate(B):
            A[i+j]-=C[i]*c
    assert not any(A)
    return C

@lru_cache(maxsize=None)
def cyclo(n):
    # x^n-1 = product_{d|n} Phi_d(x), exact monic division
    A=[-1]+[0]*(n-1)+[1]
    for d in divs(n):
        if d<n:
            A=divide(A,cyclo(d))
    return tuple(A)

@lru_cache(maxsize=None)
def root_remainder(n,exponents):
    # Sum of roots of unity represented in Q[X]/Phi_n.
    A=[0]*n
    for e in exponents:
        A[e%n]+=1
    B=cyclo(n)
    for i in range(len(A)-len(B),-1,-1):
        c=A[i+len(B)-1]
        for j,b in enumerate(B):
            A[i+j]-=c*b
    return tuple(A[:len(B)-1])

def root_value(n,es):
    r=root_remainder(n,tuple(sorted(e%n for e in es)))
    assert not any(r[1:]),(n,es,r)
    return r[0]

def coords(q):
    orders=[]
    local=[]
    for p,e in factor(q):
        m=p**e
        if p==2 and e>=3:
            orders.extend([2,2**(e-2)])
            local.append((m,{((-1)**s*pow(5,t,m))%m:(s,t)
                             for s in range(2) for t in range(2**(e-2))}))
        else:
            N=phi(m)
            g=next(g for g in units(m) if len({pow(g,t,m) for t in range(N)})==N)
            orders.append(N)
            local.append((m,{pow(g,t,m):(t,) for t in range(N)}))
    table={a:tuple(v for m,T in local for v in T[a%m]) for a in units(q)}
    return orders,table

for q in range(1,43):
    U=units(q)
    orders,C=coords(q)
    L=lcm(*orders) if orders else 1
    chars=[{a:sum(j*t*(L//N) for j,t,N in zip(js,C[a],orders))%L for a in U}
           for js in product(*(range(N) for N in orders))]
    check(len(chars)==phi(q))
    check(len({tuple(c[a] for a in U) for c in chars})==phi(q))
    primitive_count=0
    for c in chars:
        check(c[1%q]==0)
        check(root_value(L,list(c.values()))==(phi(q) if all(v==0 for v in c.values()) else 0))
        for a in U:
            for b in U:
                check(c[a*b%q]==(c[a]+c[b])%L)
        feasible=[d for d in divs(q) if all(c[a]==0 for a in U if a%d==1%d)]
        conductor=min(feasible)
        check(feasible==[d for d in divs(q) if d%conductor==0])
        primitive_count+=conductor==q
    check(primitive_count==sum(mu(q//d)*phi(d) for d in divs(q)))
    for c in chars:
        for h in chars:
            check(root_value(L,[c[a]-h[a] for a in U])==(phi(q) if c==h else 0))
    for a in U:
        for b in U:
            check(root_value(L,[c[a]-c[b] for c in chars])==(phi(q) if a==b else 0))

def ram(q,n):
    return sum(d*mu(q//d) for d in divs(gcd(q,n)))

for q in range(1,61):
    for n in range(-q,q+1):
        c=ram(q,n)
        check(c==root_value(q,[a*n for a in units(q)]))
        g=gcd(q,n)
        check(c*phi(q//g)==mu(q//g)*phi(q))
        check(sum(ram(d,n) for d in divs(q))==(q if n%q==0 else 0))
        if len(factor(q))==1:
            p,e=factor(q)[0]
            check(c==(p**(e-1)*(p-1) if n%q==0 else -p**(e-1) if n%(p**(e-1))==0 else 0))
for q in range(1,21):
    for r in range(1,21):
        m=lcm(q,r)
        check(sum(ram(q,n)*ram(r,n) for n in range(m))==(m*phi(q) if q==r else 0))
        if gcd(q,r)==1:
            for n in range(-20,21):
                check(ram(q*r,n)==ram(q,n)*ram(r,n))
check(ram(12,6)==-4)
print(f"TL-17: {checks} exact checks PASS")
