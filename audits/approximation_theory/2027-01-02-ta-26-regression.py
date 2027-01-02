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
# Sharp upper bound on the l1 ball and quasi-triangle for finite lists.
for k in range(1,41):
    for i in range(101):
        a=F(i,100*k)
        check(a*(1-k*a)<=F(1,4*k))
for N in range(1,30):
    a=[F((-1)**i*(i%3+1),i+1) for i in range(N)]
    b=[F((-1)**(i//2)*(i%5+1),i+1) for i in range(N)]
    sa=sorted(map(abs,a),reverse=True);sb=sorted(map(abs,b),reverse=True)
    sc=sorted((abs(x+y) for x,y in zip(a,b)),reverse=True)
    for k in range(1,(N+1)//2+1):
        check(sc[2*k-2]<=sa[k-1]+sb[k-1])
# Adaptive partition and regular dyadic partition: identical projection.
t=F(1,3)
def average(a,b):return max(F(0),min(t,b)-a)/(b-a)
adaptive=[F(0),F(1,4),F(3,8),F(1,2),F(1)]
regular=[F(j,8) for j in range(9)]
for a,b in zip(regular,regular[1:]):
    i=next(i for i in range(4) if adaptive[i]<=a<adaptive[i+1])
    check(b<=adaptive[i+1])
    check(average(a,b)==average(adaptive[i],adaptive[i+1]))
check(average(F(1,4),F(3,8))==F(2,3))
check(F(1,8)*F(2,3)*F(1,3)==F(1,36))
print(f"TA-26: {n} exact assertions PASS")
