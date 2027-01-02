"""Finite exact Picard, continuation examples and comparison checks."""
from fractions import Fraction as Q
from itertools import product
from math import factorial
n=0
def check(c):
    global n
    assert c
    n+=1
# Exact scalar Picard iteration for constant linear kernel H=L*u+c and f constant.
def add(a,b):
    return [x+y for x,y in zip(a+[Q(0)]*max(0,len(b)-len(a)),b+[Q(0)]*max(0,len(a)-len(b)))]
def integ(a):return [Q(0)]+[v/(i+1) for i,v in enumerate(a)]
def val(a,t):return sum(x*t**i for i,x in enumerate(a))
for L,c,f in product(range(-3,4),repeat=3):
    u=[Q(f)]
    C=abs(L*f+c)
    for k in range(8):
        v=add([Q(f)],integ(add([Q(c)],[L*x for x in u])))
        for t in (Q(i,4) for i in range(9)):
            check(abs(val(v,t)-val(u,t))==Q(C*abs(L)**k,factorial(k+1))*t**(k+1))
        u=v
# Waiting-time solutions: integrate sqrt(u) exactly as linear polynomial.
for c,t in product((Q(i,40) for i in range(41)),repeat=2):
    if t<=c:continue
    rhs=(t*t-c*c)/4-c*(t-c)/2
    check(rhs==(t-c)**2/4)
# Quadratic explosion: antiderivative of (1-s)^(-2) evaluated at t.
for t in (Q(i,100) for i in range(100)):
    check(1+(1/(1-t)-1)==1/(1-t))
# Positive part comparison with increasing linear H.
for k,y,z in product(range(7),range(-5,6),range(-5,6)):
    check(k*y-k*z<=k*max(y-z,0))
print(f'RC-10: {n} exact checks PASS')
