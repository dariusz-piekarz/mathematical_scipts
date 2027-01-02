"""Finite exact regressions for ANI2-09 (finite pairings, annihilators and masses)."""
from fractions import Fraction as F
from collections import Counter
from itertools import product
from random import Random

checks=0
def check(cond):
    global checks
    assert cond
    checks+=1

# In the p-adic model of B_n/B_m, a parameter in B_(c-m)/B_(c-n)
# is recorded modulo p^(m-n), and phases are a*x/p^(m-n).
for p,max_depth in [(2,5),(3,4),(5,3),(7,2),(11,2)]:
    for depth in range(max_depth+1):
        N=p**depth
        signatures=set()
        for a in range(N):
            row=tuple(a*x%N for x in range(N))
            check(len(row)==N)
            check(row[0]==0)
            signatures.add(row)
            from math import gcd
            g=gcd(a,N)
            hist=Counter(row)
            check(hist=={k:g for k in range(0,N,g)})
            # For a nontrivial row the roots of unity of order N/g
            # occur with equal multiplicity, so the exact sum is zero.
            check((len(hist)==1)==(a==0))
            for x in range(N):
                check(row[x]==x*a%N)
                check((row[x]-row[0])%N==row[x])
        check(len(signatures)==N)
        for a in range(N):
            for b in range(N):
                check(((a-b)%N==0)==(a==b))
    # Compatible inverse system: reducing parameter mod p^k
    # retains the character on the smaller quotient.
    for depth in range(1,max_depth+1):
        N=p**depth
        for a in range(N):
            for x in range(N//p):
                check((a*(p*x))%N==p*((a%(N//p))*x%(N//p)))

# Positive characteristic: residue pairing over F_p((t)),
# after shifting indices, coefficient of t^-1 is opposite digit pairing.
for p,depth in [(2,5),(3,3),(5,2)]:
    vectors=list(product(range(p),repeat=depth))
    signatures=set()
    for a in vectors:
        row=tuple(sum(a[i]*x[depth-1-i] for i in range(depth))%p for x in vectors)
        signatures.add(row)
        hist=Counter(row)
        if all(z==0 for z in a):
            check(hist=={0:len(vectors)})
        else:
            check(hist=={k:len(vectors)//p for k in range(p)})
        for i in range(depth):
            e=tuple(1 if j==i else 0 for j in range(depth))
            check(sum(a[j]*e[depth-1-j] for j in range(depth))%p==a[depth-1-i])
    check(len(signatures)==len(vectors))

# F4 trace pairing using F2[w]/(w^2+w+1).
def mul4(a,b):
    v=0
    if b&1:v^=a
    if b&2:
        t=a<<1
        if t&4:t^=7
        v^=t
    return v
def tr4(a):return a^mul4(a,a)
for depth in range(1,4):
    vectors=list(product(range(4),repeat=depth))
    rows=set()
    for a in vectors:
        phases=[]
        for x in vectors:
            phase=0
            for i in range(depth):phase^=tr4(mul4(a[i],x[depth-1-i]))
            check(phase in (0,1))
            phases.append(phase)
        hist=Counter(phases)
        if not any(a):check(hist=={0:len(vectors)})
        else:check(hist=={0:len(vectors)//2,1:len(vectors)//2})
        rows.add(tuple(phases))
    check(len(rows)==len(vectors))

# Integer matrix transpose pairing modulo p^k.
rng=Random(909)
for p in (2,3,5,7,11):
    for k in range(1,4):
        N=p**k
        for _ in range(250):
            A=[[rng.randrange(N) for j in range(2)] for i in range(2)]
            a=[rng.randrange(N) for i in range(2)]
            x=[rng.randrange(N) for i in range(2)]
            Ax=[sum(A[i][j]*x[j] for j in range(2)) for i in range(2)]
            At_a=[sum(A[i][j]*a[i] for i in range(2)) for j in range(2)]
            check(sum(a[i]*Ax[i] for i in range(2))%N==sum(At_a[j]*x[j] for j in range(2))%N)

# Symbolic exponents for rational masses and square-root Haar scaling.
for q in (2,3,4,5,8,9,16,25):
    for c in range(-10,11):
        for d in range(1,5):
            for j in range(25):
                ns=[rng.randrange(-12,13) for i in range(d)]
                dual=[c-n for n in ns]
                check([c-n for n in dual]==ns)
                mass=F(q)**(-sum(ns));dualmass=F(q)**(-sum(dual))
                check(mass*dualmass==F(q)**(-c*d))
                # scale^2=q^(cd), no floating square-root needed
                check(F(q)**(c*d)*mass*dualmass==1)
                # scaling psi by a with v(a)=j changes square of factor by q^(-jd)
                check(F(q)**((c-j)*d)==F(q)**(c*d)*F(q)**(-j*d))
# Finite subgroup pairing, including non-free subgroups of (Z/p^k)^2.
for N in (2,3,4,5,8,9,16):
    V=list(product(range(N),repeat=2))
    for _ in range(50):
        u,v=(rng.choice(V) for _ in range(2))
        H={((i*u[0]+j*v[0])%N,(i*u[1]+j*v[1])%N) for i in range(N) for j in range(N)}
        Ann={a for a in V if all(sum(x*y for x,y in zip(a,b))%N==0 for b in (u,v))}
        check(len(H)*len(Ann)==N*N)
        Ann2={a for a in V if all(sum(x*y for x,y in zip(a,b))%N==0 for b in Ann)}
        check(Ann2==H)
print(f"{checks} exact finite-model checks PASS")
