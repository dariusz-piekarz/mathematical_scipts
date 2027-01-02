"""Finite exact tests for n-term errors, atomic greedy and Haar jumps."""
from fractions import Fraction as F
from itertools import combinations
n=0
def check(b):
    global n
    assert b
    n+=1
# Best n selections, exact enumeration of finite coefficient lists.
for N in range(1,10):
    c=[F((-1)**i*(i%4+1),i+2) for i in range(N)]
    order=sorted([x*x for x in c],reverse=True)
    for k in range(N+1):
        err=min(sum(c[i]**2 for i in range(N) if i not in s) for s in combinations(range(N),k))
        check(err==sum(order[k:]))
        if 2*k<=N and k:
            check(k*order[2*k-1]<=err)
# Atomic flat examples and exact weak-lp tails finite.
for k in range(1,41):
    c=F(1,2*k)
    check(2*k*c==1)
    check(k*c*c==F(1,4*k))
# Nonorthogonal greedy example, normalized correlations squared.
f=(1,1,0);g=(1,1,1)
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
check(F(dot(f,g)**2,dot(g,g))>1)
# Projection to span(g,e1) leaves a residual of squared norm 1/2:
# residual (0,1/2,-1/2) is orthogonal to both.
r=(0,F(1,2),F(-1,2))
check(dot(r,g)==0 and dot(r,(1,0,0))==0 and dot(r,r)==F(1,2))
check(tuple(f[j]-r[j] for j in range(3))==(1,F(1,2),F(1,2)))
# Recurrence implication for rational normalized greedy error bounds.
for a in [F(1,4),F(1,2),F(3,4)]:
    for m in range(1,150):
        x=1/(1+(m-1)*a)
        y=x-a*x*x
        check(y<=1/(1+m*a))
# Exact Haar coefficients squared and dyadic projection error for 1/3 jump.
for j in range(1,50):
    h=F(1,2**j); location=F(1,3)
    k=location//h;left=k*h
    minus=min(location,left+h/2)-left
    plus=max(F(0),location-left-h/2)
    coeff2=(minus-plus)**2/h
    check(coeff2==h/9)
    tau=(location-left)/h
    check(tau in (F(1,3),F(2,3)))
    check(h*tau*(1-tau)==2*h/9)
    check(sum(F(1,9*2**l) for l in range(j,60))+F(1,9*2**59)==F(1,9*2**(j-1)))
print(f"TA-26: {n} exact assertions PASS")
