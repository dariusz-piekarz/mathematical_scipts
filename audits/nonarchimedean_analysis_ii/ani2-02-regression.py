"""Finite models: exact masses, classes, tree prefixes and affine maps."""
from fractions import Fraction as F
from itertools import product
from math import prod
import random

checks = 0

def check(ok):
    global checks
    assert ok
    checks += 1

def mass(q, n):
    return F(q) ** (-n)

# Model of a finite quotient B_b(0)/B_N(0) with digit sets of size q.
# It verifies nested partitions even for nonprime residue cardinalities,
# without treating Z/qZ as a residue field when q is nonprime.
for q in (2, 3, 4, 5, 7, 9):
    for b in (-3, -1, 0, 2):
        N = b + 4
        words = tuple(product(range(q), repeat=N-b))
        for n in range(b, N+1):
            counts = {}
            for w in words:
                key = w[:n-b]
                counts[key] = counts.get(key, 0) + 1
            check(len(counts) == q ** (n-b))
            for key, count in counts.items():
                check(count == q ** (N-n))
                check(count*mass(q,N) == mass(q,n))
                if n < N:
                    # Excluding the child of the given center.
                    check((count-count//q)*mass(q,N) ==
                          (1-F(1,q))*mass(q,n))
            check(len(counts)*mass(q,n) == mass(q,b))
        for n in range(b,N+1):
            for m in range(n,N+1):
                check(q**(m-n)*mass(q,m)==mass(q,n))
                if m>n:
                    check((q-1)*q**(m-n-1)*mass(q,m) ==
                          mass(q,n)-mass(q,n+1))
        for n in range(b,N+1):
            r=mass(q,n)
            check(sum((mass(q,n+i)-mass(q,n+i+1) for i in range(10)), F(0))
                  == r-mass(q,n+10))
            for t in (r, (r+r/q)/2, r/q):
                # Search exact integer thresholds instead of floating logs.
                idx = min(i for i in range(b-3,N+4) if mass(q,i)<=t)
                idx_open = min(i for i in range(b-3,N+4) if mass(q,i)<t)
                check(mass(q,idx)<=t<mass(q,idx-1))
                check(mass(q,idx_open)<t<=mass(q,idx_open-1))
                check(idx_open-idx == (t==mass(q,idx)))
    for n in range(-12,13):
        for j in range(-12,13):
            check(mass(q,n+j)==mass(q,j)*mass(q,n))

# Exact modular arithmetic in Z_p/p^N. Multiplication by units and
# translation permute each level, preserving nested classes and masses.
rng=random.Random(20261231)
for p in (2,3,5,7):
    N=4
    M=p**N
    for _ in range(250):
        u=rng.randrange(1,M)
        if u%p==0:
            continue
        b=rng.randrange(M)
        n=rng.randrange(N+1)
        a=rng.randrange(M)
        A=set(range(a%(p**n),M,p**n))
        image={(u*x+b)%M for x in A}
        expected=set(range((u*a+b)%(p**n),M,p**n))
        check(image==expected)
        check(len(image)*mass(p,N)==mass(p,n))
        # One application of multiplication by p inside quotient.
        if n<N:
            image2={(p*x)%M for x in A}
            check(image2==set(range((p*a)%(p**(n+1)),M,p**(n+1))))
            check(len(image2)*mass(p,N)==mass(p,n+1))

# All subsets of the eight leaves of the binary tree, and more random
# subsets of larger q-ary trees: maximal selected prefix cover, and
# its finite, disjoint mass agree with the finest common refinement.
for q,N in ((2,3),(3,3),(4,3)):
    words=tuple(product(range(q), repeat=N))
    choices=range(2**len(words)) if q==2 else (
        rng.getrandbits(len(words)) for _ in range(250))
    descendants={w: {v for v in words if v[:len(w)]==w}
                 for d in range(N+1) for w in product(range(q),repeat=d)}
    for mask in choices:
        S={w for i,w in enumerate(words) if mask>>i & 1}
        contained={w for w,D in descendants.items() if D<=S}
        maximal=[w for w in contained if not w or w[:-1] not in contained]
        union=set()
        total=F(0)
        for w in maximal:
            D=descendants[w]
            check(not union & D)
            union|=D
            total+=mass(q,len(w))
        check(union==S)
        check(total==len(S)*mass(q,N))

# Finite prefix restrictions with independent choices of positions.
for q,N in ((2,6),(3,5),(4,5),(5,4)):
    words=tuple(product(range(q),repeat=N))
    for _ in range(160):
        J=[j for j in range(N) if rng.randrange(2)]
        restrictions={j:{r for r in range(q) if rng.randrange(2)}
                      for j in J}
        count=sum(all(w[j] in restrictions[j] for j in J) for w in words)
        prob=F(1)
        for j in J:
            prob*=F(len(restrictions[j]),q)
        check(count*mass(q,N)==prob)
        check(count == q**(N-len(J))*prod(len(restrictions[j]) for j in J))

# Constructive real-mass expansion: choose disjoint siblings, keep one
# residual cylinder; exact partial mass and error.
for q in (2,3,4,5,7,9):
    for den in range(2,30):
        for num in range(1,den):
            target=F(num,den); residual=target; total=F(0)
            for j in range(1,11):
                digit=int(q*residual); residual=q*residual-digit
                check(0<=digit<q and 0<=residual<1)
                total+=digit*mass(q,j)
                check(target-total==residual*mass(q,j))
# Exact examples.
check(F(1,4)+F(1,8)==F(3,8))
check(sum((mass(5,n)-mass(5,n+1) for n in (-2,-1,0)),F(0))==F(124,5))
check(mass(7,-2)*mass(7,3)==mass(7,1))
check(64*mass(4,5)==F(1,16))
for q in (2,3,4,5):
    for s in range(1,q):
        for N in range(1,9):
            check(s**N*mass(q,N)==F(s,q)**N)

print(f"ANI2-02: {checks} exact checks PASS")
