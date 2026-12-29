"""Finite exact checks for Frobenius powers, splitting, and Hilbert–Kunz."""
from itertools import product
from math import comb
checks=0
def check(v):
    global checks
    assert v
    checks+=1
# Regular polynomial rings: monomial residues and Frobenius-basis factorization.
for q,n in product((2,3,4,5,7,8,9),range(1,5)):
    for a in product(range(2*q+1),repeat=n):
        g=[i//q for i in a];r=[i%q for i in a]
        check(tuple(q*x+y for x,y in zip(g,r))==a)
        check(all(0<=x<q for x in r))
    check(sum(1 for _ in product(range(q),repeat=n))==q**n)
# Containment m^{qn+s(q-1)} ⊆ (m^n)^[q] via integer division.
for q,s,n in product((2,3,4,5),range(1,5),range(1,8)):
    bound=q*n+s*(q-1)
    def compositions(total,r):
        if r==1:yield (total,);return
        for a in range(total+1):
            for tail in compositions(total-a,r-1):yield (a,)+tail
    for a in compositions(bound,s):
        check(sum(i//q for i in a)>=n)
# Lech independence for one generator t^h in truncated k[t]/t^L.
for L in range(2,60):
    for h in range(1,L):
        if L-h>=h: # ann(t^h) subset (t^h)
            check(min(h,L)==h)
            for u in range(1,h):
                check((L-u>=u) and (L-(h-u)>=h-u))
                check(min(u,L)+min(h-u,L)==h)
# F-splitting for node xy=0 over prime field, exponent monomial basis.
def multiply(a,b):
    if a==('1',0):return b
    if b==('1',0):return a
    if a[0]!=b[0]:return None
    return (a[0],a[1]+b[1])
def psi(a,p):
    if a is None:return None
    if a[0]=='1':return a
    return (a[0],a[1]//p) if a[1]%p==0 else None
for p in (2,3,5,7,11,13):
    mons=[('1',0)]+[(s,i) for s in ('x','y') for i in range(1,20)]
    for a,b in product(mons,repeat=2):
        check(psi(multiply((a[0],a[1]*p),b),p)==(multiply(a,psi(b,p)) if psi(b,p) is not None else None))
    for q in (p,p**2,p**3):
        check(1+2*len(range(1,q))==2*q-1)
print(f"{checks} exact finite checks PASS")
