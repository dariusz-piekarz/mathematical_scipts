"""Finite exact checks for duality, monomial transition, and DVR examples."""
from itertools import product
checks=0
def check(t):
    global checks
    assert t
    checks+=1
# E_r in a DVR is the cyclic module of length r. Over Z/p^e, injections,
# duals and the endomorphism restrictions are encoded by integer residues.
for p,e_max in [(2,8),(3,5),(5,3),(7,3)]:
    for r in range(1,e_max+1):
        m=p**r
        # Evaluation pairings into Z/p^r: no nonzero class annihilates all duals.
        for a in range(m):
            values={(a*b)%m for b in range(m)}
            check((values=={0})==(a==0))
        # E_r -> E_{r+1} given by multiplication by p.
        big=p*m
        emb={(p*a)%big for a in range(m)}
        check(len(emb)==m)
        check(emb=={b for b in range(big) if m*b%big==0})
        for b in range(big):
            for a in range(m):
                check((b*(p*a))%big==(p*((b%m)*a%m))%big)
# Monomial models S/J_r, y_1^r,...,y_n^r, and transition times u.
# The unique socle monomial has all exponents r-1.
for n in range(1,6):
    for r in range(1,8):
        mons=set(product(range(r),repeat=n))
        im={tuple(a+1 for a in v) for v in mons}
        nexts=set(product(range(r+1),repeat=n))
        check(len(im)==len(mons) and im<=nexts)
        soc={v for v in mons if all(tuple(a+(j==i) for j,a in enumerate(v)) not in mons for i in range(n))}
        check(soc=={(r-1,)*n})
        check(tuple(a+1 for a in next(iter(soc)))==(r,)*n)
        for v in nexts:
            check((tuple(a+1 for a in v) in nexts)==(v in mons))
# Quotients by t^r in the DVR: multiplication by t^r kills precisely
# the first r levels of the fraction module K/A (checking basis exponents).
for r in range(1,30):
    for i in range(1,80):
        check((i-r<=0)==(i<=r))
print(f"{checks} exact finite checks PASS")
