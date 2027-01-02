"""Finite models of the opening/lifting estimates; not Baire or completeness proofs."""
from fractions import Fraction as Q
from itertools import product

count=0
def check(cond):
    global count
    assert cond
    count+=1

def a3(x):
    x=Q(x)
    if not x:return Q(0)
    n,d=abs(x.numerator),x.denominator;e=0
    while n%3==0:n//=3;e+=1
    while d%3==0:d//=3;e-=1
    return Q(3)**(-e)

# Nested correction in finite 3-adic rings; residual loses one more digit at each stage.
for N in range(1,8):
    modulus=3**N
    for target in range(modulus):
        residual=target; s=0
        for n in range(N):
            check(residual%3**n==0)
            digit=(residual//3**n)%3
            lift=digit*3**n
            check(a3(lift)<=Q(1,3)**n)
            s+=lift
            residual=(residual-lift)%modulus
            check(residual%3**(n+1)==0)
            check((s+residual-target)%modulus==0)
        check(residual==0 and s==target)

# Quantitative scalar level in the lifting proof: rho*r <= rho^n*y < r.
for y,r in product((Q(i,3**j) for i in range(1,13) for j in range(0,5)),(Q(1,7),Q(1),Q(6),Q(9,2))):
    level=a3(y)
    n=min(j for j in range(-30,31) if Q(1,3)**j*level<r)
    check(r/3<=Q(1,3)**n*level<r)
    check(Q(1,3)**(-n)<=3*level/r)

# Weighted versus ordinary sup on truncations; nonopen identity.
for n in range(1,55):
    check(a3(1)==1 and Q(1,3)**n<1)
    for m in range(n+1,n+10):
        check(max(Q(1,3)**k for k in range(n+1,m+1))==Q(1,3)**(n+1))
        # graph norm model with ell(z_n)=ell(z_m)=1
        check(max(a3(Q(3)**n),a3(Q(3)**m),a3(1-1))==Q(1,3)**n)
    check(max(a3(Q(3)**n),a3(1))==1)
    check(a3(Q(3)**n*Q(1,3)**n)==1)

# Quotient by the diagonal in each of finitely many coordinates,
# lifting successively finer seminorm neighbourhoods.
for n in range(1,7):
    for change in product((0,1,2),repeat=n):
        u=tuple(Q(3)**n*c for c in change)
        v=tuple(Q(0) for _ in change)
        check(tuple(a-b for a,b in zip(u,v))==u)
        check(max(map(a3,u),default=Q(0))<=Q(1,3)**n)
        for k in range(1,n+1):
            check(max(map(a3,u[:k]),default=Q(0))<=Q(1,3)**k)
print(f"ANI3-07: {count} exact assertions PASS")
