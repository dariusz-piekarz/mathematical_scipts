"""Finite exact regressions for positive operators and moment estimates."""
from fractions import Fraction as Q
from itertools import product
checks=0
def check(x):
    global checks
    assert x
    checks+=1

def avg(w,v):return sum(x*y for x,y in zip(w,v))
# Cauchy-Schwarz for positive weighted evaluation.
for weights in product(range(4),repeat=3):
    for u in product(range(-2,3),repeat=3):
        for v in ((1,1,1),(2,-1,0),(-2,2,1)):
            check(avg(weights,tuple(a*b for a,b in zip(u,v)))**2<=avg(weights,tuple(a*a for a in u))*avg(weights,tuple(b*b for b in v)))
# Moment identity and error bound in dimension 2 using rational weights.
pts=[(-1,-1),(0,1),(2,0)]
for ws in product(range(4),repeat=3):
    w=tuple(Q(t,3) for t in ws);m0=sum(w);ms=avg(w,[a*a+b*b for a,b in pts]);ma=avg(w,[a for a,b in pts]);mb=avg(w,[b for a,b in pts])
    for a,b in product(range(-3,4),repeat=2):
        v=avg(w,[(u-a)**2+(t-b)**2 for u,t in pts]);rhs=ms-2*a*ma-2*b*mb+(a*a+b*b)*m0
        check(v==rhs and v>=0);check(v<=abs(ms-(a*a+b*b))+2*abs(a)*abs(ma-a)+2*abs(b)*abs(mb-b)+(a*a+b*b)*abs(m0-1))
# Linear interpolation exact bound and quadratic extremizer.
for n in range(1,51):
    for j in range(n):
        a=Q(j,n);b=Q(j+1,n)
        for k in range(11):
            t=Q(k,10);x=(1-t)*a+t*b;v=(1-t)*(a-x)**2+t*(b-x)**2
            check((1-t)*a+t*b==x);check(v==(x-a)*(b-x) and v<=Q(1,4*n*n));check((1-t)*a*a+t*b*b-x*x==v)
            if k==5:check(v==Q(1,4*n*n))
# Missing test functions on the interval.
for i in range(401):
    x=Q(i,400)
    check((1-x)*0+x*1==x and (1-x*x)*0+x*x*1==x*x)
    check(0<=x-x*x<=Q(1,4))
# Nonpositive operator annihilates degrees 0,1,2 but not 3.
xs=(Q(0),Q(1,3),Q(2,3),Q(1));w=(1,-3,3,-1)
for p in range(4):check(avg(w,[x**p for x in xs])==(0 if p<3 else -Q(2,9)))
check(avg(w,[max(0,1-3*abs(x-Q(1,3))) for x in xs])==-3)
print(f'TA-03: {checks} exact assertions PASS')
