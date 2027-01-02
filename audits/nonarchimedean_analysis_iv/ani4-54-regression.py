"""Finite exact exponent/support regressions for Hahn and Puiseux geometry."""
from fractions import Fraction as Q
from itertools import product
from math import gcd

count=0
def check(c):
    global count
    assert c
    count+=1
def add(f,g,p=None):
    out=f.copy()
    for e,a in g.items():
        out[e]=out.get(e,0)+a
    if p:
        out={e:a%p for e,a in out.items()}
    return {e:a for e,a in out.items() if a}
def neg(f):
    return {e:-a for e,a in f.items()}
def v(f):
    return min(f) if f else None
def restrict(f,b):
    return {e:a for e,a in f.items() if e<b}
def geq_infty(x,y):
    return x is None or x>=y

# Nested balls with thresholds approaching 1, and forced supports.
q=[1-Q(1,2**n) for n in range(1,61)]
centres=[{e:1 for e in q[:n]} for n in range(61)]
for n in range(1,59):
    check(v(add(centres[n+1],neg(centres[n])))==q[n])
    check(q[n+1]>q[n])
    for m in range(n,61):
        diff=add(centres[m],neg(centres[n]))
        check(geq_infty(v(diff),q[n]))
        check(restrict(centres[m],q[n])==centres[n])
        for e in centres[n]:
            check(e<q[n]<1)
# Gauss linear factor values: any finite polynomial Laurent centre
# outside some finite nested ball sees a stabilized value.
for mask in range(64):
    b={q[i]:1 for i in range(6) if mask>>i & 1}
    for extra in ({}, {Q(-1):1}, {Q(1):1}, {Q(4):1}):
        f=add(b,extra)
        n=next(n for n in range(1,9)
               if v(add(f,neg(centres[n]))) is not None
               and v(add(f,neg(centres[n])))<q[n])
        value=v(add(f,neg(centres[n])))
        for m in range(n,30):
            check(v(add(f,neg(centres[m])))==value)
            check(min(value,1)==value)
# Artin-Schreier formal p-th powers telescope on truncations,
# exact modulo p coefficients; infinite limit is coefficientwise, not norm.
for p in (2,3,5,7,11,13,17):
    for n in range(1,61):
        h={-Q(1,p**j):1 for j in range(1,n+1)}
        hp={e*p:a for e,a in h.items()}
        check(add(hp,neg(h),p)=={Q(-1):1,-Q(1,p**n):p-1})
        check(all(e<0 for e in h) and len(h)==n)
# Symbolic irrational radii weight alpha=sqrt(2).  The relation
# a+b*sqrt(2)=0 has no rational solution with b != 0.
for d in range(1,15):
    for a,b in product(range(-20,21),repeat=2):
        if b:
            check(Q(a,d)**2!=2*b*b)
# Equal weighted rational radii can be rescaled to coefficient valuation.
for den in range(1,12):
    for num in range(-10,11):
        alpha=Q(num,den)
        for n in range(-10,11):
            a=Q(-n*num,den)
            check(a+n*alpha==0)
# Entire preimage disk: any perturbation of valuation >= 1 leaves
# the distance to every finite centre outside a nested ball unchanged.
for mask in range(64):
    b={q[i]:1 for i in range(6) if mask>>i & 1}
    n=next(n for n in range(1,9)
           if v(add(b,neg(centres[n]))) is not None
           and v(add(b,neg(centres[n])))<q[n])
    val=v(add(b,neg(centres[n])))
    for j in range(10,21):
        for e in (Q(1),Q(3,2),Q(2)):
            z=add(centres[j],{e:1})
            check(v(add(z,neg(b)))==val)
# Symbolic weights in Q + Z alpha_1 + Z alpha_2, independent modulo Q.
for a,b,c,d in product(range(-4,5),repeat=4):
    v1=(Q(a,5),b,c);v2=(Q(d,5),b,c)
    check((v1==v2)==(a==d))
    for j in range(-2,3):
        check(((Q(a,5),b+j,c)==v1)==(j==0))
print(count,"exact assertions PASS")
