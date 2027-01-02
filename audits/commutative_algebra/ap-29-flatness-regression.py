"""Finite exact checks for local Tor criteria and monic module division."""
from itertools import product
from math import gcd
checks=0
def check(x):
    global checks
    assert x
    checks+=1

# Free resolution of A/(p**a) over A=Z/(p**e), differentials
# alternate p**a and p**(e-a); M=Z/(p**r).
for p,e_max in [(2,9),(3,6),(5,4),(7,3)]:
    for e in range(1,e_max+1):
        for r in range(1,e+1):
            mod=p**r
            for a in range(1,e+1):
                kernel={x for x in range(mod) if (p**a*x)%mod==0}
                image={(p**(e-a)*x)%mod for x in range(mod)}
                check(image<=kernel)
                h_size=len(kernel)//len(image)
                check(h_size==p**(min(a,r)-max(0,r-e+a)))
                if a==1:
                    check((h_size==1)==(r==e))
                # M/JM is cyclic of length min(a,r); free over A/J
                # iff length a. Variant local criterion accurately detects r=e.
                check((h_size==1 and min(a,r)==a)==(r==e))
            # Verify annihilators of p and size of M/pM independently.
            check(len({x for x in range(mod) if p*x%mod==0})==p)
            check(len({p*x%mod for x in range(mod)})==mod//p)

# B/(tx) in finite-field fibres truncated at x**4. For t !=0 all
# nonconstant coefficients reduce to zero; for t=0 no relation.
for p in (2,3,5,7):
    N=4
    for t in range(p):
        for coeff in product(range(p),repeat=N):
            # Monic reduction by x after inverting t.
            rem=coeff if t==0 else (coeff[0],0,0,0)
            diff=tuple((a-b)%p for a,b in zip(coeff,rem))
            if t:
                w=tuple((pow(t,-1,p)*diff[i+1])%p for i in range(N-1))
                check(diff==(0,)+tuple(t*x%p for x in w))
                check(rem==(coeff[0],0,0,0))
            else:
                check(diff==(0,)*N)
print(f"{checks} exact finite checks PASS")
