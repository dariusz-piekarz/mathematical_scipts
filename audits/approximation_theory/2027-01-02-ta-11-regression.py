"""Finite exact checks supplementary to the proofs in TA-11."""
from fractions import Fraction as F
from math import comb, factorial
n=0
def check(b):
    global n
    assert b
    n+=1
# Exact circle parametrization, admissibility and all stencil points.
for qn in range(1,21):
    for qd in range(1,21):
        q=F(qn,qd)
        x=(1-q*q)/(1+q*q)
        phi=2*q/(1+q*q)
        check(x*x+phi*phi==1)
        for k in range(1,11):
            a=F(k,10)*(1-abs(x))/phi
            check(a*a*(1+abs(x))<=1-abs(x))
            for j in range(-10,11):
                u=F(j,10)
                v=u*a*phi
                y=x+v
                check(abs(y)<=1)
                check(F(1,2)<=1-u*a*x/phi<=F(3,2))
                check(1-y*y>=phi*phi*(1-abs(u)))
# Difference cancellation and exact leading coefficient.
for r in range(1,9):
    for k in range(r+1):
        for x in [F(j,7) for j in range(-7,8)]:
            for s in [F(j,25) for j in range(1,7)]:
                z=sum((-1)**(r-j)*comb(r,j)*(x+(j-F(r,2))*s)**k for j in range(r+1))
                check(z==(factorial(r)*s**r if k==r else 0))
# Polynomial gluing function: endpoints and derivatives of order 1..r.
for r in range(1,10):
    c=[F(0)]*(2*r+2)
    for k in range(r+1):
        c[r+k+1]=F((-1)**k*comb(r,k),r+k+1)
    z=sum(c)
    check(z>0)
    c=[a/z for a in c]
    for k in range(r+1):
        der=[c[j]*F(factorial(j),factorial(j-k)) for j in range(k,len(c))]
        check(der[0]==0)
        check(sum(der)==(1 if k==0 else 0))
    for j in range(41):
        u=F(j,40)
        check(0<=sum(c[k]*u**k for k in range(len(c)))<=1)
print(f"TA-11: {n} exact assertions PASS")
