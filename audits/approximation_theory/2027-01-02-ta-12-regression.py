"""Finite exact dyadic, multiplier and lacunary checks for TA-12."""
from fractions import Fraction as F
from itertools import product
n=0
def check(b):
    global n
    assert b
    n+=1
def v(d,k):
    k=abs(k)
    return 2*max(F(0),1-F(k,2*d))-max(F(0),1-F(k,d))
for j in range(1,8):
    for k in range(-2**(j+2),2**(j+2)+1):
        m=v(2**j,k)-v(2**(j-1),k)
        check(0<=m<=1)
        if abs(k)<=2**(j-1) or abs(k)>=2**(j+1):
            check(m==0)
        check(v(1,k)+sum(v(2**i,k)-v(2**(i-1),k) for i in range(1,j+1))==v(2**j,k))
# Finite forward/backward geometric convolution: l1, linfty, squared l2.
for a in product(range(3), repeat=5):
    for gamma in range(1,4):
        w=F(1,2**gamma)
        b=[sum(w**(j-k)*a[k] for k in range(j+1)) for j in range(len(a))]
        c=[sum(w**(k-j)*a[k] for k in range(j,len(a))) for j in range(len(a))]
        C=1/(1-w)
        for z in [b,c]:
            check(sum(z)<=C*sum(a))
            check(max(z)<=C*max(a))
            check(sum(x*x for x in z)<=C*C*sum(x*x for x in a))
# Exact finite tail energies and dyadic rate for lacunary series.
for s in range(1,5):
    for beta in range(-2,4):
        a=[F(1,2**(j*s))*F(j+1)**(-beta) for j in range(1,40)]
        for m in range(0,32):
            en=sum(x*x for x in a[m:])/2
            check(en>=a[m]**2/2)
            check(en>=0)
            if m:
                check(en<=sum(x*x for x in a[m-1:])/2)
            # Derivative scales at order s exactly.
            j=m+1
            check(a[m]*2**(j*s)==F(j+1)**(-beta))
print(f"TA-12: {n} exact assertions PASS")
