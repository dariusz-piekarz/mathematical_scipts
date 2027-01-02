"""Finite exact checks; not substitutes for proofs of analytic comparisons."""
from itertools import product
from math import gcd

checks = 0

def check(condition):
    global checks
    assert condition
    checks += 1

# Every finite truncation of the difference map is onto, independently
# of the rank or surjectivity of the transition homomorphisms.
for n in range(2, 8):
    for u in product(range(n), repeat=3):
        for b in product(range(n), repeat=3):
            a = [0]*4
            for i in range(2, -1, -1):
                a[i] = (b[i] + u[i]*a[i+1]) % n
            check(all((a[i]-u[i]*a[i+1])%n==b[i] for i in range(3)))
# Cyclic fundamental group and translations of a finite abelian torsor.
# Hom(Z/r,Z/n) is exactly n-torsor actions whose generator
# is translation by an element annihilated by r.
for n in range(2, 35):
    for r in range(1, 41):
        shifts = [c for c in range(n) if (r*c)%n==0]
        check(len(shifts)==gcd(r,n))
        for c in shifts:
            for s in range(n):
                check((s+r*c)%n==s)
                check(((s+c)%n-s)%n==c)
# Telescoping and recovery in the integral difference equation.
for ell in (2,3,5,7,11):
    for N in range(1, 5):
        for a in product(range(-2,3), repeat=N+1):
            b = [a[i]-ell*a[i+1] for i in range(N)]
            k = a[0]
            check(sum(ell**i*b[i] for i in range(N))==k-ell**N*a[N])
            for m in range(N+1):
                numerator=k-sum(ell**i*b[i] for i in range(m))
                check(numerator % ell**m == 0)
                check(numerator//ell**m == a[m])
# A finite model for the connecting morphism of complexes:
# C' = k in degree 1, C'' = k in degree 0,
# C = k --t--> k. The connecting homomorphism is multiplication by t.
for p in (2,3,5,7,11,13,17,19):
    for t in range(p):
        cocycles={x for x in range(p) if t*x%p==0}
        delta_image={t*x%p for x in range(p)}
        # Enumerate kernel classes via fibres of the differential.
        zero_fibre={x for x in range(p) if (x,0) in {(v,t*v%p) for v in range(p)}}
        check(cocycles==zero_fibre)
        check(len(cocycles)==(p if t==0 else 1))
        check(len(cocycles)*len(delta_image)==p)
        for x,y in product(range(p),repeat=2):
            check(t*(x+y)%p == (t*x+t*y)%p)
        # Exactness at H^1(C'): kernel of projection to coker(t).
        check(delta_image=={x for x in range(p) if any((x-t*y)%p==0 for y in range(p))})
# Transition compatibility for powers under reduction of finite rings.
for ell in (2,3,5,7):
    for m in range(1,5):
        modulus=ell**m
        for a in range(modulus):
            for d in (0,1,2,3):
                check(pow(a,d,modulus)%ell**(m-1)==pow(a,d,ell**(m-1)))
# Exactness of finite products of surjective maps and the kernel
# of their coordinatewise reduction in cyclic modules.
for p,m,n in product((2,3,5,7),range(1,5),range(1,4)):
    a=p**m;b=p**(m-1)
    check({x%b for x in range(a)}==set(range(b)))
    check(sum(1 for x in range(a) if x%b==0)==p)
    check(p**n*a**0*b**n==a**n)
# Finite set cover: compatible local maps descend uniquely via the
# equalizer condition on the overlaps (toy model for point pushforward).
for n in range(1,6):
    allowed=tuple(range(n))
    cells=[tuple(range(0,n,2)),tuple(range(1,n,2)),allowed]
    for f in product(range(2),repeat=n):
        restrictions=[{i:f[i] for i in c} for c in cells]
        glued={}
        for d in restrictions:
            for i,v in d.items():
                check(i not in glued or glued[i]==v)
                glued[i]=v
        check(tuple(glued[i] for i in allowed)==f)
print(checks, "exact assertions PASS")
