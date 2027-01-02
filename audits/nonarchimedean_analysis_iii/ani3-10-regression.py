"""Finite models for approximate extension and the block argument.
They do not model an infinite empty nest in a non-spherically-complete field.
"""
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

vals=sorted({Q(i,j) for i in range(-4,5) for j in (1,3)})
# Approximate one-step: for M diagonal and x=(0,1), check the proof inequality.
for w0,w1 in ((Q(1),Q(1)),(Q(1,2),Q(3)),(Q(9),Q(1,3))):
    C=1/max(w0,w1)
    def p(m):return max(w0*a3(m),w1*a3(1-m))
    d=min(w0,w1)
    # Exact distance can be realized by m=0 or 1 in this finite-dimensional model.
    check(min(map(p,vals))==d)
    for lam in (Q(4,3),Q(3,2),Q(2),Q(4)):
        for m0 in vals:
            if p(m0)<lam*d:
                for m in vals:
                    check(a3(m0-m)<=C*max(p(m0),p(m)))
                    check(a3(m0-m)<=lam*C*p(m))
# Rational alternative multiplicative budgets, product <= 1+epsilon.
for eps in (Q(1,10),Q(1,2),Q(1),Q(2)):
    budget=1+eps
    running=Q(1)
    for n in range(1,30):
        # telescoping exact rational budget for checking products; chapter uses powers
        lam=(1+eps*(1-Q(1,2)**n))/(1+eps*(1-Q(1,2)**(n-1)))
        check(lam>1)
        running*=lam
        check(running==1+eps*(1-Q(1,2)**n))
        check(running<budget)
# Finite prefix model of diagonal gluing in l-infinity/c0.
# Sequence n agrees with eventual center tail beyond finite exceptional prefix;
# s_n is a 3-adic Cauchy family so successive differences controlled by r_j.
for L in range(2,30):
    r=[Q(1,3)**j for j in range(1,L+1)]
    a=[sum(Q(3)**k for k in range(1,n)) for n in range(1,L+1)]
    N=[2*n+2 for n in range(1,L+1)]
    def X(n,i):
        return a[n-1]+Q(1,3)**(n+i+1) if i<N[n-1] else a[n-1]
    y={}
    for n in range(1,L+1):
        end=N[n] if n<L else N[-1]+4
        for i in range(N[n-1],end):
            y[i]=X(n,i)
            for j in range(1,n+1):
                check(a3(y[i]-X(j,i))<=r[j-1])
    for j in range(1,L+1):
        check(max(a3(y[i]-X(j,i)) for i in y if i>=N[j-1])<=r[j-1])
# Finite model for enlarging balls and excluding candidates.
for k,n in product(range(1,10),repeat=2):
    if n>=k:
        rk=Q(1,3)**k
        tn=Q(1,3)**n*Q(3,2)
        if tn<rk:
            for a,b in product(vals,repeat=2):
                if a3(a)<=rk and a3(b)<=tn:check(a3(a+b)<=rk)
# Weighted vector-valued diagonal gluing: use periodic weights and two scalar coordinates.
for L in range(2,18):
    r=[2*Q(1,3)**j for j in range(1,L+1)]
    a=[sum(Q(3)**k for k in range(1,n)) for n in range(1,L+1)]
    N=[2*n+2 for n in range(1,L+1)]
    def X(n,i):
        v=a[n-1]+Q(1,3)**(n+i+1) if i<N[n-1] else a[n-1]
        return (v,3*v)
    def w(i):return Q(2) if i%2==0 else Q(1,2)
    for n in range(1,L+1):
        for i in range(N[n-1],N[n] if n<L else N[-1]+4):
            y=X(n,i)
            for j in range(1,n+1):
                diff=tuple(a-b for a,b in zip(y,X(j,i)))
                check(w(i)*max(map(a3,diff))<=r[j-1])
print(f"ANI3-10: {count} exact assertions PASS")
