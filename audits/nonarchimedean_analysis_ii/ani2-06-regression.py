"""Finite exact regressions for ANI2-06 (not proofs of infinite limits)."""
from fractions import Fraction as F
from random import Random

checks = 0

def check(condition):
    global checks
    assert condition
    checks += 1

def average(values, branching, depth, level):
    width = branching ** (depth - level)
    result = []
    for i in range(0, len(values), width):
        value = sum(values[i:i+width], F(0)) / width
        result.extend([value] * width)
    return result

def moment(values, r):
    return sum((abs(x)**r for x in values), F(0)) / len(values)

rng = Random(606)
for q, depth in ((2, 5), (3, 4), (4, 3), (5, 3), (8, 2), (9, 2)):
    size = q**depth
    for _ in range(20):
        f = [F(rng.randrange(-17, 18), rng.randrange(1, 8))
             for i in range(size)]
        g = [F(rng.randrange(-9, 10), rng.randrange(1, 8))
             for i in range(size)]
        a = [average(f, q, depth, level) for level in range(depth+1)]
        for n in range(depth+1):
            width = q**(depth-n)
            check(len(a[n]) == size)
            check(sum(a[n]) == sum(f))
            for i in range(0, size, width):
                check(len(set(a[n][i:i+width])) == 1)
                check(sum(a[n][i:i+width]) == sum(f[i:i+width]))
            for r in (1, 2, 3):
                check(moment(a[n], r) <= moment(f, r))
            check(max(map(abs, a[n])) <= max(map(abs, f)))
            b = average(g, q, depth, n)
            check(sum((x-y)*z for x,y,z in zip(f,a[n],b)) == 0)
            check(moment(f,2) == moment(a[n],2) +
                  moment([x-y for x,y in zip(f,a[n])],2))
            check(average(a[n],q,depth,n) == a[n])
            check(average([x+y for x,y in zip(f,g)],q,depth,n)
                  == [x+y for x,y in zip(a[n],b)])
            for m in range(depth+1):
                check(average(a[n],q,depth,m) == a[min(n,m)])
                check(average(a[m],q,depth,n) == a[min(n,m)])
            for i in range(size):
                # exact finite differentiation bound for each atom and c
                c = F((i % 5)-2)
                lo = (i // width) * width
                ys = f[lo:lo+width]
                check(sum(abs(y-f[i]) for y in ys)/width
                      <= sum(abs(y-c) for y in ys)/width + abs(c-f[i]))
            if n == depth:
                check(a[n] == f)

# Digit example: the finest atoms are ordered by the first then second digit.
digits = [F(2*a+b) for a in range(3) for b in range(3)]
check(average(digits,3,2,0) == [F(3)]*9)
check(average(digits,3,2,1) == [F(2*a+1) for a in range(3) for b in range(3)])
check(average(digits,3,2,2) == digits)

# Alternating shells: exact rational geometric tail, plus L^r errors.
for Q in (2,3,4,5,7,8,9,16,25,27,64):
    for n in range(20):
        N=n+12
        shell=lambda j: (1-F(1,Q))*F(1,Q**j)
        first=N+(N%2)
        tail=F(1,Q**first)*(1-F(1,Q))/(1-F(1,Q**2))
        mass=sum((shell(j) for j in range(n,N) if j%2==0),F(0))+tail
        c=mass*Q**n
        check(c == (F(Q,Q+1) if n%2==0 else F(1,Q+1)))
        check(max(c,1-c) == F(Q,Q+1))
        check(mass > 0 and F(1,Q**n)-mass > 0)
        for r in (1,2,3,4):
            observed=mass*(1-c)**r+(F(1,Q**n)-mass)*c**r
            check(observed == F(1,Q**n)*(c*(1-c)**r+(1-c)*c**r))
    for n in range(-10,1):
        mass=F(Q)**(-n)
        c=F(Q)**n
        check(mass*c == 1)
        for r in (2,3,4):
            check(mass*c**r == F(Q)**(n*(r-1)))
# Exact L1 limit for compactly supported signed functions: the
# coarse average is constant on one encompassing ball.
for Q in (2,3,4,5,7,9):
    for n in range(-10,1):
        for a,b in ((1,-1),(2,-3),(-7,1),(3,3),(0,0)):
            integral=F(a+b,Q)
            avg=F(Q)**n*integral
            check(abs(avg)*F(Q)**(-n)==abs(integral))
print(f"{checks} exact finite-model checks PASS")
