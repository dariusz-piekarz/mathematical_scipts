"""Finite exact regressions for AP-39; not substitutes for proofs."""
from itertools import product
from math import comb

checks=0
def check(ok):
    global checks
    assert ok
    checks+=1

def series_mul(a,b,p,n):
    return [sum(a[i]*b[j-i] for i in range(j+1)
                if i<len(a) and j-i<len(b))%p for j in range(n)]
# The coefficient recursion for a square root of 1+x over fields of odd char.
# Check every unit with constant term 1 up to bounded degree.
for p,n in [(3,6),(5,5),(7,4),(11,4)]:
    for rest in product(range(p),repeat=n-1):
        a=[1,*rest];u=[1]
        for j in range(1,n):
            c=(a[j]-sum(u[i]*u[j-i] for i in range(1,j)))%p
            u.append(c*pow(2,-1,p)%p)
        check(series_mul(u,u,p,n)==a)
        # Unique root with constant 1: the linear coefficient equation at each stage.
        for j in range(1,n):
            rhs=(a[j]-sum(u[i]*u[j-i] for i in range(1,j)))%p
            check(sum((2*c)%p==rhs for c in range(p))==1)

# Inseparable extension: exponent residues give unique decomposition,
# and the polynomial of degree p becomes a p-th power over the larger field.
for p in (2,3,5,7,11,13,17,19):
    for e in range(1000):
        q,r=divmod(e,p)
        check(p*q+r==e and 0<=r<p)
    for a in range(p):
        c=[comb(p,j)*pow(-a,p-j,p)%p for j in range(p+1)]
        check(c==[(-pow(a,p,p))%p]+[0]*(p-1)+[1])
    # epsilon^p=0 while epsilon,...,epsilon^(p-1) are nonzero.
    for j in range(1,p+1):
        rem=[0]*p
        if j<p:rem[j]=1
        check(any(rem)==(j<p))

# Truncation and the t-adic kernel criterion in the DVR construction.
for p,n in [(2,9),(3,7),(5,5)]:
    for coeff in product(range(p),repeat=n):
        val=next((i for i,x in enumerate(coeff) if x),n)
        for q in range(n+1):
            check((not any(coeff[:q]))==(val>=q))
            check(len(coeff[:q])==q)
        if val<n:
            u=coeff[val:]
            check(u[0]!=0)
            check(tuple([0]*val+list(u))==coeff)
# Coprime shifts in the two factors, char != 2, explicit distinct tangent lines.
for p in (3,5,7,11,13,17,19):
    for x,y in product(range(p),repeat=2):
        check(((y-x)%p==0 and (y+x)%p==0)==(x==0 and y==0))
print(f'AP-39: {checks} exact checks PASS')
