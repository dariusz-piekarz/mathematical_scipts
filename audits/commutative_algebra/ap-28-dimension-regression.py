"""Finite exact checks for the coordinate and fibre examples of AP-28."""
from itertools import combinations, product
from math import factorial

checks = 0

def check(condition):
    global checks
    assert condition
    checks += 1

# Coordinate primes of k[X_1,...,X_n]: inclusion corresponds to inclusion
# of variable subsets; saturation inside the coordinate subposet.
for n in range(9):
    subsets = [frozenset(c) for r in range(n+1)
               for c in combinations(range(n), r)]
    for p in subsets:
        for q in subsets:
            if not p <= q:
                continue
            d = len(q-p)
            check((n-len(p))-(n-len(q)) == d)
            # Dynamic count of flags formed by adjoining one variable.
            flags = {p: 1}
            for r in range(len(p)+1, len(q)+1):
                for s in subsets:
                    if len(s)==r and p<=s<=q:
                        flags[s] = sum(flags[s-{i}] for i in s-p)
            check(flags[q] == factorial(d))
            check(len(q) == len(p)+len(q-p))

# Rational point counts over prime fields are concrete checks of the
# presented polynomial fibre equations, not a proof of Krull dimension.
for p in (2,3,5,7,11,13,17,19,23,29,31):
    for t in range(p):
        solutions_tx = [x for x in range(p) if t*x % p == 0]
        solutions_inverse = [y for y in range(p) if (t*y-1) % p == 0]
        check(len(solutions_tx) == (p if t == 0 else 1))
        check(len(solutions_inverse) == (0 if t == 0 else 1))
        solutions = [(x,y) for x,y in product(range(p),repeat=2)
                     if (t*y-1) % p == 0]
        check(len(solutions) == (0 if t == 0 else p))
        for x,y in solutions:
            check(t != 0 and y == pow(t,-1,p))
print(f"{checks} exact finite checks PASS")
